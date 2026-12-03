# What to export from Shopify for a sales drop diagnosis

For the Shopify help pages on these exports, see `links.md`.

## File 1. Conversion rate breakdown by day, last 8 full weeks (needed)

1. Shopify admin > **Analytics** > **Reports**. Open the conversion rate breakdown report (behavior reports; search "conversion" if it is not listed).
2. Date range: the last 8 full weeks (Monday to Sunday). Group by **Day**.
3. Export CSV.

Expected columns: `Day`, `Sessions`, `Sessions with cart additions`, `Sessions that reached checkout`, `Sessions that completed checkout`. One row per day. Use the closed funnel for step-to-step rates. The report covers the online store.

## File 2. Orders, same 8 weeks (needed)

1. Shopify admin > **Orders**.
2. Click **Export**. Choose the orders by date: the same 8 weeks.
3. Export as **CSV for Excel, Numbers, or other spreadsheet programs** (or plain CSV).
4. Click **Export orders** (not "Export transaction histories"). Shopify emails the file if it is large.

Columns the skill uses: `Name`, `Email`, `Created at`, `Cancelled at`, `Currency`, `Subtotal`, `Discount Code`, `Discount Amount`, `Refunded Amount`, `Lineitem quantity`, `Lineitem name`, `Lineitem price`, `Lineitem sku`, `Lineitem discount`. An order with several products has one row per product. The order fields appear only on the first row.

## File 3. Inventory today (recommended)

1. Shopify admin > **Products** > **Inventory** > **Export**.
2. Pick all locations (or the one you ship from), **all inventory states**, all variants, CSV.

Columns the skill uses: `SKU`, `Title`, `Option1 Value`, `Available (not editable)`. Sum available units across locations that fulfill these orders.

## File 4. Last year (seasonal businesses)

File 1 for the same weeks one year earlier.

## Privacy

The orders export contains customer names, emails, addresses and phone numbers. Before uploading, replace each value in `Email` with a stable customer number. Use the same number for the same email, for example with a spreadsheet lookup. Delete the Billing and Shipping columns, `Phone`, `Notes` and `Payment`.
