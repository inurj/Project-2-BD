"""Regenerate memo.pdf and data_note.pdf from outputs/ and charts/ produced by analysis.ipynb (approved wording of 13 Dec 2026; results unchanged).
Usage (from the project folder): python tools/make_pdfs.py      Requires: reportlab, matplotlib, pandas.
The PDFs are static documents: their wording is written here; their numbers are read from outputs/results_summary.json."""
import json, glob, sys, os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepInFrame)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

B = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
S = json.load(open(B / "outputs/results_summary.json"))
AUTHOR = "Ainur Jandauova"   # author name only; the course group goes in the submission email
REPO = os.environ.get("KASPI_REPO_URL", "").strip()
REPO_NOTE = f"Repository: {REPO}." if REPO else "Sources and code are in the accompanying project repository."

def font(names):
    for n in names:
        for p in glob.glob(f"/usr/share/fonts/**/{n}", recursive=True) + glob.glob(f"/usr/local/share/fonts/**/{n}", recursive=True):
            return p
    raise FileNotFoundError(names)
pdfmetrics.registerFont(TTFont("F", font(["Carlito-Regular.ttf", "DejaVuSans.ttf"])))
pdfmetrics.registerFont(TTFont("FB", font(["Carlito-Bold.ttf", "DejaVuSans-Bold.ttf"])))
pdfmetrics.registerFont(TTFont("FI", font(["Carlito-Italic.ttf", "DejaVuSans.ttf"])))
from reportlab.lib.fonts import addMapping
addMapping("F", 0, 0, "F"); addMapping("F", 1, 0, "FB"); addMapping("F", 0, 1, "FI"); addMapping("F", 1, 1, "FB")

NAVY = colors.HexColor("#1F2A44"); RED = colors.HexColor("#B5333B"); BLUE = colors.HexColor("#0077A8")
MUTED = colors.HexColor("#6B7280"); GRID = colors.HexColor("#E5E7EB"); TINT = colors.HexColor("#F3F5F9"); RTINT = colors.HexColor("#FBEFF0")
def st(**k):
    return ParagraphStyle("x", fontName=k.pop("fn", "F"), textColor=k.pop("c", NAVY), **k)
KICK = st(fn="FB", fontSize=7.5, leading=9, c=RED)
H = st(fn="FB", fontSize=18, leading=21)
SUB = st(fontSize=7.8, leading=10, c=MUTED)
EXEC = st(fontSize=10, leading=13.6)
LBL = st(fn="FB", fontSize=9, leading=11.6, c=RED)
TX = st(fontSize=8.9, leading=11.8)
SM = st(fontSize=7.4, leading=9.2, c=MUTED)
BIG = st(fn="FB", fontSize=22, leading=24, c=RED)
BIGL = st(fontSize=8, leading=9.8, c=NAVY)
BOXH = st(fn="FB", fontSize=7.8, leading=9.6, c=NAVY)
pr = lambda p: "p < 0.001" if p < 0.001 else f"p = {p:.3f}"
M = lambda x, d=1: f"{x:.{d}f}".replace("-", "\u2212")
h1, m, h2 = S["h1"], S["matched"], S["h2"]
c, n = S["dead_zones_2026_city"], S["dead_zones_2026_nationwide"]
W = 17.8 * cm

def rows_table(rows, w1=2.2 * cm):
    t = Table([[Paragraph(a, LBL), Paragraph(b, TX)] for a, b in rows], colWidths=[w1, W - w1])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, GRID),
                           ("TOPPADDING", (0, 0), (-1, -1), 3.0), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    return t

# ---------- compact memo chart: matched margin change by order-value band ----------
if not (B / "charts/memo_band_effect.png").exists():
    band = pd.read_csv(B / "outputs/counterfactual_by_value_band.csv")
    fig, ax = plt.subplots(figsize=(4.3, 2.6), dpi=220)
    cols = ["#B5333B" if v <= -5 else "#C9CDD6" for v in band.cm_change_pp]
    ax.bar(range(len(band)), band.cm_change_pp, color=cols, width=0.7)
    for i, (v, k) in enumerate(zip(band.cm_change_pp, band.orders)):
        ax.text(i, v - 0.4, f"{v:.1f}".replace("-", "\u2212"), ha="center", va="top", fontsize=6, color="#1F2A44")
    ax.set_xticks(range(len(band)), band.order_value_band, fontsize=6, rotation=0)
    ax.tick_params(axis="y", labelsize=6); ax.set_ylim(min(band.cm_change_pp) * 1.3, 0.5)
    ax.axhline(0, color="#6B7280", lw=0.6)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#E5E7EB", lw=0.5); ax.set_axisbelow(True)
    ax.set_ylabel("pp of order value", fontsize=6.5, color="#1F2A44")
    ax.set_title("Margin change, same orders: 2026 vs 2025 rules, by order value (KZT)", fontsize=6.8, color="#1F2A44", loc="left", weight="bold")
    fig.tight_layout(pad=0.3); fig.savefig(B / "charts/memo_band_effect.png"); plt.close(fig)

# ---------------- MEMO ----------------
doc = SimpleDocTemplate(str(B / "memo.pdf"), pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.0 * cm, bottomMargin=0.8 * cm,
                        title="Kaspi.kz: How the 2026 Delivery Tariffs Affect Modelled Seller Contribution Margins", author=AUTHOR)
el = [Paragraph("DECISION MEMO · SDU DATA ANALYTICS · PROJECT 2, TASK 2 · DECEMBER 2026", KICK), Spacer(1, 2),
      Paragraph("Kaspi.kz: How the 2026 Delivery Tariffs Affect Modelled Seller Contribution Margins", H), Spacer(1, 1),
      Paragraph(f"{AUTHOR} · Margins are modelled estimates for simulated orders of Kaspi-Delivery-eligible everyday goods, not measured seller profits.", SUB),
      Spacer(1, 5)]
el.append(Paragraph(
    f"<b>Executive summary.</b> Under the 2026 rules, the same simulated orders keep <b>{abs(m['mean_change_kzt']):.2f} KZT less per order</b> "
    f"({abs(m['mean_change_pp']):.1f} percentage points of order value) than under the 2025 rules: {m['tariff_effect_kzt']:.2f} KZT from the new delivery fees and {m['vat_effect_kzt']:.2f} KZT from the VAT-rate increase (12% to 16%). "
    f"Relative losses are largest for the cheapest orders; the new weight-based fee also raises losses in the 10,000–15,000 KZT band. "
    f"Because of the fee step, an in-city seller who prices an order at or above 5,000 KZT keeps less money than at 4,999 KZT until the price reaches {c['5000'][2]:,} KZT (10.9% commission excl. VAT, parcel ≤ 5 kg, no VAT recovery). "
    f"The tariff effect is deterministic under the stated conditions. Whether an order is loss-making depends on costs we had to assume.", EXEC))
el.append(Spacer(1, 4))
tiles = [(f"−{abs(m['mean_change_kzt']):.0f} KZT", "margin change per order, same orders under 2026 vs 2025 rules (−%.1f pp)" % abs(m['mean_change_pp'])),
         (f"{100*m['loss_share_2025_rules']:.0f}% → {100*m['loss_share_2026_rules']:.0f}%", "loss-making share of the same orders, 2025 vs 2026 rules (depends on assumed costs: %.0f–%.0f%% in 2026 across scenarios)" % (100*S['sensitivity_loss_share_2026_range'][0], 100*S['sensitivity_loss_share_2026_range'][1])),
         (f"{c['5000'][0]:,}–{c['5000'][1]:,}", "KZT: in-city price range starting at 5,000 in which a higher price nets less than 4,999 (nationwide up to %s); deterministic, for 10.9%% commission excl. VAT, parcel ≤ 5 kg" % f"{n['5000'][1]:,}")]
tt = Table([[[Paragraph(a, BIG), Spacer(1, 2), Paragraph(b, BIGL)] for a, b in tiles]], colWidths=[W / 3] * 3)
tt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TINT), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LINEBEFORE", (1, 0), (-1, -1), 2, colors.white), ("TOPPADDING", (0, 0), (-1, -1), 6),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
el += [tt, Spacer(1, 4)]
rows = [
 ("Problem", "From 1 Jan 2026 Kaspi charges sellers 49–199 KZT to deliver orders under 5,000 KZT (free in 2025) and applies weight-based fees from 10,000 KZT instead of above 15,000 KZT "
  "(1,099 KZT in-city for ≤ 5 kg). The VAT rate applied to its fees also rose from 12% to 16%. Kaspi links the change to the cost of delivering small, frequent orders. Its 3P take rate rose to 16.3% in Q3 2026. "
  "Sellers without VAT recovery bear the gross fee increase."),
 ("Bottleneck", "A <b>financial constraint at the tariff classification step</b>: each order gets a fee step by value, weight and direction. "
  "The fee steps up at 5,000 and 10,000 KZT, and at these thresholds the extra fee exceeds the extra revenue."),
 ("H1", "<b>Test 1:</b> mean margin (% of value) differs between Feb–Jun 2025 and 2026 for 10,000–14,999 KZT orders (Welch). <b>Matched:</b> mean change for the same 2026 orders under the two rules is non-zero (paired t-test). <b>Test 2:</b> loss-making shares differ between 4,000–4,999 and 5,000–5,999 KZT orders in 2026 (chi-square)."),
 ("H0", "<b>Test 1:</b> the two means are equal. <b>Matched:</b> mean paired change is zero. <b>Test 2:</b> the two loss-making shares are equal. All tests are two-sided, α = 0.05."),
 ("Result", f"<b>All three H0 were rejected (simulated data).</b> Test 1: {h1['mean_2025']:.1f}% → {h1['mean_2026']:.1f}% ({M(h1['diff_pp'])} pp, 95% CI {M(h1['ci'][0])} to {M(h1['ci'][1])}, {pr(h1['p'])}), "
  f"but part of this gap reflects price and mix differences between the years. Matched: {M(m['mean_change_kzt'], 0)} KZT per order (95% CI {M(m['ci'][0], 0)} to {M(m['ci'][1], 0)}, p < 0.001). "
  f"Test 2: {100*h2['rate_low']:.0f}% vs {100*h2['rate_high']:.0f}% loss-making ({pr(h2['p'])}; stratified by category and direction, p = {h2['cmh_stratified_p']:.3f}). "
  f"The matched effect was negative in all {S['sensitivity_h1_rejected'].split(' of ')[1]} sensitivity scenarios ({M(S['sensitivity_matched_pp_range'][0])} to {M(S['sensitivity_matched_pp_range'][1])} pp). "
  f"Because the tests partly reflect the formula, effect sizes matter more than p-values. Test 2 H0 was rejected in 24/25 scenarios. The 5,000 KZT cliff existed in 2025 too."),
 ("Advice", "<b>Sellers</b> should review listings priced at 5,000–%s and 10,000–%s KZT, compare the margin at the current price with the margin at 4,999 / 9,999 KZT and at the recovery price, "
  "and change the price only where demand allows. For very cheap items, they should offer multi-packs. <b>Kaspi</b> should show the fee step and the recovery price when sellers set a price, and test this in an "
  "8-week seller-randomised pilot (primary metric: revenue after Kaspi fees per seller; guardrails: conversion, order volume, cancellations, seller retention). "
  "Kaspi should also assess smaller intermediate fee steps, which would narrow the dead zones but not necessarily remove them." % (f"{n['5000'][1]:,}", f"{n['10000'][1]:,}")),
]
el += [rows_table(rows), Spacer(1, 3)]
img = Image(str(B / "charts/memo_band_effect.png")); r = img.imageHeight / img.imageWidth
img.drawWidth = 9.0 * cm; img.drawHeight = 9.0 * cm * r
facts = [Paragraph("REAL EVIDENCE (OFFICIAL SOURCES)", BOXH), Spacer(1, 2), Paragraph(
    "Kaspi contract tariffs (2025 from 3 Feb 2025; 2026 from 1 Jan 2026) · commission 10.9% / 6.4% excl. VAT · VAT 12% → 16% · "
    "Kaspi delivery lists (restricted, Express-only, volume limits) · stat.gov.kz retail prices, 10 files, 20 cities (SHA-256 recorded).", TX)]
det = [Paragraph("DETERMINISTIC TARIFF EFFECTS", BOXH), Spacer(1, 2), Paragraph(
    "Fee steps and dead zones follow from the tariffs and stated commission/VAT assumptions, so there is no simulation and no sampling error. They hold only for the stated commission, weight, direction and VAT status.", TX)]
model = [Paragraph("SIMULATED ESTIMATES", BOXH), Spacer(1, 2), Paragraph(
    f"Margin changes, tests and loss shares come from 4,000 simulated orders (seed 42) of {S['items_main_basket']} eligible goods, with assumed mix, quantities, direction and costs. "
    "CIs and p-values are conditional on these assumptions.", TX)]
box = Table([[facts], [det], [model]], colWidths=[W - 9.3 * cm])
box.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, 1), TINT), ("BACKGROUND", (0, 2), (0, 2), RTINT), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                         ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                         ("LINEBELOW", (0, 0), (0, 1), 2, colors.white)]))
bottom = Table([[img, box]], colWidths=[9.3 * cm, W - 9.3 * cm])
bottom.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
el += [bottom, Spacer(1, 3),
       Paragraph(f"Not included: returns, promotions, advertising, Kaspi subsidies and turnover tax. Commission: the published rate including VAT (12.5%) is not 1.16 × 10.9%; alternatives were tested. "
                 f"{REPO_NOTE}", SM)]
doc.build(el)

# ---------------- DATA NOTE ----------------
n_sources = len(pd.read_csv(B / "sources/source_registry.csv"))
_cl = pd.read_csv(B / "documentation/cleaning_log.csv")
outl = {r.affected_column: int(r.rows_affected) for r in _cl[_cl.issue_type.str.startswith("statistical outlier")].itertuples()}
doc = SimpleDocTemplate(str(B / "data_note.pdf"), pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.0 * cm, bottomMargin=0.8 * cm,
                        title="Data note: Kaspi delivery tariffs and modelled seller margins", author=AUTHOR)
el = [Paragraph("DATA NOTE · SDU DATA ANALYTICS · PROJECT 2, TASK 2 · DECEMBER 2026", KICK), Spacer(1, 2),
      Paragraph("Kaspi delivery tariffs and modelled seller margins: the data and how to use them", st(fn="FB", fontSize=13.5, leading=16.5)), Spacer(1, 1),
      Paragraph(f"{AUTHOR} · All sources retrieved 12 Dec 2026 · Files: data_raw.csv, data_clean.csv, data_dictionary.csv, sources/, documentation/", SUB), Spacer(1, 5)]
rows = [
 ("Sources", "<b>Official:</b> Kaspi contract tariff appendices (from 1 Jan 2026; from 3 Feb 2025 in two published versions: 9 clauses with exact values such as 699.11, and 6 clauses with rounded values; "
  "the model uses the exact values, difference ≤ 0.11 KZT); Kaspi commission table (5 Jan 2026); Kaspi delivery lists: goods that cannot be sent (Jul 2025 and Dec 2026), Express-only goods and "
  "goods with restrictions (Dec 2026); VAT 12% / 16%. Bureau of National Statistics, <i>Retail prices for selected goods and services</i>, monthly XLSX, Feb–Jun 2025 and 2026. "
  f"The {n_sources} sources are listed with dates and limitations in sources/source_registry.csv. Key links: <link href=\"https://guide.kaspi.kz/partner/ru/shop/delivery/shipping/q2288\" color=\"#0077A8\">Kaspi tariffs</link>; <link href=\"https://stat.gov.kz/en/industries/economy/prices/spreadsheets/\" color=\"#0077A8\">BNS price files</link>."),
 ("Original files", "All 10 stat.gov.kz files were retrieved (HTTP 200). sources/statgov_source_files.csv gives for each: URL (stat.gov.kz/api/iblock/element/{id}/file/en/), publication date, "
  "server date, size, SHA-256, sheets, header row and unit text; sources/statgov_row_references.csv lists the 329 rows used, with sheet and cell range. The text extract matches the originals (row-level check). "
  "On every run, the notebook checks the SHA-256 of the saved extract and prints a warning on any mismatch. The XLSX files are not redistributed (no reuse licence was found)."),
 ("Unit of observation", "One <b>simulated</b> delivered order of one product line (SKU × quantity) by a seller in one of 20 cities. 2,000 orders per period: P2025 = 3 Feb–30 Jun 2025, P2026 = 3 Feb–30 Jun 2026. "
  "There are 35 columns: numeric (value, weight, costs, fees, margin), categorical (city, product, category, direction), date, and targets (margin %, loss flag). The orders are not real Kaspi transactions."),
 ("Eligibility", f"The data include only goods that can be sent with regular Kaspi Delivery under the current lists and have the same definition in both years: {S['items_main_basket']} products (vermicelli, noodles, rice, buckwheat, black tea, "
  "shampoo, toothpaste, baby soap, household soap, wallpaper). Excluded: cement and dry mixes (cannot be sent), ethyl alcohol, spray, Flemoxin. Used for sensitivity analysis only: paint (Express-only), "
  "sunflower oil 1 L (vegetable oils ≤ 0.5 L), medicines, washing powder. Every order ≤ 250 kg and ≤ 5 L (documentation/product_eligibility.csv)."),
 ("Simulation assumptions", "Seed 42, set once. Product: each eligible product is equally likely (illustrative). Price: official city price × lognormal(0, 0.10). Quantity: geometric, capped. "
  "Direction 60% in-city. Procurement cost: Beta, mean 60–75% of value. Packaging 120 / 350 / 700 KZT by weight. Weight: unit weight × quantity + 0.1 kg. "
  "Fees follow the exact tariffs. Commission is excl. VAT plus the VAT of the year (main reading), and the seller has no VAT recovery."),
 ("Raw to clean", f"Official prices: thousands separators stored as text (1,786 values) were converted, and 180 renamed or misspelt rows were harmonised. There are 6,570 clean observations of 33 items, of which "
  f"<b>{S['official_price_observations_main_basket']:,} belong to the {S['items_main_basket']} main-basket products</b> ({S['official_price_observations_main_basket_by_year']['2025']:,} in 2025, {S['official_price_observations_main_basket_by_year']['2026']:,} in 2026); the rest are flagged. "
  "Orders: duplicate, date-window, range, eligibility, financial-identity and tariff checks found 0 violations; dates and categories were typed, and bands were added. Every step: documentation/cleaning_log.csv."),
 ("Missing values, outliers", "The 10 official prices marked '...' (no observation) are excluded, not imputed. The order data have no missing values. Outliers by 1.5 × IQR are flagged and kept "
  f"({outl['order_value_kzt']} by value, {outl['chargeable_weight_kg']} by weight, {outl['contribution_margin_pct']} by margin): large orders are valid."),
 ("Bias and limitations", "Prices are store prices, not Kaspi listing prices, and only everyday goods are covered (no electronics or clothing). The assumed mix may overrepresent cheap orders and exaggerate the average percentage loss; higher assumed costs raise the loss share. The early-2025 restricted list and 2025 commission "
  "table are not public. Delivery lists for Feb–Jun 2025 and 2026 are not public either, so the current lists were used. The published commission including VAT (12.5%) is inconsistent with 10.9% × 1.16. Returns, promotions, advertising, subsidies and turnover tax are excluded."),
 ("Appropriate uses", "Showing what the verified 2025 and 2026 rules imply for orders of given value, weight and direction; locating fee thresholds and dead zones; and teaching hypothesis testing on transparent data."),
 ("Inappropriate uses", "Estimating real Kaspi sellers' profits or losses, Kaspi revenue, or market-level effects; treating p-values as evidence about real sellers; applying results to excluded "
  "categories (building materials, medicines, electronics) or to Express delivery."),
]
el += [rows_table(rows, w1=2.9 * cm), Spacer(1, 5),
       Paragraph(f"To reproduce, open analysis.ipynb in Google Colab and run all; the tested versions are listed in requirements.txt. This note and the memo are static files generated by tools/make_pdfs.py from the notebook outputs. {REPO_NOTE}", SM)]
doc.build(el)
print("memo.pdf and data_note.pdf written to", B)
