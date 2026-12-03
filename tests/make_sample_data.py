#!/usr/bin/env python3
"""Write the sample Shopify exports in examples/data/ (standard library only).

One fictional online shop for home linen (EUR), orders from 1 Jun to 22 Nov 2026.
No real store, no real customers: customer numbers stand in for emails.

Planted problems (what a correct run should find):
  shopify-sales-drop
    1. Checkout completion falls from about 50% to about 34% of the sessions that
       reach checkout, from Tue 3 Nov. Sessions, cart rate and checkout reach hold.
    2. Linen Dress / Sand (LD-SAND) is out of stock from 9 Nov (Available 0).
  shopify-product-report
    3. Wool Throw / Grey (WT-GREY): about 28% of units returned, mostly
       "Colour not as expected"; Wool Throw / Oat is normal.
    4. Candle Set (CS-TRIO): thin margin, below cost on many discounted orders.
    5. Linen Apron (AP-LINEN): 640 in stock, sells about 2 a week (overstock).
    6. LD-SAND out of stock (as 2).
  shopify-repeat-customers
    7. July buyers who came with SUMMER40 come back far less often.
    8. Buyers whose first order holds the Linen Sheet Set come back about twice as often.
  shopify-discount-check
    9. VIP30 (meant for returning customers) used by new customers from 14 Oct: a leak.
   10. CS-TRIO lines with a 30% or 40% code sell below cost.
"""
import csv, datetime as dt, math, os, random

random.seed(20261122)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
START, END = dt.date(2026, 6, 1), dt.date(2026, 11, 22)
FUNNEL_START = dt.date(2026, 9, 28)
CHECKOUT_BREAK = dt.date(2026, 11, 3)
STOCKOUT = dt.date(2026, 11, 9)
LEAK = dt.date(2026, 10, 14)

# sku, handle, title, variant, price, cost, demand weight, available on 22 Nov
PRODUCTS = [
    ("LD-SAND", "linen-dress", "Linen Dress", "Sand", 89.00, 31.00, 10, 0),
    ("LD-NAVY", "linen-dress", "Linen Dress", "Navy", 89.00, 31.00, 7, 140),
    ("SS-QUEEN", "linen-sheet-set", "Linen Sheet Set", "Queen", 149.00, 58.00, 8, 210),
    ("DC-QUEEN", "linen-duvet-cover", "Linen Duvet Cover", "Queen", 129.00, 49.00, 5, 95),
    ("PC-PAIR", "linen-pillowcase-pair", "Linen Pillowcase Pair", "White", 39.00, 13.00, 8, 300),
    ("WT-GREY", "wool-throw", "Wool Throw", "Grey", 119.00, 46.00, 5, 60),
    ("WT-OAT", "wool-throw", "Wool Throw", "Oat", 119.00, 46.00, 4, 70),
    ("BT-WAFFLE", "waffle-bath-towel", "Waffle Bath Towel", "White", 35.00, 12.00, 9, 400),
    ("HT-WAFFLE", "waffle-hand-towel", "Waffle Hand Towel", "White", 19.00, 6.00, 7, 350),
    ("CS-TRIO", "candle-set", "Candle Set", "Trio", 29.00, 23.50, 7, 260),
    ("NS-FOUR", "linen-napkins", "Linen Napkins", "Set of 4", 32.00, 11.00, 5, 180),
    ("AP-LINEN", "linen-apron", "Linen Apron", "Natural", 45.00, 22.00, 0.35, 640),
]
P = {p[0]: p for p in PRODUCTS}
WEEKDAY = [1.05, 1.0, 1.0, 0.98, 0.95, 0.92, 1.1]
RETURN = {"WT-GREY": 0.28, "LD-SAND": 0.10, "LD-NAVY": 0.10}
REASONS = {
    "WT-GREY": [("Colour not as expected", 0.8), ("Changed mind", 0.2)],
    "LD-SAND": [("Size too small", 0.5), ("Size too large", 0.4), ("Changed mind", 0.1)],
    "LD-NAVY": [("Size too small", 0.5), ("Size too large", 0.4), ("Changed mind", 0.1)],
}
OTHER_REASONS = [("Changed mind", 0.6), ("Damaged in transit", 0.4)]


def pick(pairs):
    r, acc = random.random(), 0.0
    for v, w in pairs:
        acc += w
        if r <= acc:
            return v
    return pairs[-1][0]


def weights(day):
    w = []
    for sku, *_rest in PRODUCTS:
        x = P[sku][6]
        if day >= STOCKOUT and sku == "LD-SAND":
            x = 0
        if day >= STOCKOUT and sku == "LD-NAVY":
            x += 3  # about 30% of Sand buyers take Navy instead
        w.append((sku, x))
    tot = sum(x for _, x in w)
    return [(s, x / tot) for s, x in w]


def basket(day, first_with_sheet=None):
    n = pick([(1, 0.6), (2, 0.3), (3, 0.1)])
    skus = []
    while len(skus) < n:
        s = pick(weights(day))
        if s not in skus:
            skus.append(s)
    return [(s, 2 if random.random() < 0.12 else 1) for s in skus]


def code_for(day, new, acquired_code):
    if dt.date(2026, 7, 1) <= day <= dt.date(2026, 7, 31):
        if random.random() < (0.85 if new else 0.6):
            return "SUMMER40", 0.40
        return "", 0
    if new:
        if day >= LEAK and random.random() < 0.25:
            return "VIP30", 0.30
        if random.random() < 0.14:
            return "WELCOME10", 0.10
        return "", 0
    if random.random() < 0.03:
        return "VIP30", 0.30
    return "", 0


def main():
    os.makedirs(OUT, exist_ok=True)
    days = [START + dt.timedelta(d) for d in range((END - START).days + 1)]
    schedule = {}  # day -> list of customer ids due to order again
    customers = {}  # id -> dict(orders, acquired_code, first_sheet)
    funnel, orders = [], []
    next_cust, next_order = 1, 1001
    for day in days:
        base = 830 if day < dt.date(2026, 10, 26) else 815
        if dt.date(2026, 7, 1) <= day <= dt.date(2026, 7, 31):
            base *= 1.25
        sessions = round(base * WEEKDAY[day.weekday()] * random.uniform(0.94, 1.06))
        cart = round(sessions * 0.075 * random.uniform(0.95, 1.05))
        reach = round(sessions * 0.045 * random.uniform(0.95, 1.05))
        comp = 0.50 if day < CHECKOUT_BREAK else 0.34
        done = round(reach * comp * random.uniform(0.94, 1.06))
        if day >= FUNNEL_START:
            funnel.append((day, sessions, cart, reach, done))
        due = schedule.pop(day, [])
        if len(due) > done:
            schedule.setdefault(day + dt.timedelta(1), []).extend(due[done:])
            due = due[:done]
        buyers = [(c, False) for c in due]
        for _ in range(done - len(due)):
            buyers.append((next_cust, True))
            next_cust += 1
        random.shuffle(buyers)
        for cid, new in buyers:
            info = customers.setdefault(cid, {"n": 0, "code": None, "sheet": False})
            code, pct = code_for(day, new, info["code"])
            lines = basket(day)
            if new:
                info["code"] = code
                info["sheet"] = any(s == "SS-QUEEN" for s, _ in lines)
            info["n"] += 1
            orders.append((next_order, cid, day, code, pct, lines))
            next_order += 1
            if info["n"] < 3:
                if info["n"] == 1:
                    p = 0.24
                    if info["sheet"]:
                        p = 0.48
                    if info["code"] == "SUMMER40":
                        p = 0.07
                else:
                    p = 0.30
                if random.random() < p:
                    gap = 3 + int(random.expovariate(1 / 38))
                    when = day + dt.timedelta(gap)
                    if when <= END:
                        schedule.setdefault(when, []).append(cid)

    returns = {}  # (sku, reason) -> [qty, amount] for orders in the last 90 days
    r90 = END - dt.timedelta(89)
    rows = []
    hdr = ["Name", "Email", "Financial Status", "Created at", "Subtotal", "Shipping", "Total",
           "Discount Code", "Discount Amount", "Refunded Amount", "Lineitem quantity",
           "Lineitem name", "Lineitem price", "Lineitem sku", "Lineitem discount"]
    for num, cid, day, code, pct, lines in orders:
        gross = sum(P[s][4] * q for s, q in lines)
        disc = round(gross * pct, 2)
        alloc, left = [], disc
        for i, (s, q) in enumerate(lines):
            a = left if i == len(lines) - 1 else round(P[s][4] * q * pct, 2)
            left = round(left - a, 2)
            alloc.append(a)
        sub = round(gross - disc, 2)
        ship = 4.90 if sub < 60 else 0.0
        refunded = 0.0
        for (s, q), a in zip(lines, alloc):
            if random.random() < RETURN.get(s, 0.04):
                amt = round(P[s][4] * q - a, 2)
                refunded = round(refunded + amt, 2)
                if day >= r90:
                    reason = pick(REASONS.get(s, OTHER_REASONS))
                    k = (s, reason)
                    returns.setdefault(k, [0, 0.0])
                    returns[k][0] += q
                    returns[k][1] = round(returns[k][1] + amt, 2)
        status = "paid" if refunded == 0 else ("refunded" if refunded >= sub else "partially_refunded")
        created = f"{day.isoformat()} {random.randint(7, 22):02d}:{random.randint(0, 59):02d}:00 +0100"
        for i, ((s, q), a) in enumerate(zip(lines, alloc)):
            name = f"{P[s][2]} - {P[s][3]}"
            if i == 0:
                rows.append([f"#{num}", f"customer-{cid:06d}", status, created, f"{sub:.2f}", f"{ship:.2f}",
                             f"{sub + ship:.2f}", code, f"{disc:.2f}", f"{refunded:.2f}", q, name,
                             f"{P[s][4]:.2f}", s, f"{a:.2f}"])
            else:
                rows.append([f"#{num}", f"customer-{cid:06d}", "", created, "", "", "", "", "", "", q, name,
                             f"{P[s][4]:.2f}", s, f"{a:.2f}"])

    def write(name, header, data):
        with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(data)

    write("orders-export.csv", hdr, rows)
    write("conversion-funnel-daily-8w.csv",
          ["Day", "Sessions", "Sessions with cart additions", "Sessions that reached checkout",
           "Sessions that completed checkout"],
          [(d.isoformat(), a, b, c, e) for d, a, b, c, e in funnel])
    write("products-export.csv", ["Handle", "Title", "Option1 Value", "Variant SKU", "Variant Price", "Cost per item"],
          [(p[1], p[2], p[3], p[0], f"{p[4]:.2f}", f"{p[5]:.2f}") for p in PRODUCTS])
    write("inventory-export.csv", ["Handle", "Title", "Option1 Value", "SKU", "Location",
                                   "Available (not editable)", "On hand (current)"],
          [(p[1], p[2], p[3], p[0], "Warehouse", p[7], p[7]) for p in PRODUCTS])
    write("returns-by-product-90d.csv", ["Product title", "Product variant title", "Product variant SKU",
                                         "Return reason", "Returned item quantity", "Returns"],
          [(P[s][2], P[s][3], s, r, v[0], f"-{v[1]:.2f}") for (s, r), v in sorted(returns.items())])
    print(len(orders), "orders,", len(rows), "order rows,", len(funnel), "funnel days")


if __name__ == "__main__":
    main()
