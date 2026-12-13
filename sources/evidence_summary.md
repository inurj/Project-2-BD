# Evidence summary

All sources were retrieved on 2026-12-12. Full details (URL, publisher, dates, values, limitations, verification status) are in `source_registry.csv`.

## 1. What changed in the rules (strong evidence, primary documents)

| Fact | 2025 (from 3 Feb 2025) | 2026 (from 1 Jan 2026) | Sources |
|---|---|---|---|
| Delivery fee, order < 5,000 KZT | free for the seller | 49.14 / 149.14 / 199.14 KZT (< 1,000 / 1,000–3,000 / 3,000–5,000) | S04a, S03 |
| Delivery fee, 5,000–10,000 KZT | 699.11 city / 799.11 nationwide | 699.14 city / 799.14 nationwide | S04a, S03 |
| Delivery fee, 10,000–15,000 KZT, ≤5 kg | 699.11 / 799.11 (flat up to 15,000) | 1,099.14 / 1,299.14 (weight-based from 10,000) | S04a, S03 |
| Heavy parcels (e.g. >100 kg, ≥10,000 KZT) | 3,999.11 / 6,499.11 (>50 kg) | 6,449.14 / 11,999.14 | S04a, S03 |
| VAT added to Kaspi fees | 12% | 16% | S13, S16 |
| Commission excl. VAT | not published as a table; Kaspi says the excl.-VAT rate did not change | 10.9% most goods; 6.4% groceries and medicines; 13.5% accessories | S05, S06, S17 |
| Billing weight rule | calculated weight from intake weighing, or average weight by product type (clauses 7–9 of the 9-clause version S04a; absent from the 6-clause version S04b) | same rule (clauses 7–9) | S04a, S04b, S03 |

**Two published versions of the 3 Feb 2025 appendix (corrected in version 2.1).** Both carry the title of Table 1 "from 3 February 2025": **S04a** (9 clauses; exact values ending in .11; clauses 7–9 on calculated billing weight, waybill and disputes; server date 15 Dec 2025) and **S04b** (6 clauses; the same steps with rounded values such as 699 and 799; no calculated-weight clauses; PDF dated 13 Jan 2025, server date 30 Sep 2025). Version 2 said that the calculated-weight rule first appeared in 2026. This statement was not supported, so it has been removed. It is not stated which version applied in Feb–Jun 2025. The fee difference between them is at most 0.11 KZT excl. VAT per order. The model uses S04a.

Kaspi gives these reasons for the change: logistics infrastructure costs, a higher tax burden, rent and fuel (S02). Kaspi says it still subsidises delivery (about 85 bn KZT in 2025 and 100 bn KZT planned for 2026; S02, S10, S11).

## 2. Why this matters to sellers (moderate evidence)

- Kaspi's own FY2025 report says that net income growth was held back by "delivery costs for small ticket but frequently purchased items" and that higher delivery fees "should contribute positively to net income growth in 2026" (S09).
- In Q3 2026, Kaspi's e-commerce 3P take rate rose by 210 bps to 16.3%, "supported by growth in advertising and delivery revenues" (S19).
- These are **platform** figures. A higher platform take rate does not establish how much any individual seller pays or whether sellers incur losses.

## 3. Independent evidence on seller costs (weak to moderate)

- Finance.kz (S18, independent media analysis, 20 Oct 2026) gives a worked example for an 8,000 KZT item: purchase cost 3,000, commission 12.5% (1,000), delivery 927 incl. VAT, packaging 150, 4% tax (320), leaving 2,603 KZT (32.5%). It says that packaging and logistics can make up a significant part of the price of a 2,000 KZT item. This illustrates the cost structure; the example uses 150 KZT for packaging, not the assumed 120 KZT. It is not measured seller data.

## 4. Delivery eligibility and commission (added in version 2)

- **Eligibility (strong, primary):** Kaspi's list of categories that cannot be sent with Kaspi Delivery (S20, PDF dated 9 Jul 2025, server date 30 Sep 2025) names cement, plasters, dry mixes, tile adhesives, masonry mixes, screeds and sand. Its addendum says that other goods may be restricted above 250 kg, above 5 L of liquid or above 3 m, or if they are flammable or explosive (certain aerosols, flammable liquids) or fragile. Goods not on the list may be sent (S21). The list in force in Feb–Jun 2025 is not public.
- **Medicines (weak):** a media report (S22, 25 Jul 2025) describes Kaspi's medicine delivery as express delivery from the nearest pharmacy in six cities. It does not say how medicines were delivered before, so they are kept out of the main basket.
- **Commission (strong, but internally inconsistent):** the 2026 commission table (S05) shows "without VAT | with VAT" pairs 10.9% | 12.5%, 6.4% | 7.3%, 13.5% | 15.5%. With 16% VAT, 10.9% would be 12.64%, not 12.5%. Kaspi says that VAT is charged separately at the current rate and that commissions are the same for all partners (S06, S23). Independent examples (S12, S18) use 12.5%. The gap is unexplained, and three readings are tested.

## 4a. Current delivery lists (added in version 2.1)

- **Express-only list (S25, server date 8 Dec 2026):** building paints, decorative paints and paint-and-varnish materials can be sent only with Express delivery. Under current rules, water-based paint is therefore not eligible for regular Kaspi Delivery and was moved to a sensitivity run.
- **List of categories with restrictions (S26, 8 Dec 2026):** vegetable oils may be sent only in items of at most 0.5 L. The official price is for a 1 L bottle, so sunflower oil was moved to a sensitivity run.
- **Cannot-be-sent list, newer version (S27, 8 Dec 2026):** it names the same building materials as S20, and none of the 10 main-basket products is listed.
- **Commission categories (S05):** the row of each product was located in the 2026 commission table (`documentation/commission_verification.csv`), and all rates match the model (6.4% for groceries; 10.9% for personal care, household chemicals and wallpaper).
- These lists were retrieved in December 2026, but the lists in force in Feb–Jun 2025 and Feb–Jun 2026 are not public. Products that fail a current list are removed from both periods.

## 5. Gaps (stated honestly)

- **No source measures actual seller margins or losses** before and after the change. Kaspi does not publish seller-level data, and we did not access any private merchant account. For this reason the project uses a hybrid, modelled dataset.
- No 2025 commission table and no 2025 or early-2026 version of the delivery lists were found. Both gaps are handled conservatively and tested in the sensitivity analysis.
- stat.gov.kz prices (S14) are official average shelf prices in 20 cities, not Kaspi marketplace prices.
- Order volumes by category, delivery direction and weight on Kaspi are not public.
