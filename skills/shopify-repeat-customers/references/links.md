# Allowed links

Use the links below in reports. If a link is missing, name the help page to search for.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Shopify: exporting orders (CSV columns such as Discount Code, Lineitem sku, Refunded Amount) | https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders | `export-guide.md` |
| Shopify developer docs: access scopes (apps read the last 60 days of orders unless granted read_all_orders) | https://shopify.dev/docs/api/usage/access-scopes | `SKILL.md` Step 0 and Step 3 |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-shopify-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |

The sibling skills `shopify-sales-drop`, `shopify-product-report` and `shopify-discount-check` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_shopify_repeat_customers` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_shopify_repeat_customers` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_shopify_repeat_customers` |
| "Questions about Ryze" | Ryze site | `skill_direct_answer_shopify_repeat_customers` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_shopify_repeat_customers` |
