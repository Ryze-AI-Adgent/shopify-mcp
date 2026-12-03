# Real run: `shopify-discount-check`

- **Run:** 1 Dec 2026, skill 1.1.0, Codex (GPT-6). Export mode.
- **Files:** [orders-export.csv](data/orders-export.csv), [products-export.csv](data/products-export.csv).
- **Prompt:** "Check our discount codes for the last 8 weeks. WELCOME10 is for first orders, VIP30 is only for our VIP customers. Files attached."

VIP30 likely reached people outside the VIP group. From 14 Oct, 112 first-time buyers used it and received 4,430.70 EUR in discounts. That is about 2,950 EUR more than WELCOME10 would have given them. With VIP30, 21 Candle Set lines sold a total of 73.60 EUR below product cost.

From 28 Sep to 22 Nov, 192 of 914 orders (21.0%) used a code. Discounts totaled 5,561.60 EUR, or 4.8% of gross product sales. Store margin after discounts was 59.6%.

| Code | Orders | First-time buyer orders | Discount, EUR | Sales, EUR | Margin | Orders below cost |
|---|---:|---:|---:|---:|---:|---:|
| VIP30 | 121 | 112 (92.6%) | 4,780.80 | 11,155.20 | 44.4% | 8 |
| WELCOME10 | 71 | 71 (100.0%) | 780.80 | 7,027.20 | 56.6% | 0 |
| No code | 722 | 465 (64.4%) | 0.00 | 92,974.00 | 61.7% | 0 |

Margin uses order subtotal less product cost. The next table counts first-time and returning buyer orders by week.

| Code | 28 Sep | 5 Oct | 12 Oct | 19 Oct | 26 Oct | 2 Nov | 9 Nov | 16 Nov |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VIP30 | 0 / 0 | 0 / 1 | 24 / 2 | 25 / 2 | 24 / 1 | 15 / 1 | 9 / 1 | 15 / 1 |
| WELCOME10 | 14 / 0 | 13 / 0 | 11 / 0 | 8 / 0 | 11 / 0 | 6 / 0 | 4 / 0 | 4 / 0 |

VIP30 had 24 first-time buyer orders in the week of 12 Oct, compared with zero in the prior two weeks. It passed the leak rule of 10 uses and three times the earlier average, using one as the baseline floor. The expected audience was VIPs. The order data cannot show where the code spread.

**Fixes**

1. In **Shopify admin > Discounts > VIP30**, check the eligible customer segment and review whether to replace the code.
2. Under **Discounts > VIP30 > Applies to**, review the Candle Set. Its unit cost is 23.50 EUR and its sale amount at 30% off is 20.30 EUR.
3. Watch first-time buyer use of VIP30 and WELCOME10 after the change.

**Coverage.** The classification uses orders since 1 Jun. The check excludes refunds. The code counts do not include automatic discounts.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=example_closing_shopify_discount_check), I could check the next week's orders for first-time buyers still using VIP30 after you limit it.
