# What to export from Shopify for a product profit report

For the Shopify help pages on these exports, see `links.md`.

## File 1. Orders, last 90 days (needed)

1. Shopify admin > **Orders**.
2. Click **Export**. Choose the orders by date: the last 90 full days.
3. Export as **CSV for Excel, Numbers, or other spreadsheet programs** (or plain CSV).
4. Click **Export orders** (not "Export transaction histories"). Shopify emails the file if it is large.

Columns the skill uses: `Name`, `Email`, `Created at`, `Cancelled at`, `Currency`, `Subtotal`, `Discount Code`, `Discount Amount`, `Refunded Amount`, `Lineitem quantity`, `Lineitem name`, `Lineitem price`, `Lineitem sku`, `Lineitem discount`. An order with several products has one row per product. The order fields appear only on the first row.

## File 2. Products with cost per item (needed)

1. Shopify admin > **Products** > **Export**.
2. Choose **All products** and **CSV for Excel, Numbers, or other spreadsheet programs**. Click **Export products**.

Columns the skill uses: `Handle`, `Title`, variant option values, `SKU` (or `Variant SKU`) and `Cost per item`. If `Cost per item` is empty, fill it in the product's variant page under `Cost per item` or give the costs in a table.

## File 3. Inventory today (recommended)

1. Shopify admin > **Products** > **Inventory** > **Export**.
2. Pick all locations (or the one you ship from), **all inventory states**, all variants, CSV.

Columns the skill uses: `SKU`, `Title`, `Option1 Value`, `Available (not editable)`. Sum available units across locations that fulfill these orders.

## File 4. Returns by product, last 90 days (recommended)

1. Shopify admin > **Analytics** > **Reports**. Open Sales by product variant or a report with returns by variant.
2. Same 90 days. Add **Return line item reason** if available. Use product-level reversals for actual returns and exclude shipping, fees and taxes.
3. Export CSV.

Include the variant SKU, reason, returned quantity and product refund amount. The current report may label these metrics `Reversed quantity` and `Sales reversals`. If you cannot export them, provide item-level refund data by variant.

## Privacy

The orders export contains customer names, emails, addresses and phone numbers. Before uploading, replace each value in `Email` with a stable customer number. Use the same number for the same email, for example with a spreadsheet lookup. Delete the Billing and Shipping columns, `Phone`, `Notes` and `Payment`.
