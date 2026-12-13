# Validation report (version 2.1)

Version 2.1 rows are marked **[2.1]**. Everything else was re-run on 2026-12-12 and still holds unless a [2.1] row says otherwise.

All checks are executed inside `analysis.ipynb` unless marked *(manual)*; results are saved in `outputs/` and `documentation/cleaning_log.csv`. Status reflects the runs of 2026-12-12.

## 1. Source and rule validation

| Check | Result |
|---|---|
| 2026 tariffs: guide page (rounded, S01) vs contract appendix (exact, S03) | Consistent. Exact values used. |
| 2025 tariffs: two published versions of the appendix **[2.1, corrected]** *(manual, browser)* | Version 2 wrongly said both copies were the same. S04a: 9 clauses, exact values (699.11 …), calculated-weight clauses 7–9. S04b: 6 clauses, rounded values (699 …), no calculated-weight clauses. Same steps and thresholds; maximum difference 0.11 KZT excl. VAT per order. Model uses S04a. Which version applied in Feb–Jun 2025 is not stated. |
| Delivery eligibility *(manual, browser 2026-12-12)* | Restricted list S20 read in full: cement and dry mixes listed; paints, wallpaper, groceries, personal care and household chemicals not listed; addendum limits 250 kg, 5 L, 3 m, flammable/aerosol. Decisions for all 33 products in `documentation/product_eligibility.csv`. |
| Current delivery lists **[2.1]** *(manual, browser 2026-12-12)* | Express-only list S25 (2 pages): building, decorative and paint-and-varnish paints listed → water-based paint moved to sensitivity. Restrictions list S26 (6 pages): vegetable oils ≤ 0.5 L per item → 1 L sunflower oil moved to sensitivity. Cannot-be-sent list S27 (3 pages, newer than S20): none of the 10 main-basket products listed. Lists are dated Dec 2026; earlier versions are not public. |
| Commission category of each product **[2.1]** *(manual, browser)* | Row of each product located in S05 (`documentation/commission_verification.csv`): pasta, rice, buckwheat, tea, vegetable oils 6.4% / 7.3%; shampoo, toothpaste, toilet soap, household chemicals, wall finishing, paints 10.9% / 12.5%. All match the model. Toilet soap is filed by Kaspi under household goods (model: personal care; same rate). Exact leaves 'Обои' and 'Хозяйственное мыло' were not located; every row of their sections carries 10.9%. |
| Commission *(manual)* | S05 columns 10.9% / 12.5%, 6.4% / 7.3%, 13.5% / 15.5%; ratios 1.147, 1.141, 1.148 are not 1.16 or 1.12: **unresolved**, three readings tested. S23: commission is the same for all partners; VAT-payer base corrected. |
| VAT | 12% (2025), 16% (2026), S13 and S16. |
| Hand-calculated examples | Non-VAT payer, 10,000 KZT, 1 kg, city, 2026, cost 6,000, packaging 150: commission 1,264.40, margin 1,310.60. VAT payer, 11,600 KZT, no costs: commission 1,264.40, delivery 1,099.14, margin 7,636.46. Engine matches. |

## 2. Tariff and commission engine tests (`outputs/tariff_validation_tests.csv`)

25 of 25 tests passed: all tariff boundaries (999/1,000/1,001 … 15,000/15,001), weight steps, invalid inputs, margin arithmetic, VAT-payer commission base and margin, commission readings B and C.

## 3. Official price data (stat.gov.kz) and provenance

| Check | Result |
|---|---|
| Original files *(manual, browser 2026-12-12)* | All 10 XLSX retrieved with HTTP 200; bytes, SHA-256, Last-Modified, sheet names, header row and unit text recorded in `sources/statgov_source_files.csv`. |
| Extract vs originals *(manual)* | Canonical SHA-256 of the 329 matched rows (month, name, 21 values) computed in the browser from the original files and in Python from the saved extract: identical for each of the 10 months. Row references (sheet, row, name) also identical (hash `6c064fb823f40fdf`). |
| Saved-extract SHA-256 check **[2.1]** | The saved CSV is compared with the verified SHA-256 on every run. Tested by appending one line to the CSV: the notebook printed a WARNING, set the file aside as `*.UNVERIFIED.csv`, used the embedded verified copy and produced identical results. A WARNING is also printed if downloaded originals do not reproduce the extract or a file hash differs from the registry. |
| Hash check in the notebook | Each downloaded file is compared with the registry hash; a mismatch or failure falls back to the verified extract. Local run: download blocked by the container network (logged in `outputs/statgov_refresh_attempts.csv`); Version 2 Colab run: 10 of 10 downloads succeeded with matching hashes; version 2.1 Colab run: download did not complete within the 4-minute budget, embedded verified extract used. Success log not touched in either case. |
| Real data issues fixed | 1,786 values with space thousands separators; 10 missing values (`...`); 180 rows with changed or misspelt names harmonised; 102 rows outside the basket dropped. |
| Unit comparability | Washing powder 500 g (2025) vs 1 kg (2026) and Flemoxin (2025 pack size not stated) kept out of the main basket; wording changes flagged (black tea, buckwheat, sunflower oil, wallpaper). |
| Final reference table | 6,570 observations, 33 items, 20 cities. **[2.1]** Main basket counted separately: 1,980 observations of the 10 main-basket items (2025: 1,000; 2026: 980; `outputs/main_basket_price_observations.csv`); the version 2 12-item basket had 2,380. Fingerprint `aca4067cf61de5bd` (same as version 1: the price data did not change). |

## 4. Order dataset

| Check | Result |
|---|---|
| Size | 4,000 rows (2,000 per period), 35 columns; numeric, categorical, date and target columns present. |
| Eligibility | 0 orders outside the main basket, above 250 kg or above 5 L (max 22.6 kg, max 2.4 L). |
| Duplicates, missing values, dates, ranges | 0 violations. |
| Financial identity, tariff recomputation | 0 violations / mismatches. |
| Outliers (1.5 × IQR) | 616 (value), 413 (weight), 99 (margin) flagged and kept. |
| Personal data | None. |
| Data dictionary | 35 entries, asserted to match columns and dtypes. |

## 5. Statistical checks

| Check | Result |
|---|---|
| H1 Welch | n = 96/93; Mann–Whitney gives the same decision (p = 1.3e-08); category-standardised difference -6.66 pp vs crude -6.83 pp. |
| Matched paired test | Differences are deterministic and discrete; Wilcoxon reported; p-values underflow and are shown as "< 0.001". |
| H2 chi-square | n = 85/85; all expected counts ≥ 5; robustness: city only p = 0.010, window ±500 KZT p < 0.001, nationwide only p = 0.066 (same direction, smaller n = 70). CMH stratified by category × direction: χ² = 4.33, p = 0.037, common OR 2.47. |
| CMH implementation **[2.1]** | Continuity correction written as (\|ΣA − ΣE\| − c)² / ΣVar with c = min(0.5, \|ΣA − ΣE\|) (as in R's `mantelhaen.test`; the uncapped form gives a positive statistic when \|ΣA − ΣE\| < 0.5). Checked against statsmodels `StratifiedTable.test_null_odds(correction=True)`: statistic, p and common OR agree to 1e-14 (`outputs/cmh_library_check.csv`); an edge-case test confirms the cap. The version 2 value (28.09, p = 1.16e-07) was reproduced exactly by statsmodels, so the version 2 number was not wrong; the change is a safeguard. |
| Sensitivity | 25 scenarios (one added in 2.1: the version 2 basket, which reproduces version 2's matched change of −193.85 KZT exactly). Matched change -5.28 to -11.46 pp (negative in all). H1 rejected in 25 of 25. H2 rejected in 24 of 25 (not with personal care + household chemicals only, p = 0.081). Loss-making share 18.9%–73.2%. |
| Library versions | Same `results_summary.json` (all values) with pandas 3.0.5 and pandas 2.2.3 (re-checked for 2.1 with the tampered-CSV run, which used the embedded copy). `data_clean.csv` SHA-256 identical across both runs. |
| Colab run | Version 2: fresh runtime, Run all, 12 Dec 2026 (pandas 2.2.3): no errors; live download of all 10 files; all SHA-256 hashes matched; extract identical to originals; executive summary identical to the local run. Record: `sources/statgov_download_success_log.csv`. |
| [2.1] Colab run | Fresh runtime, Run all, 12 Dec 2026 (pandas 2.2.3): no errors; 9 charts rendered; extract SHA-256 verified, 0 warnings; CMH equals statsmodels; reproduction check −193.85 KZT; executive summary identical to the local run. Live download did not complete (10 failed attempts within the time budget); embedded verified extract used. |

## 6. Limitations not removable by validation

Simulated order characteristics; no real Kaspi order data; delivery lists for Feb–Jun 2025 and Feb–Jun 2026 and the 2025 commission table not public; commission rate gap unexplained; returns, promotions, advertising and turnover tax not included; tariffs assumed stable inside each window.
