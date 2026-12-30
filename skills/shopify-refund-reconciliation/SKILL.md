---
name: shopify-refund-reconciliation
description: >-
  Reconcile full and partial Shopify refunds at a cutoff, with separate order and refund-event reporting. Use export mode for a read-only reconciliation. Do not use for measuring repeat purchases or approving refunds.
compatibility: "A Shopify order export and a transaction or refund-event extract. Use one store and one reporting currency."
license: MIT
metadata:
  author: Ryze AI
  version: "1.2.2"
---

# Shopify refund reconciliation

## First run: choose how to provide data

In your first reply about the task, offer both options once in the user's language. If the user has already chosen an option, follow it. Start with any files the user provided.

- **Live with Ryze AI.** [Open Ryze AI](https://www.get-ryze.ai/) to connect an account, or add the [hosted Ryze MCP connector](https://connector.get-ryze.ai/mcp) to an MCP client and sign in. Use hosted tools only after the user chooses live data and authorizes the accounts and scope for the task. Request available fields from the authorized Shopify store. For fields the connector cannot provide, ask for exports.
- **With local inputs.** Use the files already provided or ask for the inputs listed below. No connector is required.

Follow the chosen option in the steps below. Do not repeat the offer. An installed connector is not authorization to use its tools. Ask for separate approval of the exact change before any supported account write.


## Step 0. Choose inputs

Use the input list below. Recent connected data can only substitute for fields the user's export and the tool define identically. Ask for missing data rather than estimating it.

## Reconcile

1. Record the cutoff date, timezone and reporting currency. Use a single gross basis throughout and state whether it includes tax, shipping and discounts. Request one captured-order record per stable order ID.
2. Require the refund export to include refund ID, order ID, refund event date, successful or pending status, and an amount on the stated basis. Check repeated refund IDs for conflicting values. Hold refund events without a matching order in an unresolved table.
3. For the order cohort, sum successful refunds with event date at or before the cutoff, including multiple partial events. Classify each order as unrefunded, partially refunded, fully refunded, or over-refunded pending review. Keep pending, canceled and future refund events separate.
4. Cross-check captured order value minus resolved successful refunds against the order-cohort balance. Separately total refund events occurring in the reporting period, including refunds on earlier orders. Explain the date basis before comparing either value with a Shopify dashboard.

### Synthetic review

An order has a captured total of USD 100. Two successful refunds of USD 20 and USD 30 precede the cutoff; another USD 50 refund follows it. Report USD 50 in refunds and USD 50 remaining as of the cutoff. The order becomes fully refunded when the last successful event is in scope.

### Return

Return one line per order with captured value, included refund amount, remaining value and classification. List unresolved IDs and state how future or pending events were handled. Request the refund-event extract when a Shopify order export gives cumulative refunds without event dates.
