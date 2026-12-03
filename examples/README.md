# Examples: sample Shopify exports and real runs

## Sample data

Synthetic exports of one fictional online shop for home linen (EUR), orders from 1 Jun to 22 Nov 2026. No real store and no real customers: customer numbers stand in for emails. All files come from one model of the shop, so they agree with each other. They are written by [tests/make_sample_data.py](../tests/make_sample_data.py), which also lists the problems planted in them.

| File | What it is | Used by |
|---|---|---|
| [data/orders-export.csv](data/orders-export.csv) | Orders export, one row per product, 1 Jun to 22 Nov (3,286 orders) | all four skills |
| [data/conversion-funnel-daily-8w.csv](data/conversion-funnel-daily-8w.csv) | Conversion rate breakdown by day: sessions, cart additions, reached checkout, completed checkout, 28 Sep to 22 Nov | sales drop |
| [data/products-export.csv](data/products-export.csv) | Products export with `Variant Price` and `Cost per item` | product report, discount check |
| [data/inventory-export.csv](data/inventory-export.csv) | Inventory export, available stock on 22 Nov | sales drop, product report |
| [data/returns-by-product-90d.csv](data/returns-by-product-90d.csv) | Returns by product and reason, 25 Aug to 22 Nov | product report |

To try a skill, attach the files named in its report and ask the question from the top of its real run. Compare your answer with the run.

## Real runs

Codex ran all four skills on 1 Dec 2026 using the files above. Each run followed the skill instructions in export mode. Python and SQLite were used for arithmetic. Compare the results with [tests/expected.py](../tests/expected.py).

| Skill | Real run | What it found |
|---|---|---|
| `shopify-sales-drop` | [real-run-sales-drop.md](real-run-sales-drop.md) | Sales −32.2%; checkout completion down from 49.5% to 34.0% since 3 Nov carries most of it; the Sand dress was out of stock on 22 Nov, last sold 8 Nov |
| `shopify-product-report` | [real-run-product-report.md](real-run-product-report.md) | Grey throw returned 30.8% ("Colour not as expected") against 2.9% for Oat; Sand dress sold out; Candle Set at 15.6% margin; 640 aprons in stock |
| `shopify-repeat-customers` | [real-run-repeat-customers.md](real-run-repeat-customers.md) | 60-day repeat rate 17.0%; July SUMMER40 buyers 5.9%; sheet set buyers 28.9%; median gap 24 days |
| `shopify-discount-check` | [real-run-discount-check.md](real-run-discount-check.md) | VIP30 used by 112 new customers since 14 Oct (a likely leak, about 2,950 EUR above the welcome offer); 21 Candle Set lines below cost |