# Final quality gate — version 2.1 (12 December 2026)

Version 2.1 is a targeted revision after a second independent audit. The seed (42), the simulation model and the pre-registered tests are unchanged. Every row below was re-checked for this version.

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Tariff appendix versions | PASS. Both published versions of the 3 Feb 2025 appendix documented: S04a (9 clauses, exact values, billing-weight rules) and S04b (6 clauses, rounded values). The unsupported claim that billing-weight rules first appeared in 2026 was removed | `sources/source_registry.csv`, `sources/evidence_summary.md` |
| 2 | Hypothesis notation | PASS. H0/H1 wording for H1, H1-matched and H2 is identical in the notebook, `research_plan.md` and `memo.pdf` | memo "H0 / H1" row |
| 3 | Dead-zone applicability | PASS. Memo, data note, README and notebook state the conditions: commission rate (headline ranges for 10.9% excl. VAT; 6.4% given separately), parcel weight band (≤ 5 kg headline), in-city vs nationwide direction, and VAT-payer status (ranges identical, KZT loss differs) | section 15 |
| 4 | Main-basket observations | PASS. 1,980 official price observations for the 10-product main basket (2025: 1,000; 2026: 980), reported separately from all 6,570 observations; 2,380 for the version 2 12-item basket | `outputs/main_basket_price_observations.csv` |
| 5 | Extract SHA-256 check | PASS. Checked on every run; a tampered copy was tested (pandas 2.2.3): WARNING printed, file set aside as `*.UNVERIFIED.csv`, verified copy used, `data_clean.csv` unchanged | section 6, `validation_report.md` |
| 6 | CMH continuity correction | PASS. Capped correction min(0.5, \|ΣA−ΣE\|); equals statsmodels `StratifiedTable` to within 3e-15 (chi² 4.330, p = 0.0374, OR 2.47); edge case \|ΣA−ΣE\| < 0.5 gives 0 | `outputs/cmh_library_check.csv` |
| 7 | Category and commission per product | PASS with a gap. All 12 rates match the 2026 commission table (S05); the exact leaves for wallpaper and household soap were not located, but every leaf in their sections is 10.9% | `commission_verification.csv` |
| 8 | Current delivery lists | Changed. Paint (Express-only list, S25) and 1 L sunflower oil (vegetable oils ≤ 0.5 L, S26) moved to sensitivity; no other basket item is on S25–S27. Lists are dated Dec 2026; earlier status not confirmed | `product_eligibility.csv` |
| 9 | Recommendation wording | PASS. An intermediate tariff step can narrow dead zones; it removes them only if the fee rises no faster than price | memo, notebook section 18 |
| 10 | Evidence types separated | PASS. Real evidence, deterministic tariff effects and simulated estimates are labelled separately in README, memo, data note and `results_summary.json` (`evidence_type`) | memo boxes |
| 11 | Hypothesis tests re-run | PASS. H1 p = 2.22e-08; H2 p = 0.00112 (CMH p = 0.0374) | sections 12, 14 |
| 12 | Matched counterfactual | PASS. −204.38 KZT (−8.02 pp); tariff 149.71 + VAT 54.67 adds up (assert) | section 13 |
| 13 | Reproduction of version 2 | PASS. The "version 2 basket" scenario gives −193.85 KZT (−7.88 pp), exactly the version 2 value | section 17, `outputs/v2_v21_comparison.csv` |
| 14 | Sensitivity | PASS. 25 scenarios; H1 rejected in 25, H2 in 24; the non-significant scenario is reported | `outputs/sensitivity_scenarios.csv` |
| 15 | Eligibility of simulated orders | PASS. 0 orders outside the basket; max weight 22.6 kg, max liquid 2.4 L | `outputs/dataset_rule_checks.csv` |
| 16 | Charts inspected | PASS. All 9 charts viewed after the final run; the counterfactual footnote no longer overlaps the axis label | `charts/` |
| 17 | Both PDFs inspected | PASS. One page each, rendered and viewed | `memo.pdf`, `data_note.pdf` |
| 18 | Clean Colab run | PASS. Fresh runtime, Run all: no errors; 9 charts rendered; extract SHA-256 verified, 0 warnings; CMH matches statsmodels; executive summary identical to the local run. Live stat.gov.kz download did not complete in this run (embedded verified extract used; logged) | README "Google Colab" |
| 19 | Instructor requirements | Checked against the brief: no AI-assistance rules found; structure, memo content and two H0s present | `AI_assistance.md` |
| 20 | Unresolved points listed | Done | `AUDIT_RESPONSE_v2.1.md` |
