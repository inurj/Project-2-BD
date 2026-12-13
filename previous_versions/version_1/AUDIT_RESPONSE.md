# Response to the independent audit of version 1 (12 December 2026)

Version 1 is preserved unchanged. Every change is listed in `CHANGELOG.md` with before/after numbers; the methodological change is documented as a dated post-hoc amendment in `research_plan.md`.

## Fixed

| Audit item | What was done | Evidence |
|---|---|---|
| 1 Delivery eligibility (critical) | Kaspi's restricted list read in full (S20); cement and dry mixes removed from both years; ethyl alcohol and Aqualor spray removed; Flemoxin removed; medicines and washing powder moved to sensitivity runs; liquids capped at 5 L; every order checked against 250 kg and 5 L | `documentation/product_eligibility.csv`; notebook section 9; `outputs/dataset_rule_checks.csv` |
| 2 Audit diagnostics | v1 results kept and compared; differences explained (mainly removal of 50 kg / 25 kg bags) | `outputs/v1_v2_comparison.csv`, CHANGELOG |
| 3 Commission base for VAT payers | Commission on the full order value for all sellers (S23); tests added | notebook section 8, `outputs/tariff_validation_tests.csv` |
| 3 Commission readings | Readings A (main), B, C implemented and run through all tests | `outputs/sensitivity_scenarios.csv` |
| 4 Provenance | 10 originals retrieved; URL, publication and server dates, bytes, SHA-256, sheets, header row, unit text; 329 row references; extract verified against originals; separate success registry and per-run refresh log; notebook hash check | `sources/statgov_source_files.csv`, `sources/statgov_row_references.csv`, `outputs/statgov_refresh_attempts.csv` |
| 4 Unit comparability | Washing powder (500 g vs 1 kg) and Flemoxin excluded from the main basket; wording changes flagged; black tea tested | eligibility table; scenarios |
| 5 Simulation | Mix labelled illustrative; 11 re-simulated scenarios; "simulated, not real transactions" in every chart; text on why a larger n adds no evidence | notebook sections 9 and 16 |
| 6 Statistics | Matched counterfactual named the main method; H1 caveat and category-standardised estimate; H2 composition and stratified CMH; mechanical-significance note; "< 0.001" with underflow note; conditional CIs | notebook sections 4, 12–14 |
| 7 Dead zones | Own weight per order; interval ends at recovery − 1; weight-specific zones; three concepts reported separately; no blanket price advice | notebook section 15, `outputs/dead_zones.csv`, `outputs/dead_zone_order_share.csv` |
| 8 Recommendations | Tariff effect separated from profitability; pilot with randomisation unit, arms, primary metric, guardrails, duration, data and success criteria; share of listings outside dead zones not used as success | notebook section 18 |
| 9 Memo and data note | Required title; executive summary, three key numbers, compact chart, facts vs estimates; data note covers all requested items; both one page, rendered and inspected | `memo.pdf`, `data_note.pdf` |
| 10 Files and reproducibility | Clean Colab runtime: live download of all 10 files, all hashes matched, extract identical to originals, same results; all listed files updated; tested versions pinned (identical results with pandas 3.0.5 and 2.2.3); PDF generator `tools/make_pdfs.py`; README states which files the notebook does not generate | README, requirements.txt |

## Not resolved (and why)

1. **Historical eligibility.** The restricted list is dated July 2025. Whether the same rules applied in Feb–Jun 2025 cannot be established from public sources. Mitigation: restricted products are excluded from both years.
2. **Medicines channel.** Not on the restricted list, but how medicines were delivered in Feb–Jun 2025 is not documented publicly. Kept out of the main basket; tested in two scenarios.
3. **Commission gap.** Why 12.5% (incl. VAT) ≠ 1.16 × 10.9% is not explained by any source found. Three readings are tested; the matched effect changes by at most about 0.2 pp between them.
4. **2025 commission table.** Not found (guessed file names returned 404); Kaspi states the excl.-VAT rate did not change.
5. **Original XLSX files** are not in the ZIP: no explicit reuse licence was found and the build environment could not store the binaries. Hashes, URLs and row references allow anyone to verify them.
6. **Order data remain simulated.** No public data on Kaspi order mix, quantities, costs or direction exist. Results are conditional modelled estimates.
7. **Some unit weights are estimates** (wallpaper roll, bottles); food priced per kg is modelled as 1 kg packs (unusual for tea). Weight scenarios show little effect.
8. **Non-significant sensitivity results** are reported, not removed: H1 is not rejected with wider procurement dispersion (p = 0.38) and H2 is not rejected for personal care + household chemicals only (p = 0.081).

No grade is implied by this response. Nothing has been published or submitted.
