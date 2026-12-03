# Real run: `shopify-product-report`

- **Run:** 1 Dec 2026, skill 1.1.0, Codex (GPT-6). Export mode.
- **Files:** [orders-export.csv](data/orders-export.csv), [products-export.csv](data/products-export.csv), [inventory-export.csv](data/inventory-export.csv), [returns-by-product-90d.csv](data/returns-by-product-90d.csv).
- **Prompt:** "Which of our products actually make money, and which ones should we worry about? Last 90 days. Files attached."

From 25 Aug to 22 Nov, 1,556 orders generated 174,353.80 EUR in net sales and 104,780.30 EUR in gross profit (60.1% margin). Six variants accounted for 80.5% of that profit. Grey throws had high returns, Sand dresses were out of stock, the Candle Set had thin margins, and aprons had excess stock.

| Variant | Units | Returns | Net sales, EUR | Gross profit, EUR | Margin | Stock cover | Flag |
|---|---:|---:|---:|---:|---:|---:|---|
| Linen Sheet Set / Queen | 303 | 16 (5.3%) | 41,124.00 | 24,478.00 | 59.5% | 84 days |  |
| Linen Dress / Sand | 281 | 15 (5.3%) | 22,810.70 | 14,564.70 | 63.9% | 0 days | Sold out |
| Linen Duvet Cover / Queen | 195 | 9 (4.6%) | 23,091.00 | 13,977.00 | 60.5% | 51 days |  |
| Linen Dress / Navy | 269 | 30 (11.2%) | 20,728.10 | 13,319.10 | 64.3% | 45 days |  |
| Wool Throw / Oat | 136 | 4 (2.9%) | 15,327.20 | 9,255.20 | 60.4% | 63 days |  |
| Wool Throw / Grey | 185 | 57 (30.8%) | 14,637.00 | 8,749.00 | 59.8% | 44 days | High returns |
| Linen Pillowcase Pair / White | 280 | 12 (4.3%) | 10,042.50 | 6,558.50 | 65.3% | 124 days |  |
| Waffle Bath Towel / White | 308 | 14 (4.5%) | 9,894.50 | 6,366.50 | 64.3% | 133 days |  |
| Linen Napkins / Set of 4 | 175 | 7 (4.0%) | 5,187.20 | 3,339.20 | 64.4% | 123 days |  |
| Waffle Hand Towel / White | 242 | 11 (4.5%) | 4,275.00 | 2,889.00 | 67.6% | 156 days |  |
| Candle Set / Trio | 258 | 15 (5.8%) | 6,768.60 | 1,058.10 | 15.6% | 106 days | Thin margin |
| Linen Apron / Natural | 12 | 1 (8.3%) | 468.00 | 226.00 | 48.3% | 8,960 days | Excess stock |

Net sales subtract product discounts and refunds. Gross profit subtracts the cost of units sold, less returns assumed to go back into stock. The store's return rate was 7.2%.

**Findings and fixes**

- **Grey throw.** Customers returned 57 of 185 units (30.8%). Of those, 45 cited the color. Oat returns were 4 of 136 (2.9%). At the Oat rate, about 52 fewer Grey throws would have come back, worth about 3,500 EUR in gross profit. Check the photos and color description under **Products > Wool Throw**.
- **Sand dress.** This variant was the second-largest source of gross profit and had no stock on 22 Nov. Its last observed sale was 8 Nov. Check the restock date under **Products** and have the ads owner check for active ads for Sand.
- **Candle Set.** Margin was 15.6%. VIP30 put 21 lines below product cost. Review which products the code applies to under **Discounts**.
- **Linen apron.** The store has 640 units worth 14,080 EUR at cost. Two sold in the last 28 days. Review reorder quantities and consider a bundle.

**Coverage.** Recent orders may still come back. Margin excludes shipping, payment fees and ad spend.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=example_closing_shopify_product_report), I could check the Sand dress stock and the Candle Set's margin again next week with a fresh returns export.
