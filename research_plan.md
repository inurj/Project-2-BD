# Research plan (pre-registered before any hypothesis test was run)

**Project:** Delivery Tariff Thresholds and Seller Contribution Margins on Kaspi.kz: a data-driven bottleneck analysis
**Plan fixed on:** 2026-12-12, before the analysis dataset was generated and before any test was run.
**Approved design:** Option A: 2025 vs 2026 comparison plus tariff-threshold analysis (approved by the student on 2026-12-12).

## 1. Business problem

From 1 January 2026 Kaspi.kz changed the delivery tariffs it charges marketplace sellers (S01, S03). Under the previous contract appendix (valid from 3 February 2025, S04), orders under 5,000 KZT were delivered free for the seller and orders of 5,000–15,000 KZT paid one flat fee. In 2026 every order pays, a new step appears at 10,000 KZT, and Kazakhstan's base VAT rate rose from 12% to 16% (S13), which raises the gross cost of every Kaspi fee for sellers who cannot recover input VAT.

**Stakeholders:** small and medium marketplace sellers (mainly sellers on the simplified tax regime, who cannot reclaim VAT), and Kaspi Marketplace pricing and seller-success teams.

**What we measure:** contribution margin per order, in KZT and as a percentage of order value.

**Groups and period:** orders of the same calendar window in two years. P2025 = 3 Feb – 30 Jun 2025 and P2026 = 3 Feb – 30 Jun 2026. Both start on 3 February, the first day of the 2025 tariff table.

**Decision supported:** where sellers should set prices relative to tariff thresholds, which order segments to monitor, and where Kaspi's seller tools could warn sellers before they list a loss-making price.

## 2. Bottleneck (proposed financial constraint)

Process: product listing and pricing → customer order → **order-value and weight classification into a tariff step** → delivery fee and commission charged → fulfilment → settlement → seller contribution margin.

The proposed bottleneck is the **tariff classification step**. An order that is priced just above a threshold (5,000 or 10,000 KZT in 2026) moves to a higher tariff step, and the extra delivery fee can exceed the extra revenue. This is a financial constraint, not a physical queue. The contractual rule itself is known. What is uncertain, and what we estimate, is how large the margin effect is for realistic orders and how many orders become loss-making.

**MECE reasons for reduced contribution margin (per order):**
1. Delivery tariff level and thresholds (order-value steps, weight steps, delivery direction). *Investigated first.*
2. Tax on Kaspi fees (VAT rate change 12% → 16%, recoverable or not depending on seller tax status).
3. Commission rate of the product category.
4. Seller-side product costs (procurement price and packaging).

Together these four cover every term of the contribution-margin formula, and each term belongs to one reason only.

## 3. Rules in force (verified)

| Item | P2025 (3 Feb – 30 Jun 2025) | P2026 (3 Feb – 30 Jun 2026) | Source |
|---|---|---|---|
| Delivery tariffs (excl. VAT) | Contract appendix table valid from 3 Feb 2025 (x.11 KZT values) | Contract appendix table valid from 1 Jan 2026 (x.14 KZT values) | S04, S03 |
| Tariff stability inside window | Same table in a copy of the appendix last modified on 15 Dec 2025; no other 2025 version found | Kaspi Guide page updated 16 Jun 2026 still shows the 1 Jan 2026 table | S04, S01 |
| Commission (excl. VAT) | **No 2025 table found.** Kaspi states the commission excluding VAT did not change on 5 Jan 2026 (S06); we apply the 2026 rates excl. VAT and test an alternative in sensitivity | 10.9% general; 6.4% groceries and medicines (table from 5 Jan 2026) | S05, S06 |
| VAT on Kaspi fees | 12% (pre-2026 Tax Code) | 16% (new Tax Code, base rate) | S13, S16 |
| Fee charged when | Order delivered (status "Выдан") | same | S01, S03 |

Known limitation: Kaspi also says the 2026 change unified the commission (previously different commissions during promotions, S17). 2025 promotional surcharges are not modelled.

## 4. Dataset strategy (hybrid)

- **Real, official inputs:** exact contractual delivery tariffs for both years, category commission rates, VAT rates, and the Bureau of National Statistics monthly *Retail prices for selected goods and services* (Feb–Jun 2025 and Feb–Jun 2026, 20 cities). These prices are official price references, not Kaspi transactions.
- **Modelled inputs (fixed random seed 42):** which product is ordered, quantity, seller price deviation from the official city average, delivery direction, procurement-cost ratio, packaging cost, order date within the month.
- **Calculated:** order value, chargeable weight, tariff, commission, VAT, contribution margin, loss flag.
- **Observation unit:** one modelled delivered Kaspi Marketplace order of one product line (one SKU × quantity) shipped by Kaspi Delivery.
- **Size:** 2,000 orders per period generated (4,000 rows) before cleaning.
- **Product scope:** only goods that appear in the stat.gov.kz basket in **both** years, after name harmonisation (household chemicals, personal care, medicines, building materials, groceries).

## 5. Contribution margin definition

For the base case (seller not registered for VAT, so VAT on Kaspi fees is a cost):

```
commission_kzt      = order_value × commission_rate_ex_vat × (1 + VAT)
delivery_charge_kzt = tariff_ex_vat(order_value, chargeable_weight, direction, rule_year) × (1 + VAT)
contribution_margin = order_value − procurement_cost − packaging_cost − commission_kzt − delivery_charge_kzt
contribution_margin_pct = contribution_margin / order_value × 100
loss_making_order   = contribution_margin < 0
```

Not included (not variable per order, or outside scope): rent, wages, advertising, returns, income or turnover tax, Kaspi subsidies or discounts granted individually (S03 clauses 5–6). The result is a **contribution margin**, not profit.

Band boundaries: lower bound inclusive (e.g. 5,000 KZT belongs to the 5,000–10,000 step; exactly 15,000 KZT belongs to the 2025 5,000–15,000 step). The alternative reading is tested in sensitivity.

## 6. Hypotheses (α = 0.05, two-sided)

**H1 pair: year comparison of margins in the 10,000–14,999 KZT band (Welch t-test)**
- Question: did comparable orders of 10,000–14,999 KZT keep the same average contribution margin (% of order value) in P2026 as in P2025?
- H0: mean contribution margin % of orders 10,000–14,999 KZT is the same in P2025 and P2026.
- H1: the means differ.
- Groups: independent modelled order samples of the two periods, each priced at its own period's official prices and charged under its own period's rules.
- Test: Welch's t-test; report n, mean, median, SD, difference, 95% CI, t, df, p, Cohen's d (Hedges' g). Mann–Whitney U as robustness check.

**H1-matched (counterfactual, requested by the student): same orders under both rule sets (paired t-test)**
- Take every P2026 order and recompute its margin under the 2025 rules (2025 tariffs, 12% VAT), keeping all other characteristics fixed.
- H0: the mean paired difference (2026 rules − 2025 rules) in contribution margin is zero.
- Test: paired t-test; Wilcoxon signed-rank as robustness because the differences are discrete and not normal. Because the difference is fully determined by the tariff formulas, **the size of the effect and the sensitivity analysis are more informative than the p-value**; this is stated wherever the result is reported.
- Decomposition per order: tariff effect = (T2026 − T2025) × (1 + VAT2025); VAT effect = (T2026 + commission excl. VAT) × (VAT2026 − VAT2025); combined effect = tariff + VAT effect. Reported in KZT and in percentage points of order value, overall and by order-value band, category and direction.

**H2 pair: loss-making orders around the 5,000 KZT threshold (chi-square)**
- Question: in P2026, is the share of loss-making orders different just above the 5,000 KZT threshold than just below it?
- Groups: P2026 orders of 4,000–4,999 KZT vs 5,000–5,999 KZT.
- H0: the share of loss-making orders is the same in both groups. H1: the shares differ.
- Test: Pearson chi-square test of independence on the 2×2 table (no continuity correction); Fisher's exact test if any expected count is below 5. Report table, expected counts, rates, percentage-point difference, χ², df, p, Cramér's V (φ), odds ratio.
- Comparability check (reported, not used to change the test): category mix, procurement-cost ratio, chargeable weight and direction in both groups. Robustness: the same test within city and within nationwide orders, and with ±500 KZT windows.

## 7. Dead-zone analysis (deterministic)

For each threshold (5,000 and 10,000 KZT in 2026; 5,000 and 15,000 KZT in 2025), find the lowest price above the threshold at which the seller's revenue after commission and delivery (both incl. VAT) recovers the level at a price 1 KZT below the threshold. Procurement and packaging costs of the same product do not change with the price, so they cancel out. The result depends on commission rate, VAT treatment, delivery direction and weight step; all four are shown.

## 8. Sensitivity scenarios (defined before results)

| Scenario | Change |
|---|---|
| Procurement ratio | −10 pp (optimistic) / base / +10 pp (conservative) |
| Packaging cost | ×0.5 / ×1 / ×2 |
| Category | each category separately |
| Direction mix | 100% city / base 60:40 / 100% nationwide |
| 2025 commission | alternative: 2025 commission = 12.5% incl. 12% VAT for general goods (scaled for other rates) — superseded by Amendment 1 (readings A, B, C) |
| Seller VAT status | VAT-registered seller (input VAT on fees recoverable; revenue and costs excl. VAT) |
| Boundary reading | upper bound inclusive |
| H2 window | ±500 KZT instead of ±1,000 KZT |

## 9. Integrity rules

- Seed 42 fixed; data are generated once; no re-generation to change results.
- Hypotheses, groups, windows and tests above are not changed after results are seen. Any extra analysis is labelled exploratory.
- Results are reported as "H0 rejected" or "H0 not rejected", never "proved".
- All findings are **conditional modelled estimates**: they describe orders built from official prices and verified rules plus stated assumptions. They are not measurements of real Kaspi sellers' profits.

---

## Amendment 1 — 12 December 2026 (post hoc; not part of the original pre-registered plan)

**Status.** This amendment was written **after** the version 1 results were known, in response to an independent audit. It is not presented as pre-registered. Version 1 results are preserved (`project2-kaspi-v1`, `outputs/v1_v2_comparison.csv`).

**Why.** The audit found that version 1 included products that cannot be sent with Kaspi Delivery. Kaspi's list of restricted categories (S20, dated July 2025) explicitly names cement and dry building mixes, which made up 401 of 4,000 version 1 orders and all 42 orders above 250 kg (40 cement, 2 dry-mix orders). Including them inflated the H1 gap and the matched loss. The audit also found an incorrect commission base for VAT-registered sellers, a dead-zone share computed with a fixed 1 kg weight, and an unverified equal category mix.

**What changes.**
1. *Population.* Only products that are clearly eligible for Kaspi Delivery and have the same definition in both years' official files (12 products; `documentation/product_eligibility.csv`) enter the main dataset. Restricted, flammable, aerosol and non-comparable products are excluded from both periods. Medicines and washing powder are used only in sensitivity runs. Every order must satisfy ≤ 250 kg and ≤ 5 L of liquid.
2. *Product mix.* Each eligible product is equally likely (illustrative, not estimated). Alternative mixes are sensitivity scenarios.
3. *Commission.* Main reading A: the published excl.-VAT rate plus VAT of the year. Readings B (12.5% incl. VAT charged in 2026) and C (2025 commission 12.5% incl. 12% VAT) are sensitivity scenarios. VAT-registered sellers pay commission on the full order value.
4. *Dead zones.* Intervals are reported as threshold … recovery price − 1. The order share uses each order's own chargeable weight. Pricing dead zone, reduction in net proceeds and negative contribution margin are reported separately.
5. *Supplementary analyses (labelled as such).* H1 standardised to the pooled category mix; H2 Cochran–Mantel–Haenszel test stratified by category × direction; composition tables for both tests.
6. *Sensitivity.* 13 assumption scenarios on the same orders and 11 re-simulated scenarios (product mixes, baskets, quantities, procurement dispersion).

**What does not change.** Hypotheses H1, H1-matched and H2, their groups, windows, tests, α = 0.05, the seed (42), the number of orders per period (2,000) and the tariff tables. The matched counterfactual is named the main method because it isolates the rule change; this was already stated in section 6 of the plan.

**Commitments.** The new results are reported whatever their direction or significance. No scenario, seed or mix was chosen to obtain smaller p-values or larger effects.

---

## Amendment 2 — 12 December 2026, version 2.1 (post hoc; not part of the original pre-registered plan)

**Status.** Written after the version 2 results were known, in response to a second independent audit. Version 2 results are preserved (`project2-kaspi-v2`, `outputs/v2_v21_comparison.csv`).

**Why.** Kaspi's current delivery lists, retrieved on 12 Dec 2026, show that two version 2 main-basket products cannot be sent with regular Kaspi Delivery as modelled: building paints are on the Express-only list (S25), and vegetable oils are allowed only in items of at most 0.5 L (S26), while the official price is for a 1 L bottle. This is an objective eligibility issue, not a choice made after looking at results.

**What changes.** Only the population: water-based paint and 1 L sunflower oil move from the main basket to sensitivity runs; the main basket has 10 products. A sensitivity scenario with the version 2 basket is added so the effect of this change is visible. The CMH continuity correction is capped at |ΣA − ΣE| and validated against statsmodels; the saved data extract is SHA-256-checked on every run. These do not change hypotheses or tests.

**Correction of a factual statement.** Section 3 of this plan says that no other 2025 version of the tariff appendix was found. Two versions of the 3 Feb 2025 appendix are published (S04a, 9 clauses with exact values; S04b, 6 clauses with rounded values). They have the same tariff steps; the model uses S04a. The original text above is left unchanged as a record.

**What does not change.** Hypotheses H1, H1-matched and H2, groups, windows, tests, α = 0.05, seed 42, 2,000 orders per period, tariff tables, commission readings and all other assumptions.

**Commitments.** Results are reported whatever their direction or significance. The seed, the model and the scenarios were not changed to obtain different p-values or effects.
