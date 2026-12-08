import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

base_dir = r"c:\Users\naidu\Downloads\Karavadi Water Plant"
chart_dir = os.path.join(base_dir, "office_powerpoint_decks", "charts")
out_docx = os.path.join(base_dir, "office_word_docs", "Karavadi_Investor_Partner_Discussion_Memo.docx")

doc = docx.Document()

# Page margins
for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

NAVY = RGBColor(0x0F, 0x29, 0x42)
TEAL = RGBColor(0x0D, 0x94, 0x88)
DARK = RGBColor(0x1E, 0x29, 0x3B)

def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def add_heading_styled(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.bold = True
    r.font.size = Pt(16 if level == 1 else 12.5)
    r.font.color.rgb = NAVY if level == 1 else TEAL
    return p

def add_bullet(bold_prefix, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Calibri"
        rb.font.bold = True
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = NAVY
    rt = p.add_run(text)
    rt.font.name = "Calibri"
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = DARK
    return p

def add_table_styled(headers, rows):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = "Table Grid"
    for ci, h in enumerate(headers):
        cell = t.rows[0].cells[ci]
        set_cell_bg(cell, "0F2942")
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Calibri"; r.font.bold = True; r.font.size = Pt(10); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for ri, rdata in enumerate(rows, 1):
        bg = "F8FAFC" if ri % 2 == 0 else "FFFFFF"
        for ci, val in enumerate(rdata):
            cell = t.rows[ri].cells[ci]
            set_cell_bg(cell, bg)
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.name = "Calibri"; r.font.size = Pt(9.5); r.font.color.rgb = DARK
    doc.add_paragraph()
    return t

# Cover Banner
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
r_t = p_title.add_run("KARAVADI PURE WATERS PVT. LTD.\n")
r_t.font.name = "Calibri"; r_t.font.size = Pt(24); r_t.font.bold = True; r_t.font.color.rgb = NAVY
r_sub = p_title.add_run("Investor & Co-Partner Discussion Memorandum, Deal Term Sheet & Q&A Playbook\n")
r_sub.font.name = "Calibri"; r_sub.font.size = Pt(14); r_sub.font.bold = True; r_sub.font.color.rgb = TEAL
r_meta = p_title.add_run("2,000 LPH BIS IS 14543:2016 Certified Packaged Drinking Water Plant | Karavadi Village, Ongole Mandal, Prakasam Dist., AP")
r_meta.font.name = "Calibri"; r_meta.font.size = Pt(10.5); r_meta.font.color.rgb = DARK

# Section 1
add_heading_styled("1. Executive Brief: Why We Are Inviting Capital & Strategic Partners")
p1 = doc.add_paragraph()
p1.add_run(
    "This memorandum is designed for face-to-face meetings with prospective equity partners, silent co-investors, or working co-founders. "
    "The Karavadi Pure Waters project has already completed 100% of its technical hydrogeology surveys, 2D/3D BIS-compliant cleanroom CAD layouts, "
    "RO machinery engineering, BIS/FSSAI licensing checklists, and Prakasam district B2B market mapping (540+ verified prospects across 18 mandals). "
    "The only reason launch has been paused is to structure the ₹50.00 Lakh turnkey funding safely through shared partner equity or bank+PMEGP leverage rather than under-capitalizing."
).font.size = Pt(10.5)

add_table_styled(
    ["Key Project Metric", "Verified Figure", "Investor Significance"],
    [
        ["Plant Rated Capacity", "2,000 LPH (32,000 L/day on 16h)", "Dual-Line: 20L Cans + 1L/500ml/250ml PET"],
        ["Total Turnkey CAPEX + WC", "₹50.00 Lakhs (Lease-Land Model)", "100% goes to revenue-generating plant & fleet"],
        ["Confirmed Aquifer Yield", "11,800 LPH (Bore 1) & 12,400 LPH (Bore 2)", ">5x raw feed safety cushion (4,444 LPH needed)"],
        ["20L Can Unit Economics", "₹10.00 Delivered vs ₹22.00 Avg B2B Price", "54.5% contribution margin (₹12.00/can)"],
        ["1L PET Case (12 Btls)", "₹52.50 Delivered vs ₹75.00 Wholesale", "Shopkeeper earns ₹140/case vs ₹90 on Bisleri"],
        ["Operating Break-Even", "₹5.45 Lakhs/month (~721 Cans/day equiv.)", "Achieved at <40% plant capacity"],
        ["3-Year Revenue Trajectory", "Y1 ₹92.98L -> Y2 ₹148.82L -> Y3 ₹198.90L", "42.6% -> 66.6% -> 87.1% utilization"],
        ["3-Year Cash Accrual", "₹60.53 Lakhs (PAT + Depreciation)", "Full ₹50L capital payback by Month ~35 from Day 1"],
    ]
)

# Section 2
add_heading_styled("2. Three Flexible Partnership & Funding Options to Discuss")
add_bullet("Option A — All-Equity Co-Founding Syndicate (₹50.00 Lakhs Total Equity, Zero Bank Debt): ",
           "Ideal when 2 to 4 partners pool capital with zero monthly EMI pressure. Example splits: (i) Lead Promoter ₹15L (30%) + 1 Lead Partner ₹35L (70%), "
           "(ii) 2 Equal Partners ₹25L each (50%/50%), or (iii) 4 Partners ₹12.5L each (25% each). Over 3 operating years, cumulative cash accrual is ₹60.53L (₹30.27L per 50% partner), plus ownership of an asset-backed ₹2 Cr/year enterprise.")
add_bullet("Option B — Bank Term Loan + PMEGP Subsidy + Co-Investor (Only ₹20.00 Lakhs Total Equity!): ",
           "Ideal if partners want minimal cash outlay. Stack: Promoter Equity ₹8.00L (40% equity) + Co-Investor ₹12.00L (60% equity) + Bank Term Loan ₹22.50L (@10.5%, 5 yrs) + PMEGP Rural Manufacturing Subsidy ₹7.50L–₹10.00L. "
           "Partner puts in just ₹12.00 Lakhs and receives 60% equity in a ₹50L BIS-certified plant.")
add_bullet("Option C — Silent Investor Priority Payout + Equity Kicker (₹25.00 Lakhs Contribution): ",
           "Ideal for conservative investors wanting predictable monthly cash return first. Investor contributes ₹25.00L (Promoter arranges remaining ₹25L via own funds + loan). "
           "Investor receives ₹70,000/month priority cash payout from Month 7 until ₹25.00L principal + 15% p.a. return is recovered, while retaining 25% perpetual equity.")

doc.add_picture(os.path.join(chart_dir, "chart_6_deal_options.png"), width=Inches(6.2))
doc.add_paragraph()

# Section 3
add_heading_styled("3. Partner Financial Protection & Anti-Leakage Governance Rules")
add_bullet("1. Dedicated Pvt Ltd / LLP Bank Account with Dual Authorization: ", "Every rupee of partner capital enters a joint corporate account requiring dual maker-checker approval for all payments above ₹25,000.")
add_bullet("2. Direct-to-Bank UPI QR Payments: ", "Dynamic UPI QR codes printed on 20L can neck seals route customer payments directly to the company bank account—eliminating route driver cash skimming.")
add_bullet("3. Daily Gate Reconciliation (Form SEC-04): ", "Loaded Full Cans = Returned Full Cans + Empty Cans Collected + New ₹150 Deposits. Zero inventory leaves the gate uncounted.")
add_bullet("4. ₹150 Can Deposit Ring-Fencing: ", "Every commercial shop pays a ₹150 refundable security deposit per jar, permanently hot-stamped with 'PROPERTY OF KARAVADI PURE WATERS'.")
add_bullet("5. Monthly Transparent Audit & Quarterly Dividend Rule: ", "Cloud accounting reports, GST filings, and bank statements shared on the 5th of every month; 50% of Net Profit distributed quarterly once ₹5.0L working reserve is held.")

# Section 4
add_heading_styled("4. Tough Investor Questions & Exact Fact-Based Answers (Meeting Playbook)")
qas = [
    ("Q1: Why is packaged water profitable when Bisleri & Kinley already dominate?",
     "National brands focus on retail MRPs and pay distributors ₹140–₹160/case, leaving shopkeepers only ₹80–₹90 profit per case. We supply BIS-certified 1L cases at ₹100/case (wholesale ₹75), giving the shopkeeper ₹140/case profit (+55% higher). Shopkeepers actively push our brand."),
    ("Q2: What if borewell water dries up in summer (March–May)?",
     "We tested 20 regional boreholes and selected Karavadi site bores yielding 11,800 LPH (Bore 1, 260 ft) and 12,400 LPH (Bore 2, 290 ft). Our 2,000 LPH RO needs only 4,444 LPH raw feed—giving a >5x safety buffer, backed by a 25,000L underground RCC sump."),
    ("Q3: What if local uncertified water plants undercut our 20L can price?",
     "Uncertified ₹10–₹12 local refillers cannot legally supply hotels, hospitals, corporate offices, or large marriage mandapams because they lack BIS IS 14543 ISI marks and microbiology labs. Our target B2B accounts require BIS + FSSAI certification."),
    ("Q4: Why didn't you buy land in this ₹50L budget?",
     "Buying 1.5 acres + RCC building adds ₹72L+ dead capital without producing 1 extra drop of water. Using a 10,000 sq ft long-term leased/family industrial plot puts 100% of our ₹50L directly into the Class 100 cleanroom PEB shed, 2000 LPH RO, lab, cans, and trucks—cutting payback nearly in half."),
    ("Q5: How do I know drivers won't steal cash or lose our 20L cans?",
     "Three locks: (1) Mandatory ₹150 deposit per jar, (2) 1-for-1 empty swap rule at shop doors, (3) UPI QR codes on neck seals + Form SEC-04 daily truck balance check + OBD-II GPS geofencing."),
    ("Q6: What happens if sales in Year 2 are 40% lower than projected?",
     "Our Sensitivity Stress Test (Excel Sheet 7) proves that even at 60% of Year 2 target volume (510 cans + 156 cases/day), the plant still generates ₹89.29 Lakhs revenue and positive ₹4.50 Lakhs EBITDA—zero operational cash burn."),
    ("Q7: How and when can a partner exit if they need their capital back?",
     "After a 24-month initial lock-in, any partner can (a) sell shares to existing partners at an agreed 4.5x trailing EBITDA valuation, (b) request company share buyback out of surplus Year 3+ cash reserves, or (c) continue collecting quarterly dividends."),
]
add_table_styled(["Common Investor / Partner Question", "Verified Data-Backed Response"], qas)

# Section 5
add_heading_styled("5. Meeting Checklist: What to Carry Into Your Partner Discussion")
add_bullet("1. PowerPoint Deck: ", "office_powerpoint_decks/Karavadi_Pure_Waters_Investor_Partner_Pitch_Deck.pptx (16 slides with visual charts).")
add_bullet("2. Live Excel Model: ", "office_excel_workbooks/Karavadi_Investor_Partner_Financial_Model.xlsx (Use Sheet 6 'Partner_Split_Calc' live on laptop to enter their exact investment ₹ and show their personal payout!).")
add_bullet("3. Proof Files on Hand: ", "GW_01 & GW_02 Borewell Reports (phase_1_ground_reports/) and AP_Water_Prospects_FULL_6960.xlsx (showing 540 Prakasam leads ready to call).")

doc.save(out_docx)
print("Saved Word Investor Memo:", out_docx)
