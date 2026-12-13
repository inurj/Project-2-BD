# Response to the second independent audit (version 2.1, 12 December 2026)

The audit confirmed the version 2 numbers, tariff calculations, H1, H2 and reproducibility, and asked for 12 targeted corrections. Seed 42, the hypotheses, the tests and the model were not changed. Versions 1 and 2 are kept unchanged.

## 1. What was corrected

| # | Item | What was done | Evidence |
|---|---|---|---|
| 1 | Two versions of the 3 Feb 2025 tariff appendix | Both read in full in the browser. **S04a**: 9 clauses, exact values (699.11, 799.11, 1,299.11 …), clauses 7–9 on calculated billing weight; 91,446 bytes, SHA-256 42a84de5…, server date 15 Dec 2025. **S04b**: 6 clauses, rounded values (699, 799, 1,299 …), no calculated-weight clauses; 53,935 bytes, SHA-256 a300a8f6…, PDF dated 13 Jan 2025, server date 30 Sep 2025. The claim that calculated-weight rules first appeared in 2026 was removed. | `sources/source_registry.csv` (S04a, S04b), `sources/evidence_summary.md` |
| 2 | H0/H1 labels in the memo | Memo uses H1, H1-matched and H2 as in the notebook and research plan, each with its H0 and two-sided alternative | `memo.pdf` |
| 3 | Dead-zone conditions | Stated: 10.9% commission excl. VAT, chargeable weight ≤ 5 kg, in-city or nationwide fee, VAT status (ranges identical with and without VAT recovery; only the KZT loss differs). Grocery-rate and heavier-parcel ranges given | memo, README, notebook section 15, `outputs/dead_zones.csv` |
| 4 | Main-basket observation count | 1,980 official observations of the 10 main-basket products (2025: 1,000; 2026: 980); 6,570 of all 33 items; the version 2 12-item basket had 2,380 | `outputs/main_basket_price_observations.csv`, `results_summary.json` |
| 5 | SHA-256 of the saved CSV on every run | Implemented with a visible WARNING and fallback to the verified embedded copy; also warns if downloaded originals do not reproduce the extract or a file hash differs from the registry. Tested by tampering with the CSV: warning shown, identical results | notebook section 6, `validation_report.md` |
| 6 | CMH continuity correction | Formula (\|ΣA − ΣE\| − c)² / ΣVar with c = min(0.5, \|ΣA − ΣE\|). Cross-checked with statsmodels `StratifiedTable.test_null_odds(correction=True)`: identical to 1e-14 on the 2.1 data; statsmodels also reproduces the v2 value (χ² 28.09, p = 1.16e-07) exactly | `outputs/cmh_library_check.csv` |
| 7 | Categories and commissions of the 12 products | Each product's row located in the 2026 commission table: all 12 rates match the model. The same check of Kaspi's current delivery lists found that **paint is Express-only** (S25) and **vegetable oils are limited to 0.5 L per item** (S26); both moved to sensitivity runs (Amendment 2) | `documentation/commission_verification.csv`, `product_eligibility.csv`, `research_plan.md` |
| 8 | Recommendation wording | Smaller intermediate steps would narrow the dead zones; they would remove them only if the fee rose no faster than the price | notebook section 18, memo |
| 9 | Deterministic / simulated / real | Separated explicitly in the notebook (section 17), README ("Type" column), memo (three boxes) and the summary JSON | — |
| 10 | Instructor requirements | Brief checked (in the project folder; not redistributed). No rules on AI assistance. Requirements met: repo structure, clean CSV, 1-page memo with problem, bottleneck, H1, H0, result, advice, ≥ 2 H0s | `documentation/AI_assistance.md` |
| 11 | Documents | Updated only where needed (see `CHANGELOG.md`) | — |
| 12 | Clean re-run | Local run, pandas 2.2.3 run with a tampered CSV, fresh Colab runtime run; all charts and both PDFs inspected | README, `quality_gate_v2.1.md` |

## 2. Which results changed and why

Only the basket change (item 7) changes results. Matched change -204.38 KZT (-8.02 pp) vs −193.85 (−7.88); H1 -6.83 pp (p = 2.2e-08) vs −6.09 (1.41e-05); H2 16.5% vs 38.8% (p = 0.00112) vs 16.8% / 51.5% (2.66e-08); CMH p = 0.037 vs 1.16e-07. All three H0 are still rejected, but the H2 effect is markedly smaller: paint orders near 5,000 KZT were a large part of the loss-making orders just above the threshold. Dead zones are deterministic and unchanged. Full table: `CHANGELOG.md`.

## 3. What could not be confirmed

- **Which 2025 appendix version was in force** in Feb–Jun 2025 (S04a or S04b). Immaterial for the results (≤ 0.11 KZT per order).
- **Whether paint and 1 L oil were deliverable in Feb–Jun 2025 or Feb–Jun 2026.** The Express-only and restrictions lists are dated December 2026; earlier versions are not public. They are excluded from both periods (conservative); the "Version 2 basket" scenario shows the results with them.
- **Exact leaves "Обои" and "Хозяйственное мыло"** were not located in the 45-page commission table; every row of their sections carries 10.9%, which is the rate used.
- The commission gap (12.5% vs 1.16 × 10.9%) remains unexplained (three readings tested, as in v2).
- No real seller margins exist publicly; all margin results remain simulated estimates.
