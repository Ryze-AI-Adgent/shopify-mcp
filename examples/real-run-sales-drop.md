# Real run: `shopify-sales-drop`

- **Run:** 1 Dec 2026, skill 1.1.0, Codex (GPT-6). Export mode.
- **Files:** [conversion-funnel-daily-8w.csv](data/conversion-funnel-daily-8w.csv), [orders-export.csv](data/orders-export.csv), [inventory-export.csv](data/inventory-export.csv).
- **Prompt:** "Our Shopify sales are down about a third this month. Find out why. Files attached."

Sales fell 32.2% to 44,906.60 EUR. Orders fell from 520 to 394. The main change was checkout completion. It explains about 13,373 EUR of the drop. From 3 Nov, completion fell from 49.5% to 34.0%. That is about 39 fewer orders and 4,400 EUR in lost sales per week at the recent order value.

| Part | 28 Sep to 25 Oct | 26 Oct to 22 Nov | Change | Contribution |
|---|---:|---:|---:|---:|
| Sessions | 23,190 | 22,614 | -2.5% | -1,381 EUR |
| Cart rate | 7.49% | 7.47% | -0.3% | -157 EUR |
| Checkout reach | 60.53% | 60.18% | -0.6% | -320 EUR |
| Checkout completion | 49.43% | 38.74% | -21.6% | -13,373 EUR |
| Average order value | 127.40 | 113.98 | -10.5% | -6,113 EUR |
| Sales | 66,249.80 EUR | 44,906.60 EUR | -32.2% | -21,343 EUR |

Sales are order subtotals before shipping, tax and refunds. The order and completed-checkout counts match in both windows. The contributions use each part's log change divided by the log change in sales. Small differences in the total come from rounding.

**When it started.** 3 Nov was the first day checkout completion fell below 85% of its prior 28-day average and stayed below that line on at least six of the next seven days. Sessions, cart additions and sessions reaching checkout each fell by less than 5% around that date.

**Stock and order value.** The Sand dress had no stock on 22 Nov. Its last sale was on 8 Nov. Before that it sold about 1,907 EUR per week. Navy sales rose from 19.5 to 25.0 units per week. If that gain came from Sand buyers, the implied loss was about 1,450 EUR a week. Average order value fell from 127.40 to 113.98 EUR. Order value before discounts fell from 132.83 to 120.93 EUR, items per order fell from 1.73 to 1.66, and discount per order rose from 5.43 to 6.95 EUR. Sand dress sales fell from 8,330.40 to 3,960.50 EUR.

**Next checks**

1. Ask the store owner to test payment methods and shipping options on mobile and desktop. Review changes made around 3 Nov in **Settings > Payments**, **Shipping and delivery**, and **Apps**. The funnel shows where shoppers stopped. The files cannot identify the exact cause.
2. Ask the store owner to check the Sand dress restock date under **Products**. Ask whoever manages ads to check whether any ads still promote the sold-out variant.
3. Watch daily checkout completion against its earlier 49.5% rate. Track Navy dress sales while Sand is out.

**Coverage.** The files did not include last year's funnel, sessions by channel or product refunds.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=example_closing_shopify_sales_drop), I could refresh orders and stock and compare the next funnel export against the 49.5% checkout baseline.
