# Assumptions (version 2.1)

Assumptions marked **[v1]** were fixed in `research_plan.md` before the version 1 dataset was generated. Those marked **[A1-2026-12-12]** come from the post-hoc Amendment 1, which was written after the version 1 results were known, and **[A2-2026-12-12]** marks Amendment 2 (version 2.1). Modelled values are tested in the sensitivity analysis (notebook section 16). They were **not** tuned to obtain significant results. The seed (42) was set once and never changed.

## A. Rules (from documents)

| # | Assumption | Basis | Risk if wrong | Tested? |
|---|---|---|---|---|
| A1 [v1, documented in A2] | 2025 delivery tariffs = contract appendix valid from 3 Feb 2025, exact values (x.11 KZT), version S04a. A second published version S04b has rounded values | S04a, S04b | Very low (≤ 0.11 KZT per order) | n/a |
| A2 [v1] | 2026 delivery tariffs = contract appendix from 1 Jan 2026, exact values (x.14 KZT) | S03, S01 | Low | n/a |
| A3 [v1] | Tariffs did not change inside 3 Feb–30 Jun of either year | No version with different steps found (S01, S03, S04a, S04b) | Medium | No (limitation) |
| A4 [v1] | Order-value bands are lower-inclusive | Wording "от 5000 до 10000" in S03 | Low | Yes: upper-inclusive variant |
| A5 [v1] | Weight bands are upper-inclusive | Wording "до 5 кг" | Low | Indirectly |
| A6 [A1-2026-12-12] | **Commission reading A (main):** the published excl.-VAT rate (10.9% / 6.4%) is exact and VAT of the year is added. The published incl.-VAT rates (12.5% / 7.3%) are not 1.16 × these rates; the gap is unexplained | S05, S06, S23 ("НДС начисляется отдельно по действующей ставке") | Medium | Yes: reading B (12.5% incl. VAT charged in 2026, same excl.-VAT rate in 2025) and reading C (2025 = 12.5% incl. 12% VAT) |
| A7 [v1] | VAT 12% in 2025, 16% in 2026 | S13, S16 | Low | n/a |
| A8 [v1, corrected in A1] | Base-case seller is not VAT-registered, so VAT on fees is a cost. A VAT-registered seller pays commission on the **full order value** (corrected; v1 used value / (1 + VAT)) and recovers VAT on fees, purchases and packaging | S16, S23 | Medium | Yes: VAT-registered seller scenario |
| A9 [v1] | Fees only for delivered orders; returns and cancellations out of scope | S01, S03 | Medium | No (limitation) |
| A10 [v1] | No promotions, instalment surcharges, advertising or Kaspi subsidies | Scope | Medium | No (limitation) |
| A11 [v1] | Turnover tax (4% in 2026) not included in contribution margin | Definition | Margins lower in both years | No (limitation) |

## B. Delivery eligibility [A1-2026-12-12]

| # | Assumption | Basis | Risk if wrong | Tested? |
|---|---|---|---|---|
| E1 | Products on Kaspi's restricted list (cement, dry mixes) cannot be sent with Kaspi Delivery in either year | S20 (dated Jul 2025; 2025 status unknown) | If they were allowed in early 2025, the 2025 baseline is understated for those goods; excluding them from both years keeps the comparison like-for-like | Not needed: excluded from both years |
| E2 | Flammable liquids (ethyl alcohol) and pressurised sprays (Aqualor) are excluded | S20 addendum ("certain aerosols", "flammable liquids") | Conservative: some may be allowed | No |
| E3 | Medicines excluded from the main basket because the Feb–Jun 2025 delivery channel is not verified | S22 (express pharmacy delivery from Jul 2025) | Medicines may have been sold with Kaspi Delivery | Yes: "Main basket + medicines" and "Lightweight goods incl. medicines" |
| E4 | Liquids ≤ 5 L and weight ≤ 250 kg per order | S20 addendum | Low | Checked for every order |
| E5 | All 20 stat.gov.kz cities are on the Kaspi Delivery map | S21 (regional centres); map not archived | Low | No |
| E7 [A2-2026-12-12] | Products that fail Kaspi's **current** lists are excluded from both periods: water-based paint (Express-only, S25) and 1 L sunflower oil (vegetable oils ≤ 0.5 L, S26) | S25, S26 (Dec 2026; earlier status unknown) | If they were allowed earlier, the basket is narrower than necessary; results with them are shown in the 'Version 2 basket' scenario | Yes: 'Version 2 basket' scenario |
| E6 | Washing powder (500 g vs 1 kg) and Flemoxin (pack size unknown in 2025) are not comparable between years | Official item names | Low | Washing powder: sensitivity with 2025 price × 2 |

## C. Simulated order characteristics (seed 42)

| # | Assumption | Value | Basis | Tested? |
|---|---|---|---|---|
| B1 [v1] | Price reference | Official stat.gov.kz average price, same item, city and month | S14 | n/a (real input) |
| B2 [v1] | Seller price deviation | lognormal, σ = 0.10 | No Kaspi price data | No |
| B3 [A1, basket changed in A2] | Product mix (**illustrative**) | each of 10 eligible products equally likely (groceries ≈ 50%, personal care ≈ 30%, home improvement ≈ 10%, household chemicals ≈ 10%) | No public data on Kaspi's order mix | Yes: 5 alternative mixes and 4 alternative baskets |
| B4 [v1, caps changed in A1] | Quantity per order | geometric, category-specific; cap 15 for wallpaper (caps of 5 for oil and paint apply only in sensitivity runs) | Plausible basket sizes | Yes: single-unit orders; 2× extra units |
| B5 [v1] | Delivery direction | 60% in-city, 40% nationwide | No public split | Yes: all in-city / all nationwide |
| B6 [v1] | Procurement-cost ratio | Beta, means 0.60–0.75, concentration 40 | Everyday goods | Yes: ±10 pp; concentration 10 |
| B7 [v1] | Packaging cost | 120 / 350 / 700 KZT by weight step | S18 uses 150 KZT | Yes: ×0.5, ×2 |
| B8 [v1] | Chargeable weight | unit weight × quantity + 0.10 kg; food sold per kg modelled as 1 kg packs; wallpaper roll 1.5 kg | Item descriptions; some estimates | Yes: weight × 1.5; +0.5 kg |
| B9 [v1] | Order dates | uniform within month, February from the 3rd | Analysis windows | n/a |

## D. Interpretation

All margin results are **conditional modelled estimates** for simulated orders, not measurements of real Kaspi sellers' profits. Confidence intervals and p-values describe variation inside the simulation and are conditional on the assumptions above. A larger simulated n would only narrow them and would not add empirical evidence.
