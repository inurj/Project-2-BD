# Presentation and verification cleanup — 13 December 2026

ChatGPT independently re-ran all 27 code cells using the documented offline fallback and recalculated the statistical tests from the exported CSVs. Numerical results reproduced; environment and chart-rendering differences are not analytical changes. Removed repeated version history from the README opening and notebook title; retained historical amendments, audits and disclosure. Clarified test labels, separated H0/H1 in the memo, added direct source links and a direction-of-bias statement in the data note, and corrected display-only rounding and attribution. No datasets, analytical calculations, statistical tests, seed or existing chart files were changed. The original input archive remains unchanged.

# CHANGELOG

## Final text integration — 2026-12-13 (text and presentation only; no analytical change)

- Baseline: version 2.2.1 (technical corrections). Earlier entries below are kept unchanged as records.
- The approved edited English text (125 fragment identifiers MM, DN, RD, NB, AS, EV) was placed in `README.md`, `memo.pdf` and `data_note.pdf` (wording in `tools/make_pdfs.py`), 14 Markdown cells of `analysis.ipynb`, `documentation/assumptions.md` and `sources/evidence_summary.md`. Where the edited text differed from verified version 2.2.1 values or corrections, version 2.2.1 was kept: the matched effect is shown as 204.38 = 149.71 + 54.67 KZT in the memo and README, the memo tiles keep the version 2.2.1 wording "2025 vs 2026 rules" and "starting at 5,000 ... nets less than 4,999 ... commission excl. VAT", the memo bottleneck keeps "the fee steps up at 5,000 and 10,000 KZT" (the tariff rises at the threshold), and the reproduction instructions use the Colab upload and local Jupyter routes.
- Not edited, kept as records: `research_plan.md` (plan and amendments), the earlier entries of this changelog, `AUDIT_RESPONSE.md`, `AUDIT_RESPONSE_v2.1.md`, `documentation/validation_report.md` and `documentation/quality_gate_v2.1.md`. The memo chart image (`charts/memo_band_effect.png`) is unchanged, so its title keeps the earlier wording.
- Notebook section 7: the cleaning list now renders as seven separate items in order 1–7 (in version 2.2.1, items 5 and 6 were joined on one line).
- Author fields show the author's name only. The course group, the student ID, personal e-mail addresses and repository placeholders are not in the project files; no repository URL is stated, because none has been created.
- Memo and data note titles carry no version label; both were regenerated and remain one page each.
- `documentation/AI_assistance.md` updated with the editorial passes of 13 December 2026, the ChatGPT technical correction (version 2.2.1) and this integration.
- Unchanged and verified: all CSV datasets, notebook code cells and saved outputs, seed 42, hypotheses, tests, charts, tariff calculations and source tables. A clean re-run of the notebook reproduced the SHA-256 hashes of the datasets and result files of version 2.2.1 (see the final verification report delivered with the project).

## Version 2.2.1 — 2026-12-13 (technical corrections only)

- Corrected rounding of the matched effect in the memo and README: 149.71 + 54.67 = 204.38 KZT. Removed internal version labels from the two PDF headers.
- Fixed the order of the seven cleaning-list items and escaped mathematical absolute-value bars in three Markdown tables.
- Replaced dummy repository URLs with working upload/local reproduction instructions. No public repository URL has been supplied or verified; the earlier 2.1-final entry describing the link as filled in is not the current status.
- Updated the AI-assistance disclosure to distinguish requested editorial work from confirmed student approval and to state the individual-work requirement.
- Preserved all datasets, notebook code and saved outputs, source tables, result tables and charts from 2.2.

## Version 2.2 — 2026-12-13 (editorial revision of the English text; no analytical change)

- Wording revised for clarity in `memo.pdf`, `data_note.pdf` (text in `tools/make_pdfs.py`), `README.md`, seven Markdown cells of `analysis.ipynb`, `documentation/assumptions.md` and `sources/evidence_summary.md`. Every number, threshold, caveat, limitation, source reference and table value is unchanged.
- Kept verbatim as records: `research_plan.md` (plan and amendments), this changelog's earlier entries, `AUDIT_RESPONSE.md`, `AUDIT_RESPONSE_v2.1.md`, `documentation/validation_report.md`, `documentation/quality_gate_v2.1.md` and the hypothesis statements.
- Author line filled in on the memo and data note.
- Memo layout: table padding and spacing reduced slightly so the revised text stays on one page.
- Unchanged and verified by SHA-256 against version 2.1: `data_raw.csv`, `data_clean.csv`, `data_dictionary.csv`, all files in `outputs/`, `charts/` and `sources/` except `sources/evidence_summary.md`, and every code cell and output of `analysis.ipynb`.

## Version 2.1 final — 2026-12-12 (submission preparation; no analytical change)

- Results, data, seed, hypotheses and tests unchanged: `data_clean.csv` and `outputs/results_summary.json` have the same SHA-256 as in version 2.1 after a fresh local re-run.
- Added `sources/statgov_download_success_log.csv` (the successful live download in the version 2 Colab run, recovered from the saved notebook output; per-file rows were not recoverable and are not reconstructed) and `sources/statgov_download_failed_log.csv` (failed attempts, kept separate). The earlier container-only failure file was merged into the latter.
- README: reproduction instructions for readers opening the notebook from GitHub (Colab link and local Jupyter); author details and repository link filled in.
- `documentation/AI_assistance.md`: the student's and the AI assistant's roles stated precisely.
- Removed internal working files: the version 2 quality gate (superseded by `documentation/quality_gate_v2.1.md`), a status checkpoint note and a rubric self-check.

## Version 2.1 — 2026-12-12 (targeted revision after a second independent audit)

Versions 1 and 2 are preserved unchanged (`project2-kaspi-v1`, `project2-kaspi-v2` and their ZIPs). Seed (42), hypotheses, tests, windows, tariff tables, commission readings and the simulation model are unchanged. The basket change is a dated **post-hoc Amendment 2** (`research_plan.md`). The table is generated by the notebook (`outputs/v2_v21_comparison.csv`).

### Headline numbers: version 2 vs version 2.1

| Metric | Version 2 | Version 2.1 | Why it changed |
|---|---|---|---|
| Main-basket products | 12 (incl. water-based paint and 1 L sunflower oil) | 10 (paint and 1 L sunflower oil moved to sensitivity) | current Kaspi lists: building paints Express-only (S25); vegetable oils max 0.5 L per item (S26) |
| Official price observations (all items / main basket) | 6,570 / 2,380 (main-basket count first reported in 2.1) | 6,570 / 1,980 | auditor asked for the main-basket count separately; the all-item count is unchanged |
| Category shares (simulated) | groceries 50.4%, personal care 25.3%, home improvement 16.1%, household chemicals 8.3% | groceries 50.4%, personal care 29.5%, home improvement 10.1%, household chemicals 10.0% | same illustrative rule (each product equally likely) on 10 products |
| H1 diff, pp (Welch p) | -6.09 (1.41e-05) | -6.83 (2.22e-08) | different products in the 10,000-14,999 KZT band (no paint, no oil) |
| H1 n (2025/2026) | 80/75 | 96/93 | same reason |
| Matched change, KZT (pp) | -193.85 (-7.88) | -204.38 (-8.02) | same reason |
| Tariff / VAT effect, KZT | 145.87 / 47.98 | 149.71 / 54.67 | same reason |
| Loss share, 2025 -> 2026 rules | 20.3% -> 42.2% | 20.3% -> 41.0% | same reason |
| H2 loss share 4-5k / 5-6k (p) | 16.8% / 51.5% (2.66e-08) | 16.5% / 38.8% (0.00112) | different products near 5,000 KZT |
| H2 CMH chi2 (p), common OR | 28.09 (1.16e-07), 5.60 | 4.33 (0.0374), 2.47 | basket change; the CMH formula itself reproduced statsmodels exactly in v2 and v2.1 |
| Dead zones 2026 (city / nationwide) | 5,000-5,662 & 10,000-10,530 / 5,000-5,795 & 10,000-10,662 | 5,000-5,662 & 10,000-10,530 / 5,000-5,795 & 10,000-10,662 | deterministic: depend only on tariff, commission and VAT, not on the basket |
| Share of P2026 orders in a dead zone | 4.2% | 3.8% | different order values and weights |
| Sensitivity: matched change range, pp | -11.46 to -6.20 | -11.46 to -5.28 | one scenario added (version 2 basket); home-improvement scenario now wallpaper only |
| Sensitivity: H1 / H2 rejected | 23 of 24 / 23 of 24 | 25 of 25 / 24 of 25 | see section 16 |
| Saved extract SHA-256 check | only the embedded copy was checked | every run (saved CSV and embedded copy) | auditor request |

**Reproduction check.** The sensitivity scenario "Version 2 basket" (paint and 1 L oil added back) gives a matched change of −193.85 KZT (−7.88 pp), exactly version 2's value, so every difference above comes from the basket change.

### Changes and reasons

| # | Audit item | Change | Result changed? |
|---|---|---|---|
| 1 | Two versions of the 3 Feb 2025 appendix | Both documented as S04a (9 clauses, exact .11 values, calculated-weight clauses 7–9) and S04b (6 clauses, rounded values, no such clauses). The unsupported statement that calculated-weight rules first appeared in 2026 was removed from `sources/evidence_summary.md`; the wrong "same table" note in the v2 registry and validation report corrected | No (model already used S04a; difference ≤ 0.11 KZT) |
| 2 | Hypothesis labels in the memo | Memo now uses the notebook and research-plan names H1, H1-matched and H2, each with its H0 and alternative | No |
| 3 | Dead-zone conditions | Memo, README and notebook state that the ranges hold for 10.9% commission, parcels ≤ 5 kg, the given direction, and either VAT status (ranges identical with and without VAT recovery; KZT reduction differs); 6.4% and heavier-parcel ranges given | No (deterministic values unchanged) |
| 4 | Main-basket observation count | Reported separately: 1,980 observations of the main basket vs 6,570 of all items (`outputs/main_basket_price_observations.csv`, summary JSON, README, data note) | New figure |
| 5 | SHA-256 of the saved CSV | Checked on every run; mismatch → file set aside as `*.UNVERIFIED.csv`, verified embedded copy used, visible WARNING; WARNING also if downloaded originals differ from the extract or a file hash differs | No (tested with a tampered file: identical results) |
| 6 | CMH continuity correction | Correction capped at \|ΣA − ΣE\| (as in R); validated against statsmodels `StratifiedTable` (agreement to 1e-14) and an edge-case test. The v2 value 28.09 was reproduced exactly by statsmodels, so the v2 number itself was correct | No (CMH changes only through the basket) |
| 7 | Categories and commissions | Row of each product located in the 2026 commission table; all rates match (`documentation/commission_verification.csv`). In the same check, Kaspi's current Express-only and restrictions lists showed that paint and 1 L sunflower oil are not eligible for regular Kaspi Delivery → moved to sensitivity (Amendment 2) | **Yes**: main basket 12 → 10 products; all simulated results change (table above) |
| 8 | Recommendation wording | "Remove dead zones" replaced by: smaller intermediate steps would narrow the zones and remove them only if the fee rose no faster than the price | No |
| 9 | Deterministic vs simulated vs real | Stated in notebook section 17, README results table (new "Type" column), memo (three labelled boxes) and summary JSON (`evidence_type`) | No |
| 10 | Instructor requirements | The project brief in the project folder was checked: it sets the repo structure, the 1-page memo with problem, bottleneck, H1, H0, result and advice, the rubric and the email format; it contains **no rules on AI assistance**. AI use stays disclosed in `documentation/AI_assistance.md` | No |
| 11 | Documents | README, memo, data note, validation report, assumptions, evidence summary, source registry (S04a/S04b, S24–S27), eligibility table, research plan (Amendment 2), defect log, AI disclosure updated only where needed | — |
| 12 | Clean re-run | Notebook re-run locally and in a fresh Colab runtime; charts and both PDFs re-rendered and inspected | — |

## Version 2 — 2026-12-12 (revision after independent audit)

Version 1 is preserved unchanged in `project2-kaspi-v1` (and `Kaspi_Data_Analytics_Project2_v1.zip`). All version 2 changes are a dated **post-hoc amendment** (`research_plan.md`, Amendment 1). Numbers below are generated by the notebook (`outputs/v1_v2_comparison.csv`).

### Headline numbers: before and after

| Metric | Version 1 | Version 2 | Why it changed |
|---|---|---|---|
| Products in dataset | 33 (incl. cement, dry mixes, alcohol, spray) | 12 eligible, comparable products | cement and dry mixes are on Kaspi's restricted list; alcohol and spray restricted; others not comparable |
| Category mix | 20% each of 5 categories | illustrative: each product equally likely | no public data on Kaspi's mix; alternatives tested in section 16 |
| H1 diff, pp | -18.92 | -6.09 | heavy building materials paid weight fees from 10,000 KZT in 2026; they are no longer in the data |
| H1 Welch p | 6.51924e-09 | 1.40588e-05 | follows from the smaller, eligible-only gap |
| H1 n (2025/2026) | 109/129 | 80/75 | different product mix |
| Matched change, KZT | -396.48 | -193.85 | lighter, cheaper orders; no 50 kg bags |
| Matched change, pp | -9.38 | -7.88 | same reason |
| Tariff effect, KZT | 340.11 | 145.87 | same reason |
| VAT effect, KZT | 56.37 | 47.98 | smaller fees on lighter orders |
| Loss share, 2025 rules | 0.244 | 0.203 | different mix and costs |
| Loss share, 2026 rules | 0.441 | 0.422 | different mix and costs |
| H2 loss share 4-5k / 5-6k | 11.7% / 55.7% | 16.8% / 51.5% | different products near 5,000 KZT |
| H2 chi2 (p) | 49.82 (1.69e-12) | 30.94 (2.66e-08) | same |
| Wilcoxon p (matched) | printed as 0.0 | < 0.001 (exact value below 1e-300, floating-point underflow) | display fix |
| Dead zone 5,000, city | 5,000-5,663 (end mislabelled) | 5,000-5,662 (recovers at 5,663) | interval now ends one tenge before the recovery price |
| Share of orders in dead zone | 5.1% (1 kg assumed) | 4.2% (own weight) | uses each order's weight |
| VAT-payer commission base | order value / (1 + VAT) (incorrect) | full order value (S23) | Kaspi: commissions are the same for all partners |

### Changes and reasons

| # | Area | Change | Reason (audit item) |
|---|---|---|---|
| 1 | Delivery eligibility | Cement and dry building mixes removed; ethyl alcohol (flammable) and Aqualor spray (aerosol) removed; Flemoxin removed (2025 pack size unknown); medicines and washing powder moved to sensitivity runs; quantity caps keep liquids ≤ 5 L; every order checked against 250 kg and 5 L | Kaspi restricted-categories list S20, guide pages S21, medicine-delivery report S22 (audit 1) |
| 2 | Eligibility documentation | New `documentation/product_eligibility.csv` (33 products, source and decision for each) | audit 1 |
| 3 | Commission and VAT | Three readings of the published rates (A main, B and C sensitivity); VAT-registered sellers pay commission on the full order value, not on value / (1 + VAT); new validation tests | S05, S06, S23 (audit 3) |
| 4 | Provenance | `sources/statgov_source_files.csv` (URL, publication date, Last-Modified, bytes, SHA-256, sheets, header row, unit text for all 10 files); `sources/statgov_row_references.csv` (329 rows with sheet and cell range); extract verified against the originals; the notebook checks file hashes; success log and refresh attempts are separate files; v1 `statgov_download_log.csv` (failures written over the success record) removed | audit 4 |
| 5 | Unit comparability | Washing powder (500 g vs 1 kg) and Flemoxin excluded from the main basket; wording changes flagged; black tea dropped in a sensitivity run | audit 4 |
| 6 | Simulation | Mix labelled illustrative (each eligible product equally likely); 11 re-simulated scenarios (equal category shares, grocery-focused, personal care + household chemicals, lightweight goods, home-improvement heavy, without black tea, with washing powder, with medicines, single-unit orders, larger quantities, wider procurement dispersion); explanation that a larger simulated n adds no evidence | audit 5 |
| 7 | Statistics | Matched counterfactual named the main method; H1 caveat on price and composition; category-standardised H1; H2 stratified CMH test and composition tables; note on mechanical significance; Wilcoxon and paired p shown as "< 0.001" with an underflow note; CIs described as conditional | audit 6 |
| 8 | Dead zones | Intervals end at recovery price − 1; weight-specific zones at 10,000 / 15,000 KZT; order share uses each order's own weight; three concepts reported separately; VAT-payer net revenue corrected | audit 7 |
| 9 | Recommendations | No blanket price advice; tariff effect separated from profitability; full pilot design (unit, arms, primary metric, guardrails, duration, data, success criteria) | audit 8 |
| 10 | Memo and data note | New title and layout; official facts and modelled estimates separated; data note covers provenance, eligibility and appropriate uses | audit 9 |
| 11 | Reproducibility | Tested versions pinned in `requirements.txt` (two environments, identical results); `tools/make_pdfs.py` regenerates the PDFs from `outputs/results_summary.json` | audit 10 |
| 12 | Chart labels | Counterfactual chart shows n per band; dead-zone labels show the interval and the recovery price separately | audit 7 |

### Unresolved

See `AUDIT_RESPONSE.md`, section "Not resolved".
