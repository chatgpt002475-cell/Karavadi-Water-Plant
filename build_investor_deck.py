import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

base_dir = r"c:\Users\naidu\Downloads\Karavadi Water Plant"
chart_dir = os.path.join(base_dir, "office_powerpoint_decks", "charts")
out_pptx = os.path.join(base_dir, "office_powerpoint_decks", "Karavadi_Pure_Waters_Investor_Partner_Pitch_Deck.pptx")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Color Palette
NAVY = RGBColor(0x0F, 0x29, 0x42)
DARK_BLUE = RGBColor(0x16, 0x3A, 0x5F)
TEAL = RGBColor(0x0D, 0x94, 0x88)
LIGHT_TEAL = RGBColor(0xE6, 0xF7, 0xF5)
AMBER = RGBColor(0xD9, 0x77, 0x06)
LIGHT_AMBER = RGBColor(0xFE, 0xF3, 0xC7)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF_WHITE = RGBColor(0xF8, 0xFA, 0xFC)
SLATE = RGBColor(0x47, 0x55, 0x69)
DARK_TEXT = RGBColor(0x1E, 0x29, 0x3B)
BORDER_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
GREEN = RGBColor(0x15, 0x80, 0x3D)

def set_bg(slide, color=OFF_WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, title, subtitle, page_num):
    # Top navy bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Teal accent line under header
    acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.05), Inches(13.333), Inches(0.06))
    acc.fill.solid()
    acc.fill.fore_color.rgb = TEAL
    acc.line.fill.background()

    # Title
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.12), Inches(10.8), Inches(0.52))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Subtitle
    tb2 = slide.shapes.add_textbox(Inches(0.55), Inches(0.62), Inches(11.0), Inches(0.35))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = subtitle
    p2.font.name = "Calibri"
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(9.0), Inches(0.28))
    p_ft = ft.text_frame.paragraphs[0]
    p_ft.text = "KARAVADI PURE WATERS PVT. LTD.  |  Confidential Investor & Co-Partner Discussion Deck  |  Prakasam Dist., AP"
    p_ft.font.name = "Calibri"
    p_ft.font.size = Pt(9.5)
    p_ft.font.color.rgb = SLATE

    pg = slide.shapes.add_textbox(Inches(11.8), Inches(7.12), Inches(1.0), Inches(0.28))
    p_pg = pg.text_frame.paragraphs[0]
    p_pg.alignment = PP_ALIGN.RIGHT
    p_pg.text = f"Slide {page_num} / 16"
    p_pg.font.name = "Calibri"
    p_pg.font.size = Pt(9.5)
    p_pg.font.bold = True
    p_pg.font.color.rgb = NAVY

def add_card(slide, left, top, width, height, title_text, body_lines, fill_color=WHITE, border_color=BORDER_GRAY, title_color=NAVY, accent_top=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1.0)

    if accent_top:
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.08))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent_top
        strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.15), Inches(width - 0.36), Inches(height - 0.25))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Calibri"
    p.font.size = Pt(14.5)
    p.font.bold = True
    p.font.color.rgb = title_color
    p.space_after = Pt(6)

    for line in body_lines:
        pl = tf.add_paragraph()
        pl.text = line
        pl.font.name = "Calibri"
        pl.font.size = Pt(11.5)
        pl.font.color.rgb = DARK_TEXT
        pl.space_after = Pt(4)

def add_kpi_box(slide, left, top, width, height, big_num, label, sublabel, accent=TEAL):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.05
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = BORDER_GRAY
    box.line.width = Pt(1)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.10), Inches(height))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.12), Inches(width - 0.32), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = big_num
    p1.font.name = "Calibri"
    p1.font.size = Pt(24)
    p1.font.bold = True
    p1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = "Calibri"
    p2.font.size = Pt(12)
    p2.font.bold = True
    p2.font.color.rgb = NAVY

    p3 = tf.add_paragraph()
    p3.text = sublabel
    p3.font.name = "Calibri"
    p3.font.size = Pt(10)
    p3.font.color.rgb = SLATE

def style_table(table, col_widths, header_bg=NAVY):
    for i, w in enumerate(col_widths):
        table.columns[i].width = Inches(w)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            p = cell.text_frame.paragraphs[0]
            p.font.name = "Calibri"
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = header_bg
                p.font.size = Pt(11)
                p.font.bold = True
                p.font.color.rgb = WHITE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else RGBColor(0xF1, 0xF5, 0xF9)
                p.font.size = Pt(10.5)
                p.font.color.rgb = DARK_TEXT

# ==============================================================================
# SLIDE 1: COVER SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1, NAVY)

# Side decorative stripe
stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
stripe.fill.solid()
stripe.fill.fore_color.rgb = TEAL
stripe.line.fill.background()

# Top badge
badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(0.85), Inches(5.3), Inches(0.45))
badge.adjustments[0] = 0.5
badge.fill.solid()
badge.fill.fore_color.rgb = DARK_BLUE
badge.line.color.rgb = TEAL
p_b = badge.text_frame.paragraphs[0]
p_b.alignment = PP_ALIGN.CENTER
p_b.text = "INVESTOR & CO-PARTNER JOINT VENTURE PRESENTATION"
p_b.font.name = "Calibri"
p_b.font.size = Pt(11.5)
p_b.font.bold = True
p_b.font.color.rgb = RGBColor(0x5E, 0xEA, 0xD4)

# Main Title
tb = s1.shapes.add_textbox(Inches(0.9), Inches(1.55), Inches(11.5), Inches(1.8))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "KARAVADI PURE WATERS PVT. LTD."
p.font.name = "Calibri"
p.font.size = Pt(42)
p.font.bold = True
p.font.color.rgb = WHITE

p2 = tf.add_paragraph()
p2.text = "2,000 LPH BIS-Certified Packaged Drinking Water & 20L Can Plant"
p2.font.name = "Calibri"
p2.font.size = Pt(22)
p2.font.color.rgb = RGBColor(0x99, 0xF6, 0xE4)
p2.space_before = Pt(8)

p3 = tf.add_paragraph()
p3.text = "Location: Karavadi Village (Gundlakamma River Belt), Ongole Mandal, Prakasam District, AP"
p3.font.name = "Calibri"
p3.font.size = Pt(14)
p3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
p3.space_before = Pt(12)

# 4 Cover KPI Pills
cover_kpis = [
    ("₹50.00 Lakhs", "Total Turnkey Project", "All-inclusive setup + WC"),
    ("₹1.99 Crores", "Year 3 Revenue Target", "At 87% shift utilization"),
    ("₹76.51 Lakhs", "3-Year Cumul. EBITDA", "Asset-backed cash generation"),
    ("₹15L – ₹50L", "Flexible Partner Entry", "All-Equity or Bank+PMEGP"),
]
for idx, (val, lbl, sub) in enumerate(cover_kpis):
    left = 0.9 + idx * 2.95
    card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(4.45), Inches(2.75), Inches(1.55))
    card.adjustments[0] = 0.06
    card.fill.solid()
    card.fill.fore_color.rgb = DARK_BLUE
    card.line.color.rgb = TEAL
    card.line.width = Pt(1.2)
    t = card.text_frame
    t.word_wrap = True
    pa = t.paragraphs[0]
    pa.text = val
    pa.font.name = "Calibri"
    pa.font.size = Pt(24)
    pa.font.bold = True
    pa.font.color.rgb = RGBColor(0xFB, 0xBF, 0x24)
    pb = t.add_paragraph()
    pb.text = lbl
    pb.font.name = "Calibri"
    pb.font.size = Pt(12.5)
    pb.font.bold = True
    pb.font.color.rgb = WHITE
    pc = t.add_paragraph()
    pc.text = sub
    pc.font.name = "Calibri"
    pc.font.size = Pt(10.5)
    pc.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

ft1 = s1.shapes.add_textbox(Inches(0.9), Inches(6.55), Inches(11.5), Inches(0.5))
p_ft1 = ft1.text_frame.paragraphs[0]
p_ft1.text = "BIS IS 14543:2016 Compliant  |  FSSAI Licensed  |  Hydrogeology Tested (11,800 LPH)  |  540+ Verified Prakasam B2B Prospects Ready"
p_ft1.font.name = "Calibri"
p_ft1.font.size = Pt(12)
p_ft1.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

# ==============================================================================
# SLIDE 2: EXECUTIVE SUMMARY & WHY WE ARE INVITING PARTNERS
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
set_bg(s2)
add_header(s2, "Executive Summary: Why Partner With Us Now",
           "Turning a De-Risked, Fully Engineered Water Plant Blueprint into Immediate Cash Flow", 2)

add_kpi_box(s2, 0.55, 1.35, 2.9, 1.3, "₹50.00 L", "Turnkey Capital Need", "Can split 2–4 partners or Bank+PMEGP", NAVY)
add_kpi_box(s2, 3.65, 1.35, 2.9, 1.3, "721 Cans/Day", "Monthly Break-Even", "Achieved at just 45% utilization", TEAL)
add_kpi_box(s2, 6.75, 1.35, 2.9, 1.3, "54.5% Margin", "20L Can Gross Margin", "₹10 delivered cost vs ₹22 B2B price", GREEN)
add_kpi_box(s2, 9.85, 1.35, 2.9, 1.3, "~28 Months", "Full Capital Payback", "From Day 1 incl. 6-mo build phase", AMBER)

add_card(s2, 0.55, 2.9, 5.9, 3.95,
         "Why This Project Is Ready to Execute (Zero Guesswork)",
         [
             "• Ground & Water Verified: 20 regional hydrogeological reports benchmarked; Karavadi site delivers 11,800 LPH (Bore 1) & 12,400 LPH (Bore 2) at 1,120–1,180 ppm TDS.",
             "• 100% Technical Blueprint Ready: 107 separate engineering, CAD, RO machinery, BIS regulatory, lab QC SOP, and route sales documents already built.",
             "• Pre-Mapped Customer Database: 540 verified Prakasam district prospects across 18 mandals (1,200+ restaurants, 150+ mandapams, 500+ caterers).",
             "• Recession-Proof Essential Commodity: Packaged water demand in coastal AP grows 14–18% YoY with zero inventory spoilage risk."
         ], accent_top=NAVY)

add_card(s2, 6.75, 2.9, 6.0, 3.95,
         "Why We Are Seeking Co-Investors / Working Partners",
         [
             "• Why Delay Happened: Rather than under-capitalizing with an uncertified local plant, we refused to cut corners on BIS IS 14543 compliance.",
             "• Capital Sharing Reduces Individual Risk: Splitting ₹50L across 2–4 partners—or leveraging ₹27.5L bank loan + PMEGP subsidy—keeps partner outlay to ₹10L–₹25L.",
             "• What Partners Bring & Receive: Capital share + optional commercial oversight in exchange for transparent 30%–70% equity OR priority monthly payout.",
             "• Hard Asset Backing: 100% of investment builds tangible machinery, SS304 tanks, cleanroom shed, 1,500 branded cans, and delivery fleet."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, title_color=NAVY, accent_top=TEAL)

# ==============================================================================
# SLIDE 3: MARKET GAP & PRAKASAM DISTRICT DEMAND
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
set_bg(s3)
add_header(s3, "The Market Opportunity: Prakasam District & NH16 Corridor",
           "Massive Unmet B2B Demand Between Expensive National Brands & Uncertified Local Suppliers", 3)

add_card(s3, 0.55, 1.35, 5.85, 2.65,
         "1. National Brands Fail Local B2B Needs",
         [
             "• Bisleri, Kinley & Aquafina price 1L cases at ₹140–₹160 to shops, squeezing retailer margins to just ₹80–₹90/case.",
             "• Rigid distributor schedules, high minimum order quantities (MOQs), and zero personalized service for rural mandapams & highway dhabas."
         ], accent_top=AMBER)

add_card(s3, 0.55, 4.2, 5.85, 2.65,
         "2. Uncertified Local Plants Face Regulatory Shutdown",
         [
             "• Most small local water units lack BIS IS 14543 ISI marks and in-house microbiology labs, risking FSSAI raids and closure.",
             "• Hotels, corporate offices, hospitals, and large wedding halls legally require BIS/ISI + FSSAI certified packaged water."
         ], accent_top=NAVY)

# Right side table: Verified Prakasam Addressable Segments
tb_title = s3.shapes.add_textbox(Inches(6.65), Inches(1.35), Inches(6.1), Inches(0.4))
p_t = tb_title.text_frame.paragraphs[0]
p_t.text = "Addressable B2B Market Within 50 km of Karavadi"
p_t.font.name = "Calibri"
p_t.font.size = Pt(15)
p_t.font.bold = True
p_t.font.color.rgb = NAVY

tbl_shape = s3.shapes.add_table(6, 4, Inches(6.65), Inches(1.8), Inches(6.1), Inches(2.9))
tbl = tbl_shape.table
headers = ["B2B Segment", "District Count", "Year 1 Target", "Order Behavior"]
rows_data = [
    ["Restaurants & NH16 Dhabas", "1,200+", "40 Active Accts", "Daily repeat (15–25 cans/day)"],
    ["Marriage Mandapams", "150+", "15 Venues", "Bulk events (200–500 cans + 250ml)"],
    ["Hotels, Lodges & Hospitals", "300+", "20 Accounts", "Contract 1L/500ml cases + cans"],
    ["Catering Agencies", "500+", "10 Agencies", "Weekend peak volume + commissions"],
    ["Kirana Shops & Bakeries", "540+ Leads", "80+ Retail Shops", "High-margin 1L & 500ml chillers"]
]
for c_i, h in enumerate(headers):
    tbl.cell(0, c_i).text = h
for r_i, rdata in enumerate(rows_data, 1):
    for c_i, val in enumerate(rdata):
        tbl.cell(r_i, c_i).text = val
style_table(tbl, [1.75, 1.05, 1.3, 2.0])

add_card(s3, 6.65, 4.9, 6.1, 1.95,
         "Ready-to-Call Sales Database Already Compiled",
         [
             "• AP_Water_Prospects_FULL_6960.xlsx: 6,960 total AP prospects across 13 districts.",
             "• Prakasam District Specific: 540+ verified prospects mapped across 18 mandals (Ongole, Addanki, Chirala, Singarayakonda, Maddipadu) — ready for Day 1 sales calls."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=TEAL)

# ==============================================================================
# SLIDE 4: DUAL-LINE BUSINESS MODEL (2000 LPH)
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
set_bg(s4)
add_header(s4, "Product Portfolio & Dual-Line Revenue Engine (2,000 LPH)",
           "Balancing High-Margin 20L Reusable Cans (Cash Cow) with High-Volume Sealed PET Bottles (Scale)", 4)

add_card(s4, 0.55, 1.35, 3.9, 5.5,
         "Line 1: 20-Litre Reusable Cans",
         [
             "• Capacity: 120 Cans / Hour (Automatic 2-stage hot caustic internal washer + ozone rinse + pneumatic capper).",
             "• Factory Gate Cost: ₹5.70 / can.",
             "• Delivered Cost: ₹10.00 / can.",
             "• Selling Price Matrix:",
             "   - Wholesale Pickup: ₹14 – ₹16",
             "   - Retail Shops / Dhabas: ₹22 – ₹25",
             "   - Offices / Hospitals: ₹30 – ₹35",
             "   - Direct Homes: ₹40 – ₹45",
             "• Gross Margin: 54.5% to 77.8%.",
             "• Security: Mandatory ₹150 deposit per jar protects 100% of plastic asset capital."
         ], accent_top=TEAL)

add_card(s4, 4.7, 1.35, 3.9, 5.5,
         "Line 2: Sealed PET Bottles (24-BPM)",
         [
             "• Capacity: 1,440 Bottles / Hour (Automatic 8-head rinser, 8-head filler, 4-head capper + shrink sleeve + CIJ date coder).",
             "• SKUs Produced:",
             "   - 1,000 ml (Case of 12): Cost ₹50.16 → Wholesale ₹75.00.",
             "   - 500 ml (Case of 24): Cost ₹64.80 → Wholesale ₹95.00.",
             "   - 250 ml Event Pack (Box of 48): Cost ₹48.00 → Wholesale ₹75.00.",
             "• Gross Margin: 30% to 36% at plant gate.",
             "• High brand visibility across NH16 highway restaurants, lodges, and wedding halls."
         ], accent_top=BLUE if False else NAVY)

add_card(s4, 8.85, 1.35, 3.9, 5.5,
         "9-Stage Triple Purification Flow",
         [
             "1. Raw Borewell Sump (25,000 L)",
             "2. Pre-Chlorination (1.0 ppm NaOCl)",
             "3. Multi-Grade Sand Filter (<2 NTU)",
             "4. Activated Carbon Filter (IV >1100)",
             "5. Antiscalant Dosing (3.8 mg/L SHMP)",
             "6. Dual 5µ + 1µ SS316 Cartridges",
             "7. High-Pressure RO (4x 8040 BW)",
             "8. Mineralizer Blend (110–130 ppm TDS)",
             "9. Corona Ozonator (0.3 ppm) + 254nm UV",
             "• Stored in food-grade SS304 tanks inside Class 100/1000 positive-pressure cleanroom."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=AMBER)

# ==============================================================================
# SLIDE 5: COMPETITIVE ADVANTAGE (RETAILER MARGIN EDGE + CHART 2)
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
set_bg(s5)
add_header(s5, "Our Unfair Competitive Advantage: Why Shops Switch Fast",
           "We Give Kirana Shops & Restaurants 55% More Profit Per Bottle Than National Brands", 5)

s5.shapes.add_picture(os.path.join(chart_dir, "chart_2_retailer_margin.png"), Inches(0.55), Inches(1.4), width=Inches(6.6))

add_card(s5, 7.4, 1.4, 5.35, 2.5,
         "1. The 'Double Retailer Margin' Hook",
         [
             "• Shopkeepers earn only ₹80–₹90 per case on Bisleri/Kinley.",
             "• With Karavadi (supplied at ₹100/case, sold at ₹240 MRP), shopkeepers pocket ₹140/case (+55.6% more profit).",
             "• Result: Shopkeepers actively promote our bottle first to customers!"
         ], fill_color=LIGHT_AMBER, border_color=AMBER, accent_top=AMBER)

add_card(s5, 7.4, 4.15, 5.35, 2.7,
         "2. Regulatory & Local Trust Moat",
         [
             "• Gundlakamma River Belt Authenticity: Local origin story + crisp 110–130 ppm mineralized sweet taste.",
             "• Full BIS IS 14543 ISI Mark: Locks out cheap uncertified competitors from corporate, hospital, and premium mandapam contracts.",
             "• Same-Day Dispatch: Orders via WhatsApp before 9 AM delivered same afternoon within 50 km radius."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=TEAL)

# ==============================================================================
# SLIDE 6: TECHNICAL, HYDROGEOLOGICAL & REGULATORY READINESS
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
set_bg(s6)
add_header(s6, "Technical, Hydrogeological & BIS Regulatory Readiness",
           "Engineering Due Diligence Completed Across Water Source, Cleanroom CAD & Statutory Licensing", 6)

add_card(s6, 0.55, 1.35, 3.9, 5.45,
         "Phase 1: Ground & Water Verified",
         [
             "• 20 regional borehole reports mapped.",
             "• Karavadi Site Bore 1 (260 ft): 11,800 LPH yield, TDS 1,120 mg/L, Zero Coliforms.",
             "• Karavadi Site Bore 2 (290 ft): 12,400 LPH yield (standby redundancy).",
             "• Required Raw Feed: 4,444 LPH for 2,000 LPH permeate (45% recovery) → >5x aquifer safety margin!",
             "• LSI (+1.23) & SDI (3.53) solved with 3.8 mg/L phosphonate antiscalant."
         ], accent_top=TEAL)

add_card(s6, 4.7, 1.35, 3.9, 5.45,
         "Phases 2–3: BIS Cleanroom & Plant",
         [
             "• Plot: 10,000 sq ft (leased/family plot) with 3,500 sq ft PEB shed & 25,000L RCC sump.",
             "• Class 100/1000 Positive-Pressure Filling Room (+20 Pa, 30 ACH, H14 HEPA filters, 3mm epoxy floor).",
             "• Double Airlocks: Gowning vestibule + 25 m/s HEPA air shower.",
             "• 4x 8040 Brackish RO Membranes (148.8 m² area, +32% safety buffer).",
             "• Specific Energy: 2.90 kWh/m³ (₹0.45 electricity per 20L can)."
         ], accent_top=NAVY)

add_card(s6, 8.85, 1.35, 3.9, 5.45,
         "Phases 4–5: BIS & Lab Compliance",
         [
             "• Full In-House Lab: 42 chemical & micro testing instruments (LAF bench, BOD incubator, autoclave, spectrophotometer).",
             "• Mandatory Personnel: 1 B.Sc/M.Sc Chemist + 1 Microbiologist.",
             "• 20 Lab QC SOPs ready for BIS STI audits (Hourly pH/TDS/O3, Daily 250ml Coliform filter).",
             "• 10 Statutory Filings Mapped: CGWA NOC, APPCB CTE/CTO, BIS Form V, FSSAI 14.1.4, LMPC, Trademark."
         ], accent_top=AMBER)

# ==============================================================================
# SLIDE 7: TURNKEY ₹50.00 LAKH CAPEX BREAKDOWN (WITH DONUT CHART)
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
set_bg(s7)
add_header(s7, "Turnkey Capital Expenditure Plan: ₹50.00 Lakhs",
           "Asset-Heavy, Lease-Land Model Maximizes Production Capacity Without Locking Cash in Real Estate", 7)

s7.shapes.add_picture(os.path.join(chart_dir, "chart_1_capex_donut.png"), Inches(0.45), Inches(1.35), width=Inches(6.2))

tbl7_shape = s7.shapes.add_table(9, 3, Inches(6.85), Inches(1.45), Inches(5.9), Inches(5.25))
t7 = tbl7_shape.table
h7 = ["CAPEX / Setup Category", "Amount (₹ L)", "% Share"]
d7 = [
    ["Civil Shed, Epoxy Cleanroom, HEPA & 25kL Sump", "₹12.00 L", "24.0%"],
    ["2000 LPH RO Skid, SS304 Tanks, Ozone & UV", "₹10.00 L", "20.0%"],
    ["20L Auto Can Line + 24-BPM PET + Sleeving/CIJ", "₹7.50 L", "15.0%"],
    ["Dual Borewells, Pumps, 35HP Power & 40kVA DG", "₹6.50 L", "13.0%"],
    ["In-House BIS Chemical & Micro QC Laboratory", "₹4.50 L", "9.0%"],
    ["1,500 Branded 20L Cans + Delivery Fleet Fitout", "₹4.50 L", "9.0%"],
    ["BIS IS 14543, FSSAI, CGWA, APPCB & Pre-Op", "₹2.00 L", "4.0%"],
    ["TOTAL TURNKEY + ₹3.00L WORKING CAPITAL", "₹50.00 L", "100.0%"],
]
for ci, hv in enumerate(h7): t7.cell(0, ci).text = hv
for ri, rv in enumerate(d7, 1):
    for ci, val in enumerate(rv):
        t7.cell(ri, ci).text = val
style_table(t7, [3.75, 1.15, 1.0])
# Bold last row
for ci in range(3):
    t7.cell(8, ci).fill.solid()
    t7.cell(8, ci).fill.fore_color.rgb = LIGHT_TEAL
    t7.cell(8, ci).text_frame.paragraphs[0].font.bold = True

# ==============================================================================
# SLIDE 8: UNIT ECONOMICS & PRICING POWER (WITH CHART 3)
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
set_bg(s8)
add_header(s8, "Unit Economics: Rupee-by-Rupee Cost & Profit Math",
           "High Contribution Margins Across Reusable Cans (54.5%) and Sealed PET Cases (30.0%)", 8)

s8.shapes.add_picture(os.path.join(chart_dir, "chart_3_unit_economics.png"), Inches(0.5), Inches(1.4), width=Inches(7.35))

add_card(s8, 8.05, 1.4, 4.75, 2.6,
         "20-Litre Can Cost Stack",
         [
             "• Water + Power + Chemicals: ₹0.85",
             "• Virgin Cap + Neck Shrink Seal: ₹1.25",
             "• Direct Plant Labor: ₹1.10",
             "• Can Amortization (₹150 / 60 uses): ₹2.50",
             "• Plant Gate Cost = ₹5.70 | Delivery = ₹4.30",
             "• Total Delivered Cost = ₹10.00 vs ₹22.00 Avg Price"
         ], accent_top=TEAL)

add_card(s8, 8.05, 4.2, 4.75, 2.6,
         "1-Litre Case (12 Bottles) Cost Stack",
         [
             "• 18.5g Preform + Cap + Label: ₹3.03 / btl",
             "• Water + Blowing + Filling + Wrap: ₹1.15 / btl",
             "• Mfg Cost = ₹4.18/btl = ₹50.16 / case",
             "• Delivery Overhead: ₹2.34 / case → ₹52.50",
             "• Wholesale Selling Price: ₹75.00 / case",
             "• Plant Contribution = ₹22.50 / case (30%)"
         ], accent_top=NAVY)

# ==============================================================================
# SLIDE 9: 3-YEAR REVENUE & PROFITABILITY PROJECTIONS (WITH CHART 4)
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
set_bg(s9)
add_header(s9, "3-Year Financial Projections (Post-BIS Commercial Launch)",
           "Conservative Utilization Ramp (43% → 67% → 87%) Generates ₹76.51L Cumulative EBITDA", 9)

s9.shapes.add_picture(os.path.join(chart_dir, "chart_4_3yr_financials.png"), Inches(0.5), Inches(1.4), width=Inches(6.95))

tbl9_shape = s9.shapes.add_table(9, 4, Inches(7.6), Inches(1.45), Inches(5.2), Inches(4.15))
t9 = tbl9_shape.table
h9 = ["P&L Line Item (₹ Lakhs)", "Year 1", "Year 2", "Year 3"]
d9 = [
    ["Shift Utilization (16h)", "42.6%", "66.6%", "87.1%"],
    ["Gross Revenue", "₹92.98 L", "₹148.82 L", "₹198.90 L"],
    ["Variable COGS & Logistics", "₹55.82 L", "₹89.85 L", "₹120.70 L"],
    ["Gross Profit (40%)", "₹37.16 L", "₹58.97 L", "₹78.20 L"],
    ["Fixed Overheads & Mktg", "₹26.19 L", "₹32.66 L", "₹38.97 L"],
    ["EBITDA", "₹10.97 L", "₹26.30 L", "₹39.24 L"],
    ["Net Profit After Tax (PAT)", "₹5.08 L", "₹16.58 L", "₹26.28 L"],
    ["Cash Accrual (PAT+Dep)", "₹9.28 L", "₹20.78 L", "₹30.48 L"],
]
for ci, hv in enumerate(h9): t9.cell(0, ci).text = hv
for ri, rv in enumerate(d9, 1):
    for ci, val in enumerate(rv):
        t9.cell(ri, ci).text = val
style_table(t9, [2.35, 0.95, 0.95, 0.95])
for ci in range(4):
    t9.cell(8, ci).fill.solid()
    t9.cell(8, ci).fill.fore_color.rgb = LIGHT_TEAL
    t9.cell(8, ci).text_frame.paragraphs[0].font.bold = True

add_card(s9, 7.6, 5.75, 5.2, 1.15,
         "3-Year Cumulative Cash Power",
         ["• 3-Yr Revenue: ₹4.41 Cr | 3-Yr Cash Accrual: ₹60.53L (121% of total ₹50L capital)."],
         fill_color=LIGHT_AMBER, border_color=AMBER, accent_top=AMBER)

# ==============================================================================
# SLIDE 10: BREAK-EVEN & 36-MONTH CASH FLOW CURVE (WITH CHART 5)
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
set_bg(s10)
add_header(s10, "Break-Even Analysis & 36-Month Cash Recovery Trajectory",
           "Low Fixed Overhead Structure Means Operating Break-Even Requires Just 721 Cans/Day Equivalent", 10)

s10.shapes.add_picture(os.path.join(chart_dir, "chart_5_cashflow_curve.png"), Inches(0.5), Inches(1.4), width=Inches(7.35))

add_card(s10, 8.05, 1.4, 4.75, 2.55,
         "Operating Break-Even Math",
         [
             "• Monthly Fixed Overhead (Y1): ₹1,95,000 + ₹23,000 Mktg ≈ ₹2.18 L/mo.",
             "• Weighted Blended Contribution Margin: 40.0% of Revenue.",
             "• Break-Even Revenue = ₹5.45 Lakhs/month.",
             "• Equivalent Volume: ~721 Cans/day (or 450 cans + 140 1L cases/day) — only 38% plant capacity!"
         ], accent_top=NAVY)

add_card(s10, 8.05, 4.15, 4.75, 2.7,
         "Timeline Milestones (Day 1 to Payback)",
         [
             "• Months 1–4: Civil Shed, Borewells, RO Skid & Lab Installation.",
             "• Months 5–6: NABL Testing, BIS IS 14543 Inspection & FSSAI Grant.",
             "• Month 7: Commercial Launch (20+ Pilot Accounts).",
             "• Month 11: Monthly Cash Flow Turns Positive.",
             "• Month ~34–35: 100% of ₹50L Capital Fully Recovered; Year 4+ Generates ₹30L+/yr Pure Cash."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=TEAL)

# ==============================================================================
# SLIDE 11: 3 FLEXIBLE PARTNERSHIP & INVESTMENT STRUCTURES (WITH CHART 6)
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
set_bg(s11)
add_header(s11, "3 Flexible Partner & Co-Investor Deal Structures",
           "Designed So Partners Can Choose Zero-Debt Equity, Low-Outlay Bank Leverage, or Fixed Priority Payout", 11)

s11.shapes.add_picture(os.path.join(chart_dir, "chart_6_deal_options.png"), Inches(0.45), Inches(1.4), width=Inches(6.6))

add_card(s11, 7.2, 1.38, 5.58, 1.72,
         "Option A: All-Equity Syndicate (₹50L Total Equity, 0% Debt)",
         [
             "• Example: Promoter ₹15L (30%) + 1 Lead Partner ₹35L (70%) OR 2 Partners ₹25L each (50/50) OR 4 Partners ₹12.5L each (25% each).",
             "• Zero bank EMI pressure; 50% of quarterly net cash distributed as partner dividends."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=TEAL)

add_card(s11, 7.2, 3.25, 5.58, 1.72,
         "Option B: Bank Loan + PMEGP Subsidy (Only ₹20L Equity!)",
         [
             "• Capital Stack: Equity ₹20L (Promoter ₹8L + Partner ₹12L) + Bank Term Loan ₹22.5L + PMEGP Rural Subsidy ₹7.5L–₹10L.",
             "• Partner puts only ₹12L (for 60% of equity / 50–60% profit share) -> >120% cash-on-equity ROI in 3 years!"
         ], fill_color=WHITE, border_color=NAVY, accent_top=NAVY)

add_card(s11, 7.2, 5.12, 5.58, 1.72,
         "Option C: Silent Investor Priority Payout (₹25L Contribution)",
         [
             "• Investor puts ₹25L + Promoter arranges ₹25L (own + loan).",
             "• Investor gets ₹70,000/month priority payout from Month 7 until ₹25L + 15% p.a. yield is paid back, plus keeps 25% perpetual equity."
         ], fill_color=LIGHT_AMBER, border_color=AMBER, accent_top=AMBER)

# ==============================================================================
# SLIDE 12: GO-TO-MARKET & 180-DAY SALES EXECUTION PLAN
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
set_bg(s12)
add_header(s12, "Go-To-Market Plan: Routes, Scripts & Account Acquisition",
           "Structured Territory Loops + High-Margin Trial Sampling Convert 60+ Accounts in First 90 Days", 12)

add_card(s12, 0.55, 1.38, 6.0, 2.75,
         "Clustered Logistics Loops (2x 1.5-Ton Trucks)",
         [
             "• Route A (Mon/Wed/Fri): Ongole Urban Core, Collectorate, Santhapet, Kurnool Rd (65 Kiranas, 28 Offices, 12 Hospitals | 24 km loop).",
             "• Route B (Tue/Thu/Sat): NH16 Dhabas, Maddipadu, Addanki Corridor (45 Highway Dhabas, 20 Petrol Bunks | 38 km loop).",
             "• Route C (Daily): Singarayakonda & Pellur Bypass Commercial Belt (32 km).",
             "• Route D (Event Dispatch): 150+ Marriage Mandapams across Prakasam."
         ], accent_top=NAVY)

add_card(s12, 0.55, 4.3, 6.0, 2.55,
         "Free-Trial + Double-Margin Conversion Funnel",
         [
             "• Step 1: Drop 1 FREE chilled 1L case at target Kirana shop / restaurant.",
             "• Step 2: Show BIS ISI mark + ₹140/case retail profit (vs ₹90 on Bisleri).",
             "• Step 3: Collect ₹150 refundable security deposit per 20L jar on Day 1.",
             "• Step 4: Lock chiller exclusivity with free branded counter rack / visi-cooler."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=TEAL)

add_card(s12, 6.8, 1.38, 5.95, 5.47,
         "180-Day Launch & Revenue Milestone Schedule",
         [
             "• Days 1–60 (Civil & Borewell Phase): Register Pvt Ltd / LLP, file CGWA & APPCB CTE, construct 3,500 sq ft PEB shed & 25kL sump, commission 2000 LPH RO skid.",
             "• Days 61–120 (Lab & BIS Licensing Phase): Set up 42-instrument QC lab, hire Chemist & Microbiologist, run trials, seal BIS samples for NABL 52-parameter test.",
             "• Days 121–150 (Soft Launch & Pre-Booking): Receive BIS CM/L & FSSAI 14.1.4 license. Sign 25 pilot restaurants + 5 mandapams from our 540-lead Prakasam database.",
             "• Days 151–180 (Full Commercial Dispatch): Hit 550+ cans/day + 160 PET cases/day run rate (~₹7.5L+/month billing), activate UPI QR direct settlements."
         ], accent_top=AMBER)

# ==============================================================================
# SLIDE 13: PARTNER PROTECTION, GOVERNANCE & ANTI-LEAKAGE CONTROLS
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
set_bg(s13)
add_header(s13, "Partner Protection, Governance & Anti-Leakage Controls",
           "Built-In Financial & Operational Safeguards So Every Partner Sees Every Rupee Clearly", 13)

cards_13 = [
    ("1. Joint Escrow / Dual-Signatory Bank",
     ["• All partner capital enters a dedicated Pvt Ltd / LLP Current Account.",
      "• Dual maker-checker OTP / joint signature required for any payment above ₹25,000.",
      "• Monthly GST, bank statement & Excel P&L shared automatically on the 5th of every month."], NAVY),
    ("2. Zero Cash Leakage (On-Can UPI QR)",
     ["• Dynamic UPI QR code printed directly on 20L can neck seals & invoices — customer payments hit company bank account directly.",
      "• Daily Truck Balancing (Form SEC-04): Full Loaded = Full Returned + Empties + New Deposits."], TEAL),
    ("3. ₹150 Can Deposit & Asset Security",
     ["• Mandatory ₹150 refundable deposit per jar collected upfront from shops/homes.",
      "• Permanent hot-stamped branding on every jar + strict 1-for-1 empty swap rule.",
      "• OBD-II GPS geofencing + anti-siphon diesel caps on delivery vehicles."], GREEN),
    ("4. Clear Dividend & Exit Clauses",
     ["• 50% of Net Profit distributed quarterly once ₹5.0L working capital reserve is met.",
      "• Buyback / Exit Option: Partner can sell equity back at 4.5x trailing EBITDA or to incoming investors after Month 24/36.",
      "• Live mobile access to plant CCTV & tally cloud reports."], AMBER)
]

for idx, (ct, cb, acc) in enumerate(cards_13):
    col = idx % 2
    row = idx // 2
    add_card(s13, 0.55 + col * 6.25, 1.4 + row * 2.8, 5.95, 2.58, ct, cb, accent_top=acc)

# ==============================================================================
# SLIDE 14: RISK MATRIX & ENGINEERING/COMMERCIAL MITIGANTS
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
set_bg(s14)
add_header(s14, "Risk Matrix & Concrete Operational Mitigants",
           "Every Major Technical, Regulatory, and Market Risk Identified and Engineered Out", 14)

tbl14_shape = s14.shapes.add_table(7, 4, Inches(0.55), Inches(1.4), Inches(12.2), Inches(5.4))
t14 = tbl14_shape.table
h14 = ["Risk Factor", "Severity", "Concrete Mitigation Already Built Into Plan", "Owner / Control"]
d14 = [
    ["Groundwater Depletion / Pump Failure", "Medium", "Dual deep borewells (260ft & 290ft) spaced 50m apart + 25,000L RCC underground buffer sump (5 hrs backup).", "Plant Engg / GW-01 & 02"],
    ["RO Membrane Scaling (Hardness/Silica)", "High", "Automated 3.8 mg/L phosphonate antiscalant interlocked electrically to HP pump + monthly acid/alkali CIP.", "Chemist / SOP MC-05"],
    ["BIS Inspection Delay or Batch Failure", "High", "Class 100/1000 cleanroom built strictly to IS 14543 CAD + 42-instrument on-site lab + 20 SOPs pre-trialled.", "Microbiologist / QC-03"],
    ["Driver Cash Theft / Empty Jar Loss", "High", "UPI QR directly to bank + ₹150 jar deposit + hot-stamped branding + Form SEC-04 daily gate audit.", "Accounts / CTRL-01 & 02"],
    ["Unpaid Shop Credit (Khata Bad Debt)", "Medium", "Strict 1-cycle credit cap: no new delivery until prior invoice is cleared; Mandapams pay 100% Advance/COD.", "Sales Head / CTRL-04"],
    ["Summer Power Cuts in Prakasam", "Medium", "40 kVA silent Kirloskar DG set with Automatic Mains Failure (AMF) panel keeps 2000 LPH + chiller running 24/7.", "Plant Utility / CV-17"]
]
for ci, hv in enumerate(h14): t14.cell(0, ci).text = hv
for ri, rv in enumerate(d14, 1):
    for ci, val in enumerate(rv):
        t14.cell(ri, ci).text = val
style_table(t14, [2.75, 1.0, 6.45, 2.0])

# ==============================================================================
# SLIDE 15: PROJECT EXECUTION TEAM & 107-DOCUMENT BLUEPRINT ASSET
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
set_bg(s15)
add_header(s15, "Execution Readiness: 107 Engineering & Business Documents Complete",
           "We Are Not Starting From Zero — Every SOP, CAD Plan, Cost Sheet & Prospect List Is Already Built", 15)

add_card(s15, 0.55, 1.4, 5.95, 5.4,
         "Complete Operational Blueprint Ready in Repository",
         [
             "• Phase 1 (20 Files): Hydrogeological Ground Reports (GW-01 to GW-20).",
             "• Phase 2 (20 Files): 2D/3D Civil & Cleanroom CAD Specs (CV-01 to CV-20).",
             "• Phase 3 (20 Files): 2000 LPH Machinery & Calibration SOPs (MC-01 to MC-20).",
             "• Phase 4 (10 Files): BIS IS 14543, FSSAI, CGWA & APPCB Dossiers (LIC-01 to 10).",
             "• Phase 5 (20 Files): Lab QC Chemical & Micro SOPs (SOP-QC-01 to 20).",
             "• Phase 6 (6 Files): Financial Engineering & Excel Models (FIN-01 to 06).",
             "• Phases 7 & 8 (11 Files): B2B Sales Routes, Scripts & Fleet Controls.",
             "• Plus 540+ Prakasam Prospect Contacts & 40 Brand Taglines ready to deploy."
         ], accent_top=NAVY)

add_card(s15, 6.75, 1.4, 6.0, 2.6,
         "Core Plant Team Structure (Post-Launch)",
         [
             "• Managing Partner / Operations Lead (Promoter)",
             "• BIS-Approved Chemist + Microbiologist (2 Technical Staff)",
             "• RO Plant Operator + 20L/PET Line Packers (4 Workers)",
             "• Route Sales & Delivery Drivers (2 Drivers + 2 Loaders)"
         ], accent_top=TEAL)

add_card(s15, 6.75, 4.2, 6.0, 2.6,
         "Why Joining Early Maximizes Partner Upside",
         [
             "• Ground-floor valuation at pure asset cost (₹50L book value, zero promoter markup).",
             "• Expansion Ready: Shed & dual borewells sized to add a 2nd 2000 LPH line or automatic blow moulder in Year 3 from internal profits.",
             "• Year 4+ Potential: ₹30–40L annual distributable profit + Ongole/Nellore expansion."
         ], fill_color=LIGHT_TEAL, border_color=TEAL, accent_top=AMBER)

# ==============================================================================
# SLIDE 16: NEXT STEPS & PARTNER DISCUSSION AGENDA
# ==============================================================================
s16 = prs.slides.add_slide(blank_layout)
set_bg(s16)
set_bg(s16, NAVY)

stripe16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
stripe16.fill.solid()
stripe16.fill.fore_color.rgb = TEAL
stripe16.line.fill.background()

tb16 = s16.shapes.add_textbox(Inches(0.9), Inches(0.65), Inches(11.5), Inches(1.1))
tf16 = tb16.text_frame
tf16.word_wrap = True
p16 = tf16.paragraphs[0]
p16.text = "Next Steps to Launch Karavadi Pure Waters Together"
p16.font.name = "Calibri"
p16.font.size = Pt(34)
p16.font.bold = True
p16.font.color.rgb = WHITE

p16_sub = tf16.add_paragraph()
p16_sub.text = "4 Simple Steps From Today's Discussion to Ground-Breaking Within 21 Days"
p16_sub.font.name = "Calibri"
p16_sub.font.size = Pt(16)
p16_sub.font.color.rgb = RGBColor(0x99, 0xF6, 0xE4)

steps_16 = [
    ("STEP 1: Site & Water Visit", "Visit Karavadi site & borewell belt; inspect NABL water test data & 540 Prakasam prospect leads."),
    ("STEP 2: Choose Deal Option", "Select Option A (All-Equity), Option B (Bank+PMEGP ₹20L Equity), or Option C (Priority Payout)."),
    ("STEP 3: MoU & Joint Bank", "Sign transparent Shareholder/LLP Agreement with dual bank controls, dividend & exit clauses."),
    ("STEP 4: Vendor Lock & Build", "Release 30% advance for PEB shed & 2000 LPH RO machinery; target commercial sales in Month 7.")
]

for idx, (st_t, st_b) in enumerate(steps_16):
    left = 0.9 + idx * 2.95
    c = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(2.2), Inches(2.75), Inches(3.15))
    c.adjustments[0] = 0.05
    c.fill.solid()
    c.fill.fore_color.rgb = DARK_BLUE
    c.line.color.rgb = TEAL
    c.line.width = Pt(1.5)
    tfc = c.text_frame
    tfc.word_wrap = True
    pa = tfc.paragraphs[0]
    pa.text = st_t
    pa.font.name = "Calibri"
    pa.font.size = Pt(15.5)
    pa.font.bold = True
    pa.font.color.rgb = RGBColor(0xFB, 0xBF, 0x24)
    pa.space_after = Pt(10)
    pb = tfc.add_paragraph()
    pb.text = st_b
    pb.font.name = "Calibri"
    pb.font.size = Pt(12.5)
    pb.font.color.rgb = WHITE

cta = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(5.75), Inches(11.6), Inches(1.05))
cta.adjustments[0] = 0.1
cta.fill.solid()
cta.fill.fore_color.rgb = TEAL
cta.line.fill.background()
p_cta = cta.text_frame.paragraphs[0]
p_cta.alignment = PP_ALIGN.CENTER
p_cta.text = "Let's Review the Live Excel Financial Model & Finalize Your Partnership Share Today"
p_cta.font.name = "Calibri"
p_cta.font.size = Pt(19)
p_cta.font.bold = True
p_cta.font.color.rgb = WHITE

p_cta2 = cta.text_frame.add_paragraph()
p_cta2.alignment = PP_ALIGN.CENTER
p_cta2.text = "Companion Files: Karavadi_Investor_Partner_Financial_Model.xlsx  |  Karavadi_Investor_Partner_Discussion_Memo.docx"
p_cta2.font.name = "Calibri"
p_cta2.font.size = Pt(12)
p_cta2.font.color.rgb = RGBColor(0xE6, 0xF7, 0xF5)

prs.save(out_pptx)
print("Saved 16-slide investor pitch deck:", out_pptx)
