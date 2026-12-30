import argparse
import csv
from pathlib import Path


from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal

DESCRIPTION = "Measure repeat purchases using paid, non-fully-refunded Shopify orders."
WINDOW = timedelta(days=60)


def analyze(args):
    orders = defaultdict(list)
    seen = set()
    refunded_count = after_cutoff = 0
    for row in read_rows(args.input, "order_id,customer_id,order_date,total,refunded"):
        if row["order_id"] in seen:
            raise ValueError(f"duplicate order ID {row['order_id']}; provide one row per order")
        seen.add(row["order_id"])
        day = date.fromisoformat(row["order_date"])
        total, refunded = Decimal(row["total"]), Decimal(row["refunded"])
        if any(not n.is_finite() or n < 0 for n in (total, refunded)):
            raise ValueError("invalid order total or refund")
        if refunded > total:
            raise ValueError(f"refund exceeds order total for {row['order_id']}")
        if day > args.as_of:
            after_cutoff += 1
        elif total == refunded:
            refunded_count += 1
        else:
            orders[row["customer_id"]].append(day)

    eligible = repeated = 0
    for dates in orders.values():
        dates.sort()
        if args.as_of - dates[0] >= WINDOW:
            eligible += 1
            if len(dates) > 1 and dates[1] - dates[0] <= WINDOW:
                repeated += 1
    rate = f"{repeated / eligible:.1%}" if eligible else "undefined"
    return [
        f"60-day repeat purchase rate through {args.as_of}: {rate}",
        f"Eligible customers: {eligible}",
        f"Repeat customers: {repeated}",
        f"Customers without full follow-up: {len(orders) - eligible}",
        f"Fully refunded or zero-value orders excluded: {refunded_count}",
        f"Orders after cutoff excluded: {after_cutoff}",
    ]


def read_rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != fields.split(","):
            raise ValueError(f"expected columns: {fields}")
        rows = list(reader)
    if not rows or any(None in row or None in row.values() for row in rows):
        raise ValueError("CSV has no data or contains rows with the wrong number of fields")
    cleaned = [{name: value.strip() for name, value in row.items()} for row in rows]
    if any(not all(row.values()) for row in cleaned):
        raise ValueError("CSV contains incomplete rows")
    return cleaned


def main():
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("input", type=Path)
    parser.add_argument("--as-of", type=date.fromisoformat, required=True)
    args = parser.parse_args()
    try:
        lines = analyze(args)
    except (OSError, ValueError, ArithmeticError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
