# Skill runs

## 1 Dec 2026 | Codex export checks

- **Agent and model:** Codex, GPT-6. The build identifier was not exposed.
- **Skill version:** 1.1.0.
- **Method:** Followed each skill on the bundled exports and used separate SQLite and Python calculations. Compared the results with `python tests/expected.py`. Prior runs were visible.
- **Outputs:** [All four reports](../examples/README.md).

| Skill | Comparison with expected.py |
|---|---|
| Sales drop | Matched the 32.2% sales drop, checkout change on 3 Nov, the estimated 39 lost orders per week and the Sand stockout. |
| Product report | Matched net sales and gross profit, Grey and Oat return rates, Candle Set losses, Sand stockout and apron stock. The new report uses 1,556 orders. |
| Repeat customers | Matched 336 of 1,981 eligible buyers, July and SUMMER40 results, the sheet set rate and the 24-day median gap. |
| Discount check | Matched 112 first-time VIP30 uses from 14 Oct, 2,953.80 EUR above WELCOME10 and 21 Candle Set lines below cost. |

The runs used exports. They did not exercise Claude skill selection, hosted Ryze, scheduled tasks or ad changes.

## 1 Dec 2026 | Claude Code build session

The Claude model that wrote the skills ran version 1.1.0 on the same files in export mode. The author knew the planted findings. The build record says the agent found all ten. The exact model name and Claude Code version were not recorded. The current example files contain the Codex reruns above.

- 2026-12-02: local Python 3.11 offline fixture and counterexample. See the [terminal transcript](../examples/offline-first-run.md) for stdout, rejection and exit status.
