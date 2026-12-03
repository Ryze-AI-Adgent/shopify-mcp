# What to export from Shopify for a discount code check

For the Shopify help pages on these exports, see `links.md`.

## File 1. Orders, as far back as possible (needed)

1. Shopify admin > **Orders**.
2. Click **Export**. Choose the orders by date: as far back as possible; at least the 8 weeks checked.
3. Export as **CSV for Excel, Numbers, or other spreadsheet programs** (or plain CSV).
4. Click **Export orders** (not "Export transaction histories"). Shopify emails the file if it is large.

Columns the skill uses: `Name`, `Email`, `Created at`, `Cancelled at`, `Currency`, `Subtotal`, `Discount Code`, `Discount Amount`, `Refunded Amount`, `Lineitem quantity`, `Lineitem name`, `Lineitem price`, `Lineitem sku`, `Lineitem discount`. An order with several products has one row per product. The order fields appear only on the first row.

## File 2. Products with cost per item (recommended)

1. Shopify admin > **Products** > **Export**.
2. Choose **All products** and **CSV for Excel, Numbers, or other spreadsheet programs**. Click **Export products**.

Columns the skill uses: `Handle`, `Title`, variant option values, `SKU` (or `Variant SKU`) and `Cost per item`. If `Cost per item` is empty, fill it in the product's variant page under `Cost per item` or give the costs in a table.

## Privacy

The orders export contains customer names, emails, addresses and phone numbers. Before uploading, replace each value in `Email` with a stable customer number. Use the same number for the same email, for example with a spreadsheet lookup. Delete the Billing and Shipping columns, `Phone`, `Notes` and `Payment`.
