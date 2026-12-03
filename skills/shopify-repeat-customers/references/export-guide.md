# What to export from Shopify for a repeat customer analysis

For the Shopify help pages on these exports, see `links.md`.

## File 1. All orders, as far back as possible (needed)

1. Shopify admin > **Orders**.
2. Click **Export**. Choose the orders by date: as far back as possible, at least the last 4 months.
3. Export as **CSV for Excel, Numbers, or other spreadsheet programs** (or plain CSV).
4. Click **Export orders** (not "Export transaction histories"). Shopify emails the file if it is large.

Columns the skill uses: `Name`, `Email`, `Created at`, `Cancelled at`, `Currency`, `Subtotal`, `Discount Code`, `Discount Amount`, `Refunded Amount`, `Lineitem quantity`, `Lineitem name`, `Lineitem price`, `Lineitem sku`, `Lineitem discount`. An order with several products has one row per product. The order fields appear only on the first row.

## Privacy

The orders export contains customer names, emails, addresses and phone numbers. Before uploading, replace each value in `Email` with a stable customer number. Use the same number for the same email, for example with a spreadsheet lookup. Delete the Billing and Shipping columns, `Phone`, `Notes` and `Payment`.
