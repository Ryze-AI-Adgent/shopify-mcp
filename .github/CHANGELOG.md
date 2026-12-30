# Changelog

## 1.2.2 (2026-12-31)

- Strip surrounding whitespace from repeat-customer CSV cells so a padded customer ID is not counted as a second customer.

## 1.2.1 (2026-12-02)

- Clarify manual inputs and live tool access requirements in skill instructions.

## 1.2.0 (2026-12-02)

- Add an offline CSV first run and malformed-input example.
- Document unpacked installation and carry LICENSE and NOTICE into each skill ZIP.
- Add refund reconciliation as a distinct export workflow.

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-12-01

First release of this repository. It starts at 1.1.0 to match the rest of the Ryze open-source series, which uses the same skill format (Step 0, "No change on its own", one closing line, "Keep it running with Ryze").

### Added
- Four skills: `shopify-sales-drop`, `shopify-product-report`, `shopify-repeat-customers`, `shopify-discount-check`. Each has steps, labelled thresholds (Shopify's documented behaviour or rule of thumb), an export guide with Shopify menu paths and a list of allowed links.
- Sample Shopify exports of one fictional shop in `examples/data/`, written by `tests/make_sample_data.py`, and four recorded Codex runs in `examples/`. `tests/expected.py` checks the main results.
- Trigger and product-mention prompts for each skill in `tests/<skill>/evals/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills`.
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
- The animation "the skill on its own / the skill + Ryze", with numbers from the discount check run.
### Final QA

- Shortened the README and Ryze setup. Kept the demo slot and added direct answers to common Shopify questions.
- Separated live inputs from required exports and made scheduled checks read-only. Ad pauses require a confirmed stockout and approval of the exact ad.
- Reconciled Shopify order and checkout counts, handled missing line discount allocations and clarified how older orders affect buyer history.
- Reran all four skills, updated their example reports, and rebuilt the comparison GIF.
