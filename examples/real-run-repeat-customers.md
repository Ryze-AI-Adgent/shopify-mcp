# Real run: `shopify-repeat-customers`

- **Run:** 1 Dec 2026, skill 1.1.0, Codex (GPT-6). Export mode.
- **Files:** [orders-export.csv](data/orders-export.csv).
- **Prompt:** "Do our customers come back? We ran a 40% summer sale in July. Orders since June attached."

336 of 1,981 eligible buyers (17.0%) placed a second order within 60 days. July had the lowest rate, 7.2%. SUMMER40 buyers repeated at 5.9%. At the rate of the other buyers, that group would have placed about 84 more second orders worth about 10,100 EUR. The Linen Sheet Set had the highest measured rate among variants with at least 100 eligible buyers.

| First order month | Eligible buyers | Repeat buyers | 60-day repeat rate |
|---|---:|---:|---:|
| June | 534 | 111 | 20.8% |
| July | 625 | 45 | 7.2% |
| August | 484 | 106 | 21.9% |
| September (1 to 23 Sep) | 338 | 74 | 21.9% |

| First order code | Eligible buyers | Repeat buyers | 60-day repeat rate |
|---|---:|---:|---:|
| No code | 1,228 | 250 | 20.4% |
| SUMMER40 | 546 | 32 | 5.9% |
| WELCOME10 | 207 | 54 | 26.1% |

| Variant in first order | Eligible buyers | 60-day repeat rate |
|---|---:|---:|
| Linen Sheet Set / Queen | 305 | 28.9% |
| Linen Pillowcase Pair / White | 308 | 20.1% |
| Waffle Hand Towel / White | 285 | 18.9% |
| Linen Dress / Navy | 278 | 18.0% |
| Candle Set / Trio | 291 | 17.9% |
| Waffle Bath Towel / White | 367 | 16.9% |
| Wool Throw / Oat | 158 | 15.8% |
| Linen Dress / Sand | 370 | 14.3% |
| Wool Throw / Grey | 195 | 13.8% |
| Linen Napkins / Set of 4 | 204 | 13.7% |
| Linen Duvet Cover / Queen | 205 | 13.7% |

The sheet set rate was 28.9% versus 14.8% for buyers without it. The Linen Apron had only 12 eligible buyers. September is a partial month. Across the file, 715 buyers were still within 60 days of their first order and were left out of the rates.

**Time to second order.** Among 492 buyers with a second order, the median gap was 24 days. 60% came back within 30 days and 88% within 60. In the last 28 days, 130 of 394 orders (33.0%) and 14,871.90 EUR of sales came from returning buyers. First orders averaged 111.39 EUR and later orders averaged 120.81 EUR.

**What to try.** Ask the email owner to test a follow-up around day 24 with a sheet set recommendation. Compare repeat orders with a group that did not get the email. Compare future sale buyers with non-sale buyers over the same 60 days.

**Coverage.** A first order means the first order in the file. The data starts on 1 Jun and cannot show whether a customer bought earlier, or whether the deal or product caused the difference.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=example_closing_shopify_repeat_customers), I could merge the latest orders with this history and update the October group when its 60 days are complete.
