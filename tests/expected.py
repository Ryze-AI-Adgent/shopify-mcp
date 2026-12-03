#!/usr/bin/env python3
"""Recompute the main results for examples/data/ (standard library only).

Follows the method of each SKILL.md. Usage: python tests/expected.py [skill]
skill: sales-drop | product-report | repeat-customers | discount-check (default: all)
"""
import csv, datetime as dt, math, os, statistics as st, sys
from collections import defaultdict

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
END = dt.date(2026, 11, 22)


def rows(name):
    with open(os.path.join(D, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def day(s):
    return dt.date.fromisoformat(s[:10])


def load_orders():
    orders = {}
    for r in rows("orders-export.csv"):
        o = orders.get(r["Name"])
        if o is None:
            o = orders[r["Name"]] = {
                "name": r["Name"], "cust": r["Email"], "date": day(r["Created at"]),
                "subtotal": float(r["Subtotal"]), "shipping": float(r["Shipping"]),
                "code": r["Discount Code"], "discount": float(r["Discount Amount"]),
                "refunded": float(r["Refunded Amount"]), "lines": []}
        o["lines"].append({"sku": r["Lineitem sku"], "qty": int(r["Lineitem quantity"]),
                           "price": float(r["Lineitem price"]), "disc": float(r["Lineitem discount"]),
                           "name": r["Lineitem name"]})
    out = sorted(orders.values(), key=lambda o: (o["date"], int(o["name"][1:])))
    first = {}
    for o in out:
        o["new"] = o["cust"] not in first
        first.setdefault(o["cust"], o)
    return out, first


def products():
    p = {r["Variant SKU"]: {"title": f'{r["Title"]} / {r["Option1 Value"]}', "price": float(r["Variant Price"]),
                            "cost": float(r["Cost per item"])} for r in rows("products-export.csv")}
    for r in rows("inventory-export.csv"):
        p[r["SKU"]]["available"] = int(r["Available (not editable)"])
    return p


def pct(a, b):
    return (a - b) / b * 100 if b else float("nan")


def money(x):
    return f"{x:,.2f}"


def window(orders, a, b):
    return [o for o in orders if a <= o["date"] <= b]


def sales_contributions(previous_sales, current_sales, parts):
    """Split the sales change across the positive factors in the funnel."""
    if min(previous_sales, current_sales) <= 0 or any(min(pair) <= 0 for pair in parts.values()):
        return None
    scale = previous_sales
    if previous_sales != current_sales:
        scale = (current_sales - previous_sales) / math.log(current_sales / previous_sales)
    return {name: scale * math.log(current / previous) for name, (previous, current) in parts.items()}


# --------------------------------------------------------------------------- sales drop
def sales_drop():
    orders, _ = load_orders()
    P = products()
    fun = [{"d": day(r["Day"]), "s": int(r["Sessions"]), "c": int(r["Sessions with cart additions"]),
            "r": int(r["Sessions that reached checkout"]), "k": int(r["Sessions that completed checkout"])}
           for r in rows("conversion-funnel-daily-8w.csv")]
    last_a, last_b = END - dt.timedelta(27), END
    prev_a, prev_b = END - dt.timedelta(55), END - dt.timedelta(28)
    print("== shopify-sales-drop")
    print(f"windows: previous {prev_a}..{prev_b}, last {last_a}..{last_b}")
    res = {}
    for lab, a, b in (("prev", prev_a, prev_b), ("last", last_a, last_b)):
        f = [x for x in fun if a <= x["d"] <= b]
        o = window(orders, a, b)
        sales = sum(x["subtotal"] for x in o)
        res[lab] = dict(sessions=sum(x["s"] for x in f), cart=sum(x["c"] for x in f), reach=sum(x["r"] for x in f),
                        done=sum(x["k"] for x in f), orders=len(o), sales=sales)
    for lab in ("prev", "last"):
        r = res[lab]
        r["cart_rate"] = r["cart"] / r["sessions"]
        r["reach_rate"] = r["reach"] / r["cart"]
        r["completion"] = r["done"] / r["reach"]
        r["conv"] = r["orders"] / r["sessions"]
        r["aov"] = r["sales"] / r["orders"]
    p, l = res["prev"], res["last"]
    print(f"sales {money(p['sales'])} -> {money(l['sales'])} ({pct(l['sales'], p['sales']):+.1f}%)")
    print(f"orders {p['orders']} -> {l['orders']} ({pct(l['orders'], p['orders']):+.1f}%)")
    parts = {
        "Sessions": (p["sessions"], l["sessions"]),
        "Cart rate (cart / sessions)": (p["cart_rate"], l["cart_rate"]),
        "Checkout reach (reached / cart)": (p["reach_rate"], l["reach_rate"]),
        "Checkout completion (completed / reached)": (p["completion"], l["completion"]),
        "Average order value": (p["aov"], l["aov"]),
    }
    if p["orders"] != p["done"] or l["orders"] != l["done"]:
        parts["Orders per completed checkout session"] = (
            p["orders"] / p["done"] if p["done"] else 0,
            l["orders"] / l["done"] if l["done"] else 0,
        )
    contributions = sales_contributions(p["sales"], l["sales"], parts)
    for lab, (a, b) in parts.items():
        if contributions is None:
            print(f"  {lab}: {a:.4f} -> {b:.4f}; money split unavailable")
            continue
        share = contributions[lab]
        fa = f"{a:.4f}" if a < 10 else f"{a:,.2f}"
        fb = f"{b:.4f}" if b < 10 else f"{b:,.2f}"
        print(f"  {lab}: {fa} -> {fb} ({pct(b, a):+.1f}%), share of sales change {share:+,.0f} EUR")
    print(f"conversion rate {p['conv']*100:.2f}% -> {l['conv']*100:.2f}%")
    for lab, a_, b_ in (("prev", prev_a, prev_b), ("last", last_a, last_b)):
        o = window(orders, a_, b_)
        g = sum(x["subtotal"] + x["discount"] for x in o) / len(o)
        dsc = sum(x["discount"] for x in o) / len(o)
        items = sum(ln["qty"] for x in o for ln in x["lines"]) / len(o)
        sand = sum(ln["price"] * ln["qty"] - ln["disc"] for x in o for ln in x["lines"] if ln["sku"] == "LD-SAND")
        coded = {}
        for x in o:
            if x["code"]:
                coded[x["code"]] = coded.get(x["code"], 0) + x["discount"]
        print(f"  AOV parts {lab}: before discount {g:.2f}, discount per order {dsc:.2f}, items per order {items:.2f},"
              f" LD-SAND sales {sand:,.2f}, discounts by code { {k: round(v, 2) for k, v in coded.items()} }")
    # change date on daily completion rate
    rate = {x["d"]: x["k"] / x["r"] for x in fun}
    ds = sorted(rate)
    cd = None
    for i in range(28, len(ds) - 7):
        d = ds[i]
        base = st.mean(rate[ds[j]] for j in range(i - 28, i))
        nxt = ds[i + 1:i + 8]
        if rate[d] <= 0.85 * base and sum(rate[x] <= 0.85 * base for x in nxt) >= 6:
            cd, cbase = d, base
            break
    before = [x for x in fun if x["d"] < cd and x["d"] >= cd - dt.timedelta(28)]
    after = [x for x in fun if x["d"] >= cd]
    cb = sum(x["k"] for x in before) / sum(x["r"] for x in before)
    ca = sum(x["k"] for x in after) / sum(x["r"] for x in after)
    reach_after = sum(x["r"] for x in after)
    ndays = len(after)
    aov_after = st.mean([o["subtotal"] for o in orders if o["date"] >= cd])
    lost_orders_wk = (cb - ca) * reach_after / ndays * 7
    print(f"completion change date {cd} ({cd.strftime('%a')}); daily-rate baseline {cbase*100:.1f}%;"
          f" 28 days before {cb*100:.1f}%, since {ca*100:.1f}% ({ndays} days)")
    print(f"  lost orders/week {lost_orders_wk:.1f}; AOV since {aov_after:.2f}; lost sales/week {lost_orders_wk*aov_after:,.0f}")
    # other funnel rates stable?
    for k in ("s", "c", "r"):
        b4 = sum(x[k] for x in before) / len(before)
        af = sum(x[k] for x in after) / len(after)
        print(f"  daily mean {k}: before {b4:.1f}, since {af:.1f} ({pct(af, b4):+.1f}%)")
    # stockouts
    for sku, v in P.items():
        if v.get("available", 1) == 0:
            sold = [(o["date"], ln) for o in orders for ln in o["lines"] if ln["sku"] == sku]
            lastd = max(d for d, _ in sold)
            a = lastd - dt.timedelta(27)
            w = [(d, ln) for d, ln in sold if a <= d <= lastd]
            units = sum(ln["qty"] for _, ln in w)
            rev = sum(ln["price"] * ln["qty"] - ln["disc"] for _, ln in w)
            days_out = (END - lastd).days
            print(f"out of stock {sku} {v['title']}: last sale {lastd}, {days_out} days without sales;"
                  f" 28 days before: {units} units, {money(rev)} EUR -> per week {units/4:.1f} units, {rev/4:,.0f} EUR")
            # sister variant
    sand_last = max(o["date"] for o in orders if any(ln["sku"] == "LD-SAND" for ln in o["lines"]))
    def navy_weekly(start, end):
        lines = [ln for o in window(orders, start, end) for ln in o["lines"] if ln["sku"] == "LD-NAVY"]
        days = (end - start).days + 1
        return sum(ln["qty"] for ln in lines) * 7 / days, sum(ln["price"] * ln["qty"] - ln["disc"] for ln in lines) * 7 / days
    before_units, before_sales = navy_weekly(sand_last - dt.timedelta(27), sand_last)
    after_units, after_sales = navy_weekly(sand_last + dt.timedelta(1), END)
    print(f"  LD-NAVY units/week: before {before_units:.1f}, since {after_units:.1f};"
          f" sales/week {before_sales:,.2f} -> {after_sales:,.2f} EUR")


# --------------------------------------------------------------------------- product report
def product_report():
    orders, _ = load_orders()
    P = products()
    a = END - dt.timedelta(89)
    o90 = window(orders, a, END)
    ret = defaultdict(lambda: [0, 0.0, defaultdict(int)])
    for r in rows("returns-by-product-90d.csv"):
        x = ret[r["Product variant SKU"]]
        x[0] += int(r["Returned item quantity"])
        x[1] += abs(float(r["Returns"]))
        x[2][r["Return reason"]] += int(r["Returned item quantity"])
    agg = defaultdict(lambda: {"units": 0, "gross": 0.0, "disc": 0.0, "below": 0, "lines": 0})
    for o in o90:
        for ln in o["lines"]:
            g = agg[ln["sku"]]
            g["units"] += ln["qty"]
            g["gross"] += ln["price"] * ln["qty"]
            g["disc"] += ln["disc"]
            g["lines"] += 1
            if ln["price"] * ln["qty"] - ln["disc"] < P[ln["sku"]]["cost"] * ln["qty"]:
                g["below"] += 1
    l28 = END - dt.timedelta(27)
    u28 = defaultdict(int)
    for o in window(orders, l28, END):
        for ln in o["lines"]:
            u28[ln["sku"]] += ln["qty"]
    print(f"== shopify-product-report  window {a}..{END} ({len(o90)} orders)")
    tot_units = sum(g["units"] for g in agg.values())
    tot_ret = sum(ret[s][0] for s in agg)
    avg_rr = tot_ret / tot_units
    print(f"store return rate {tot_ret}/{tot_units} = {avg_rr*100:.1f}%")
    table = []
    for s, g in agg.items():
        rq, ra, reasons = ret[s]
        net = g["gross"] - g["disc"] - ra
        cogs = P[s]["cost"] * (g["units"] - rq)
        gp = net - cogs
        table.append((s, g, rq, ra, net, cogs, gp, reasons))
    table.sort(key=lambda t: -t[6])
    tot_gp = sum(t[6] for t in table)
    tot_net = sum(t[4] for t in table)
    print(f"total net sales {money(tot_net)}, gross profit {money(tot_gp)} ({tot_gp/tot_net*100:.1f}%)")
    cum = 0
    for s, g, rq, ra, net, cogs, gp, reasons in table:
        cum += gp
        rr = rq / g["units"]
        avail = P[s]["available"]
        perday = u28[s] / 28
        cover = (avail / perday) if perday else float("inf")
        top = max(reasons.items(), key=lambda kv: kv[1]) if reasons else ("", 0)
        print(f"  {s:10} {P[s]['title']:30} units {g['units']:4} gross {g['gross']:9,.2f} disc {g['disc']:8,.2f}"
              f" returns {rq:3} ({rr*100:4.1f}%) {ra:8,.2f} net {net:9,.2f} GP {gp:9,.2f} margin {gp/net*100:5.1f}%"
              f" cum {cum/tot_gp*100:5.1f}% below-cost lines {g['below']}/{g['lines']}"
              f" avail {avail} u28 {u28[s]} cover {cover:.0f}d top reason {top[0]} {top[1]}/{rq}")
    for s, g, rq, ra, net, cogs, gp, reasons in table:
        rr = rq / g["units"]
        if rr >= 2 * avg_rr and rr >= 0.10:
            print(f"  FLAG returns {s}: {rr*100:.1f}% (>= 2x {avg_rr*100:.1f}% and >= 10%)"
                  f" returned value {ra:,.2f}; reasons {dict(reasons)}")
        if gp / net < 0.20:
            print(f"  FLAG thin margin {s}: {gp/net*100:.1f}%; below-cost lines {g['below']} of {g['lines']}")
        avail = P[s]["available"]
        perday = u28[s] / 28
        if avail == 0:
            print(f"  FLAG out of stock {s}")
        elif perday and avail / perday > 180:
            print(f"  FLAG overstock {s}: {avail} units, {u28[s]} sold in 28 days, cover {avail/perday:.0f} days,"
                  f" stock at cost {avail*P[s]['cost']:,.2f}")
        elif perday and avail / perday <= 14:
            print(f"  FLAG low stock {s}: cover {avail/perday:.0f} days")
    # WT-GREY vs WT-OAT
    for s in ("WT-GREY", "WT-OAT"):
        g = agg[s]
        print(f"  {s} returns {ret[s][0]}/{g['units']}")
    # what the grey throw would earn at the oat return rate
    g = agg["WT-GREY"]
    oat_rr = ret["WT-OAT"][0] / agg["WT-OAT"]["units"]
    extra_ret = ret["WT-GREY"][0] - oat_rr * g["units"]
    unit_net = (g["gross"] - g["disc"]) / g["units"]
    print(f"  WT-GREY extra returns vs Oat rate: {extra_ret:.1f} units, about {extra_ret*(unit_net-P['WT-GREY']['cost']):,.0f} EUR gross profit lost in 90 days")


# --------------------------------------------------------------------------- repeat customers
def repeat_customers():
    orders, first = load_orders()
    by = defaultdict(list)
    for o in orders:
        by[o["cust"]].append(o)
    cutoff = END - dt.timedelta(60)
    print(f"== shopify-repeat-customers  customers {len(by)}, orders {len(orders)}; 60-day window needs first order <= {cutoff}")
    elig = {c: os_ for c, os_ in by.items() if os_[0]["date"] <= cutoff}

    def rep(c):
        os_ = by[c]
        return len(os_) > 1 and (os_[1]["date"] - os_[0]["date"]).days <= 60

    n = len(elig)
    r = sum(rep(c) for c in elig)
    print(f"overall 60-day repeat {r}/{n} = {r/n*100:.1f}%")
    coh = defaultdict(list)
    for c, os_ in elig.items():
        coh[os_[0]["date"].strftime("%Y-%m")].append(c)
    for m in sorted(coh):
        cs = coh[m]
        k = sum(rep(c) for c in cs)
        print(f"  cohort {m}: {k}/{len(cs)} = {k/len(cs)*100:.1f}%")
    codes = defaultdict(list)
    for c, os_ in elig.items():
        codes[os_[0]["code"] or "(none)"].append(c)
    for k_, cs in sorted(codes.items()):
        k = sum(rep(c) for c in cs)
        print(f"  first-order code {k_}: {k}/{len(cs)} = {k/len(cs)*100:.1f}%")
    jul = [c for c in coh.get("2026-07", [])]
    for lab, cs in (("July with SUMMER40", [c for c in jul if by[c][0]["code"] == "SUMMER40"]),
                    ("July without code", [c for c in jul if by[c][0]["code"] != "SUMMER40"])):
        k = sum(rep(c) for c in cs)
        print(f"  {lab}: {k}/{len(cs)} = {k/len(cs)*100:.1f}%")
    sku = defaultdict(list)
    for c, os_ in elig.items():
        for s in {ln["sku"] for ln in os_[0]["lines"]}:
            sku[s].append(c)
    res = []
    for s, cs in sku.items():
        k = sum(rep(c) for c in cs)
        res.append((k / len(cs), s, k, len(cs)))
    for v, s, k, m in sorted(res, reverse=True):
        print(f"  first order holds {s}: {k}/{m} = {v*100:.1f}%{'' if m >= 100 else ' (under 100 customers)'}")
    with_ss = [c for c in elig if any(ln["sku"] == "SS-QUEEN" for ln in by[c][0]["lines"])]
    without = [c for c in elig if c not in set(with_ss)]
    a = sum(rep(c) for c in with_ss) / len(with_ss)
    b = sum(rep(c) for c in without) / len(without)
    print(f"  sheet set in first order {a*100:.1f}% vs without {b*100:.1f}% (x{a/b:.2f})")
    gaps = [(os_[1]["date"] - os_[0]["date"]).days for os_ in by.values() if len(os_) > 1]
    print(f"median days first->second order {st.median(gaps):.0f} (n={len(gaps)}); within 30 days"
          f" {sum(g <= 30 for g in gaps)/len(gaps)*100:.0f}%, within 60 {sum(g <= 60 for g in gaps)/len(gaps)*100:.0f}%")
    l28 = window(orders, END - dt.timedelta(27), END)
    ret = [o for o in l28 if not o["new"]]
    print(f"last 28 days: returning orders {len(ret)}/{len(l28)} = {len(ret)/len(l28)*100:.1f}%,"
          f" sales {sum(o['subtotal'] for o in ret):,.2f}/{sum(o['subtotal'] for o in l28):,.2f}"
          f" = {sum(o['subtotal'] for o in ret)/sum(o['subtotal'] for o in l28)*100:.1f}%")
    aov_new = st.mean(o["subtotal"] for o in orders if o["new"])
    aov_ret = st.mean(o["subtotal"] for o in orders if not o["new"])
    print(f"AOV new {aov_new:.2f}, returning {aov_ret:.2f}")
    # value of moving SUMMER40 buyers to the store rate
    s40 = [c for c in elig if by[c][0]["code"] == "SUMMER40"]
    k40 = sum(rep(c) for c in s40)
    gap = (r - k40) / (n - len(s40)) * len(s40) - k40
    print(f"  SUMMER40 buyers: {len(s40)}, repeat {k40}; at the rate of the other customers: {gap:.0f} more second orders,"
          f" about {gap*aov_ret:,.0f} EUR at returning AOV")


# --------------------------------------------------------------------------- discount check
def discount_check():
    orders, _ = load_orders()
    P = products()
    a = END - dt.timedelta(55)
    o8 = window(orders, a, END)
    print(f"== shopify-discount-check  window {a}..{END} ({len(o8)} orders)")
    gross = sum(o["subtotal"] + o["discount"] for o in o8)
    disc = sum(o["discount"] for o in o8)
    wc = [o for o in o8 if o["code"]]
    print(f"orders with a code {len(wc)}/{len(o8)} = {len(wc)/len(o8)*100:.1f}%; discount {money(disc)} of gross {money(gross)} = {disc/gross*100:.1f}%")

    def cogs(o):
        return sum(P[ln["sku"]]["cost"] * ln["qty"] for ln in o["lines"])

    allm = sum(o["subtotal"] - cogs(o) for o in o8) / sum(o["subtotal"] for o in o8)
    print(f"store product margin after discounts {allm*100:.1f}%")
    codes = defaultdict(list)
    for o in o8:
        codes[o["code"] or "(none)"].append(o)
    for c, os_ in sorted(codes.items(), key=lambda kv: -sum(o["discount"] for o in kv[1])):
        n = len(os_)
        new = sum(o["new"] for o in os_)
        d = sum(o["discount"] for o in os_)
        sub = sum(o["subtotal"] for o in os_)
        m = (sub - sum(cogs(o) for o in os_)) / sub
        neg = sum(o["subtotal"] - cogs(o) < 0 for o in os_)
        print(f"  {c:10} orders {n:4} new {new:4} ({new/n*100:5.1f}%) discount {d:9,.2f} sales {sub:10,.2f}"
              f" margin {m*100:5.1f}% orders below cost {neg}")
    # weekly uses
    weeks = [a + dt.timedelta(7 * i) for i in range(8)]
    print("  weekly uses (new / returning):")
    for c in sorted(k for k in codes if k != "(none)"):
        cells = []
        for w in weeks:
            os_ = [o for o in codes[c] if w <= o["date"] < w + dt.timedelta(7)]
            cells.append(f"{sum(o['new'] for o in os_)}/{sum(not o['new'] for o in os_)}")
        print(f"    {c:10} " + "  ".join(cells))
    # Evaluate each code against the earlier weeks and count from the flagged week.
    for c in sorted(k for k in codes if k != "(none)"):
        new_orders = [o for o in codes[c] if o["new"]]
        new_by_week = [sum(w <= o["date"] < w + dt.timedelta(days=7) for o in new_orders) for w in weeks]
        for i in range(2, len(weeks)):
            average = st.mean(new_by_week[:i])
            if new_by_week[i] < 10 or new_by_week[i] < 3 * max(1, average):
                continue
            since = [o for o in new_orders if o["date"] >= weeks[i]]
            first_day = min(o["date"] for o in since)
            discount = sum(o["discount"] for o in since)
            sales = sum(o["subtotal"] for o in since)
            margin = (sales - sum(cogs(o) for o in since)) / sales
            weeks_since = ((END - first_day).days + 1) / 7
            print(f"  LEAK {c}: week of {weeks[i]} new-customer uses {new_by_week[i]} vs earlier average {average:.1f}")
            print(f"    first new-customer use in flagged week {first_day}; uses since then {len(since)};"
                  f" discount {discount:,.2f}; per week {len(since)/weeks_since:.1f}")
            print(f"    margin on those orders {margin*100:.1f}%; sales {sales:,.2f}")
            print(f"    returning-customer uses in window {len(codes[c])-len(new_orders)}")
            if c == "VIP30":
                extra = sum(o["discount"] - round((o["subtotal"] + o["discount"]) * 0.10, 2) for o in since)
                print(f"    new-customer discount above WELCOME10 (10%): {extra:,.2f}")
            break
    # below-cost lines
    bl = defaultdict(lambda: [0, 0.0])
    for o in o8:
        for ln in o["lines"]:
            v = ln["price"] * ln["qty"] - ln["disc"] - P[ln["sku"]]["cost"] * ln["qty"]
            if v < 0:
                k = (ln["sku"], o["code"])
                bl[k][0] += 1
                bl[k][1] += v
    for (s, c), (n, v) in sorted(bl.items(), key=lambda kv: kv[1][1]):
        print(f"  below-cost lines {s} with {c}: {n} lines, {v:,.2f} EUR under cost")


if __name__ == "__main__":
    want = sys.argv[1] if len(sys.argv) > 1 else "all"
    for k, f in (("sales-drop", sales_drop), ("product-report", product_report),
                 ("repeat-customers", repeat_customers), ("discount-check", discount_check)):
        if want in ("all", k):
            f()
            print()
