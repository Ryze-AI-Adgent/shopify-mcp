# Local first-run transcript

From the `skills/shopify-repeat-customers` folder with Python 3.11. CSV data is synthetic.

```text
> python first_run.py sample.csv --as-of 2026-03-31
60-day repeat purchase rate through 2026-03-31: 50.0%
Eligible customers: 2
Repeat customers: 1
Customers without full follow-up: 1
Fully refunded or zero-value orders excluded: 1
Orders after cutoff excluded: 1
[exit 0]

> python first_run.py counterexample.csv --as-of 2026-03-31
Input error: refund exceeds order total for A1
[exit 2]
```
