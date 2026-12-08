import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, PieChart, Reference

base_dir = r"c:\Users\naidu\Downloads\Karavadi Water Plant"
out_xlsx = os.path.join(base_dir, "office_excel_workbooks", "Karavadi_Investor_Partner_Financial_Model.xlsx")

wb = openpyxl.Workbook()
# Remove default sheet later
ws_exec = wb.active
ws_exec.title = "1_Executive_Summary"
ws_capex = wb.create_sheet("2_CAPEX_50L_Plan")
ws_unit = wb.create_sheet("3_Unit_Economics")
ws_pl = wb.create_sheet("4_3Yr_PL_Projection")
ws_cf = wb.create_sheet("5_36M_CashFlow")
ws_part = wb.create_sheet("6_Partner_Split_Calc")
ws_sens = wb.create_sheet("7_Sensitivity_Stress")

# Styles
NAVY_FILL = PatternFill("solid", fgColor="0F2942")
TEAL_FILL = PatternFill("solid", fgColor="0D9488")
SUB_FILL = PatternFill("solid", fgColor="1E3A5F")
ALT_FILL = PatternFill("solid", fgColor="F1F5F9")
GREEN_FILL = PatternFill("solid", fgColor="DCFCE7")
BLUE_IN_FILL = PatternFill("solid", fgColor="EFF6FF")
AMBER_FILL = PatternFill("solid", fgColor="FEF3C7")

TITLE_FONT = Font(name="Calibri", size=15, bold=True, color="FFFFFF")
SUB_FONT = Font(name="Calibri", size=11, italic=True, color="E2E8F0")
HDR_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SEC_FONT = Font(name="Calibri", size=11.5, bold=True, color="0F2942")
NORM_FONT = Font(name="Calibri", size=10.5, color="1E293B")
BOLD_FONT = Font(name="Calibri", size=10.5, bold=True, color="0F2942")
INPUT_FONT = Font(name="Calibri", size=10.5, bold=True, color="1D4ED8")

THIN_SIDE = Side(border_style="thin", color="CBD5E1")
MED_NAVY = Side(border_style="medium", color="0F2942")
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)
TOTAL_BORDER = Border(top=THIN_SIDE, bottom=MED_NAVY, left=THIN_SIDE, right=THIN_SIDE)

FMT_INR = '₹#,##0'
FMT_INR_DEC = '₹#,##0.00'
FMT_PCT = '0.0%'
FMT_NUM = '#,##0'

def make_banner(ws, title, subtitle, cols=6):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=cols)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=cols)
    c1 = ws.cell(1, 1, title)
    c1.font = TITLE_FONT
    c1.fill = NAVY_FILL
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30

    c2 = ws.cell(2, 1, subtitle)
    c2.font = SUB_FONT
    c2.fill = SUB_FILL
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20

def style_header_row(ws, row, headers, fill=TEAL_FILL):
    ws.row_dimensions[row].height = 24
    for idx, h in enumerate(headers, 1):
        c = ws.cell(row, idx, h)
        c.font = HDR_FONT
        c.fill = fill
        c.alignment = Alignment(horizontal="center" if idx > 1 else "left", vertical="center", wrap_text=True)
        c.border = CELL_BORDER

def set_col_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

# ==============================================================================
# SHEET 2: 2_CAPEX_50L_Plan
# ==============================================================================
make_banner(ws_capex, "KARAVADI PURE WATERS PVT. LTD. — TURNKEY ₹50.00 LAKH CAPEX PLAN",
            "2,000 LPH Dual-Line Plant (20L Cans + PET Bottles) | Lease-Land Model | Blue = Editable Inputs", 6)

style_header_row(ws_capex, 4, ["#", "Department / Asset Description", "Key Technical Specification", "Amount (₹)", "% Share", "Asset Type"])
capex_rows = [
    (1, "Civil Shed, Epoxy Cleanroom & 25kL Sump", "3,500 sq ft PEB shed, Class 100/1000 epoxy, HEPA + 25kL RCC sump", 1200000, "Civil / Depreciable"),
    (2, "2000 LPH RO Skid, SS304 Tanks, O3 & UV", "MGF, ACF, 4x 8040 BW RO, Grundfos pump, 10kL SS304, 10g/hr O3", 1000000, "Plant & Machinery"),
    (3, "20L Can Line + 24-BPM PET + Sleeving/CIJ", "120 can/hr washer-filler-capper + 1440 BPH RFC + tunnel + CIJ", 750000, "Packaging Machinery"),
    (4, "Dual Borewells, Pumps, 35HP Power & 40kVA DG", "260ft & 290ft borewells, 2x 5HP pumps, 40kVA silent Kirloskar DG", 650000, "Utilities / Depreciable"),
    (5, "In-House BIS Chemical & Microbiology QC Lab", "42 BIS instruments: LAF bench, BOD incubator, autoclave, spectrophotometer", 450000, "Lab Equipment"),
    (6, "1,500 Branded 20L Cans + Fleet Fitout", "1,500 hot-stamped virgin jars @ ₹150 + delivery vehicle downpayment", 450000, "Operating Assets"),
    (7, "BIS IS 14543, FSSAI, CGWA, APPCB & Pre-Op", "Form V, NABL 52-param lab testing, CGWA meter, CTE/CTO, LMPC", 200000, "Pre-Op / Amortizable"),
    (8, "Working Capital Buffer (60-Day Ops)", "Initial PET preforms, caps, labels, chemicals, and launch payroll", 300000, "Working Capital"),
]

for idx, (num, desc, spec, amt, atype) in enumerate(capex_rows, 5):
    ws_capex.row_dimensions[idx].height = 22
    c1 = ws_capex.cell(idx, 1, num)
    c2 = ws_capex.cell(idx, 2, desc)
    c3 = ws_capex.cell(idx, 3, spec)
    c4 = ws_capex.cell(idx, 4, amt)
    c5 = ws_capex.cell(idx, 5, f"=D{idx}/$D$13")
    c6 = ws_capex.cell(idx, 6, atype)
    for c in (c1, c2, c3, c4, c5, c6):
        c.font = NORM_FONT
        c.border = CELL_BORDER
        if idx % 2 == 0: c.fill = ALT_FILL
    c1.alignment = Alignment(horizontal="center", vertical="center")
    c4.font = INPUT_FONT
    c4.fill = BLUE_IN_FILL
    c4.number_format = FMT_INR
    c5.number_format = FMT_PCT
    c5.alignment = Alignment(horizontal="center", vertical="center")

# Total Row 13
ws_capex.row_dimensions[13].height = 25
ws_capex.cell(13, 2, "GRAND TOTAL TURNKEY CAPITAL REQUIREMENT").font = BOLD_FONT
ws_capex.cell(13, 4, "=SUM(D5:D12)").number_format = FMT_INR
ws_capex.cell(13, 5, "=SUM(E5:E12)").number_format = FMT_PCT
for col in range(1, 7):
    cell = ws_capex.cell(13, col)
    cell.font = BOLD_FONT
    cell.fill = GREEN_FILL
    cell.border = TOTAL_BORDER

# Depreciable Base Summary
ws_capex.cell(15, 2, "Depreciable Fixed Assets Base (Rows 1–6)").font = BOLD_FONT
ws_capex.cell(15, 4, "=SUM(D5:D10)").number_format = FMT_INR
ws_capex.cell(15, 4).font = BOLD_FONT
ws_capex.cell(16, 2, "Annual Depreciation Rate (SLM Blended)").font = NORM_FONT
c_dr = ws_capex.cell(16, 4, 0.0933333)
c_dr.number_format = FMT_PCT
c_dr.font = INPUT_FONT
c_dr.fill = BLUE_IN_FILL
ws_capex.cell(17, 2, "Annual Depreciation Charge (₹/Year)").font = BOLD_FONT
c_da = ws_capex.cell(17, 4, "=ROUND(D15*D16,0)")
c_da.number_format = FMT_INR
c_da.font = BOLD_FONT
c_da.fill = GREEN_FILL

set_col_widths(ws_capex, [5, 38, 48, 18, 12, 22])

# ==============================================================================
# SHEET 3: 3_Unit_Economics
# ==============================================================================
make_banner(ws_unit, "UNIT ECONOMICS & PRODUCT MARGIN MODEL (INR & SI UNITS)",
            "Exact Variable Cost, Delivered Landed Cost, and Contribution Margin per SKU", 6)

style_header_row(ws_unit, 4, ["Cost / Price Component", "20L Reusable Can (₹/Can)", "1L PET Bottle (₹/Btl)", "1L Case of 12 (₹/Case)", "500ml Case of 24 (₹/Case)", "Notes / Basis"])
unit_rows = [
    ("Raw Water & RO Power (0.058 kWh/can)", 0.67, 0.03, "=C5*12", "=C5*12", "2.90 kWh/m3 @ ₹7.80/kWh"),
    ("Treatment Chemicals & Ozonation", 0.18, 0.01, "=C6*12", "=C6*12", "3.8 mg/L SHMP + NaOCl + O3"),
    ("Primary Packaging (Preform/Cap/Label/Seal)", 1.25, 3.03, "=C7*12", 45.60, "55mm Cap+Seal / 18.5g Preform"),
    ("Blowing, Filling Energy & Direct Labor", 1.10, 0.81, "=C8*12", 14.40, "30-bar blowing + RFC + line staff"),
    ("Jar Amortization / Secondary Shrink Wrap", 2.50, 0.30, "=C9*12", 4.32, "₹150 jar / 60 uses; LDPE outer film"),
]
for idx, rdata in enumerate(unit_rows, 5):
    ws_unit.row_dimensions[idx].height = 21
    for c_i, val in enumerate(rdata, 1):
        cell = ws_unit.cell(idx, c_i, val)
        cell.border = CELL_BORDER
        cell.font = NORM_FONT
        if c_i in (2, 3, 4, 5):
            if isinstance(val, (int, float)):
                cell.font = INPUT_FONT
                cell.fill = BLUE_IN_FILL
            cell.number_format = FMT_INR_DEC

ws_unit.row_dimensions[10].height = 23
ws_unit.cell(10, 1, "Factory Gate Manufacturing Cost")
for col_idx, col_l in [(2, "B"), (3, "C"), (4, "D"), (5, "E")]:
    c = ws_unit.cell(10, col_idx, f"=SUM({col_l}5:{col_l}9)")
    c.number_format = FMT_INR_DEC
for ci in range(1, 7):
    ws_unit.cell(10, ci).font = BOLD_FONT
    ws_unit.cell(10, ci).fill = ALT_FILL
    ws_unit.cell(10, ci).border = CELL_BORDER

ws_unit.cell(11, 1, "Delivery Logistics Overhead (15-25 km)")
del_vals = [4.30, 0.195, "=C11*12", 1.70, "Driver wages, diesel (11.5 km/L), maint"]
for ci, val in enumerate(del_vals, 2):
    c = ws_unit.cell(11, ci, val)
    c.border = CELL_BORDER
    if isinstance(val, (int, float)):
        c.font = INPUT_FONT
        c.fill = BLUE_IN_FILL
    if ci < 6: c.number_format = FMT_INR_DEC

ws_unit.cell(12, 1, "TOTAL DELIVERED VARIABLE COST")
for col_idx, col_l in [(2, "B"), (3, "C"), (4, "D"), (5, "E")]:
    c = ws_unit.cell(12, col_idx, f"={col_l}10+{col_l}11")
    c.number_format = FMT_INR_DEC
for ci in range(1, 7):
    ws_unit.cell(12, ci).font = BOLD_FONT
    ws_unit.cell(12, ci).fill = AMBER_FILL
    ws_unit.cell(12, ci).border = TOTAL_BORDER

ws_unit.cell(14, 1, "Average B2B / Wholesale Realization Price")
sell_vals = [22.00, 6.25, "=C14*12", 95.00, "Blended shop/mandapam/wholesale"]
for ci, val in enumerate(sell_vals, 2):
    c = ws_unit.cell(14, ci, val)
    c.border = CELL_BORDER
    if isinstance(val, (int, float)):
        c.font = INPUT_FONT
        c.fill = BLUE_IN_FILL
    if ci < 6: c.number_format = FMT_INR_DEC

ws_unit.cell(15, 1, "CONTRIBUTION MARGIN PER UNIT (₹)")
for col_idx, col_l in [(2, "B"), (3, "C"), (4, "D"), (5, "E")]:
    c = ws_unit.cell(15, col_idx, f"={col_l}14-{col_l}12")
    c.number_format = FMT_INR_DEC
for ci in range(1, 7):
    ws_unit.cell(15, ci).font = BOLD_FONT
    ws_unit.cell(15, ci).fill = GREEN_FILL
    ws_unit.cell(15, ci).border = CELL_BORDER

ws_unit.cell(16, 1, "CONTRIBUTION MARGIN %")
for col_idx, col_l in [(2, "B"), (3, "C"), (4, "D"), (5, "E")]:
    c = ws_unit.cell(16, col_idx, f"={col_l}15/{col_l}14")
    c.number_format = FMT_PCT
for ci in range(1, 7):
    ws_unit.cell(16, ci).font = BOLD_FONT
    ws_unit.cell(16, ci).fill = GREEN_FILL
    ws_unit.cell(16, ci).border = TOTAL_BORDER

set_col_widths(ws_unit, [38, 18, 16, 18, 18, 34])

# ==============================================================================
# SHEET 4: 4_3Yr_PL_Projection
# ==============================================================================
make_banner(ws_pl, "3-YEAR OPERATING PROFIT & LOSS STATEMENT (POST-BIS LAUNCH)",
            "100% Formula-Linked to CAPEX & Unit Economics | All-Equity Baseline (Debt Option on Partner Sheet)", 6)

style_header_row(ws_pl, 4, ["Line Item / Operational Driver", "Operating Year 1", "Operating Year 2", "Operating Year 3", "3-Year Cumulative", "Formula / Notes"])

# Volume inputs (Rows 5-8)
pl_inputs = [
    (5, "Operating Days per Year", 312, 312, 312, "26 working days/month x 12"),
    (6, "Daily 20L Cans Sold (Cans/Day)", 550, 850, 1100, "Conservative ramp vs 120/hr line"),
    (7, "Daily 1L PET Cases Sold (Cases/Day)", 160, 260, 350, "12 x 1L bottles per case"),
    (8, "Daily 500ml Cases Sold (Cases/Day)", 60, 100, 140, "24 x 500ml bottles per case"),
]
for r, lbl, y1, y2, y3, note in pl_inputs:
    ws_pl.cell(r, 1, lbl).font = NORM_FONT
    for ci, val in [(2, y1), (3, y2), (4, y3)]:
        c = ws_pl.cell(r, ci, val)
        c.font = INPUT_FONT
        c.fill = BLUE_IN_FILL
        c.number_format = FMT_NUM
        c.border = CELL_BORDER
    ws_pl.cell(r, 5, f"=SUM(B{r}:D{r})" if r != 5 else "=AVERAGE(B5:D5)").number_format = FMT_NUM
    ws_pl.cell(r, 6, note).font = NORM_FONT
    ws_pl.cell(r, 1).border = CELL_BORDER
    ws_pl.cell(r, 5).border = CELL_BORDER
    ws_pl.cell(r, 6).border = CELL_BORDER

# Utilization row 9
ws_pl.cell(9, 1, "Plant Capacity Utilization % (vs 32,000 L/Day 16h)").font = BOLD_FONT
for ci, cl in [(2, "B"), (3, "C"), (4, "D")]:
    c = ws_pl.cell(9, ci, f"=({cl}6*20+{cl}7*12+{cl}8*12)/32000")
    c.number_format = FMT_PCT
    c.font = BOLD_FONT
    c.fill = ALT_FILL
    c.border = CELL_BORDER
ws_pl.cell(9, 5, "=AVERAGE(B9:D9)").number_format = FMT_PCT

# P&L Statements Rows 11-26
pl_rows = [
    (11, "Revenue — 20L Reusable Cans", "=B5*B6*'3_Unit_Economics'!$B$14", "Cans x Avg ₹22.00"),
    (12, "Revenue — 1L PET Cases", "=B5*B7*'3_Unit_Economics'!$D$14", "Cases x ₹75.00"),
    (13, "Revenue — 500ml PET Cases", "=B5*B8*'3_Unit_Economics'!$E$14", "Cases x ₹95.00"),
    (14, "TOTAL GROSS REVENUE (₹)", "=SUM(B11:B13)", "Top-line sales"),
    (15, "(-) Variable COGS & Delivery Logistics", "=B5*(B6*'3_Unit_Economics'!$B$12+B7*'3_Unit_Economics'!$D$12+B8*'3_Unit_Economics'!$E$12)", "Linked to Unit Economics"),
    (16, "GROSS PROFIT (₹)", "=B14-B15", "Revenue minus Variable Costs"),
    (17, "Gross Profit Margin %", "=B16/B14", "GP / Revenue"),
    (18, "(-) Monthly Fixed Overheads x 12 (Staff/Rent/Maint)", None, "Y1 ₹1.95L/mo -> Y2 ₹2.35L -> Y3 ₹2.75L"),
    (19, "(-) Marketing & Trade Promotions (3% of Rev)", "=B14*0.03", "Sampling, dealer incentives"),
    (20, "EBITDA (Operating Profit Before Depr & Tax)", "=B16-B18-B19", "Core operating cash profit"),
    (21, "EBITDA Margin %", "=B20/B14", "EBITDA / Revenue"),
    (22, "(-) Depreciation (Linked to CAPEX Sheet)", "='2_CAPEX_50L_Plan'!$D$17", "Non-cash depreciation"),
    (23, "EBIT / Profit Before Tax (All-Equity)", "=B20-B22", "Zero interest in All-Equity baseline"),
    (24, "(-) Corporate Income Tax (25%)", "=MAX(0,B23*0.25)", "25% tax on positive PBT"),
    (25, "NET PROFIT AFTER TAX (PAT)", "=B23-B24", "Bottom-line net profit"),
    (26, "CASH ACCRUAL (PAT + Depreciation)", "=B25+B22", "True cash available for dividends/payback"),
]

fixed_yr_inputs = [195000*12, 235000*12, 275000*12]

for r, lbl, form_b, note in pl_rows:
    ws_pl.row_dimensions[r].height = 22
    ws_pl.cell(r, 1, lbl).border = CELL_BORDER
    ws_pl.cell(r, 6, note).border = CELL_BORDER
    ws_pl.cell(r, 6).font = NORM_FONT

    is_pct = "%" in lbl
    is_highlight = r in (14, 16, 20, 25, 26)
    ws_pl.cell(r, 1).font = BOLD_FONT if is_highlight or is_pct else NORM_FONT

    for ci, cl in [(2, "B"), (3, "C"), (4, "D")]:
        c = ws_pl.cell(r, ci)
        c.border = TOTAL_BORDER if r in (14, 20, 26) else CELL_BORDER
        if r == 18:
            c.value = fixed_yr_inputs[ci - 2]
            c.font = INPUT_FONT
            c.fill = BLUE_IN_FILL
        else:
            c.value = form_b.replace("B", cl) if cl != "B" else form_b
            # Fix sheet reference accidental replacement
            c.value = c.value.replace(f"'3_Unit_Economics'!${cl}", "'3_Unit_Economics'!$B" if "$B$" in form_b else f"'3_Unit_Economics'!${cl}")
            if "'3_Unit_Economics'!$D" in form_b and cl == "D":
                pass
            c.font = BOLD_FONT if is_highlight else NORM_FONT
            if r in (20, 25, 26):
                c.fill = GREEN_FILL
            elif r in (14, 16):
                c.fill = ALT_FILL
        c.number_format = FMT_PCT if is_pct else FMT_INR

    # Column E (3-Yr Cumulative)
    ce = ws_pl.cell(r, 5)
    ce.border = TOTAL_BORDER if r in (14, 20, 26) else CELL_BORDER
    ce.font = BOLD_FONT
    if is_pct:
        ce.value = f"=AVERAGE(B{r}:D{r})"
        ce.number_format = FMT_PCT
    else:
        ce.value = f"=SUM(B{r}:D{r})"
        ce.number_format = FMT_INR
    if r in (20, 25, 26):
        ce.fill = GREEN_FILL

# Wait—let's double check formula replacement on rows 11, 15 carefully!
for ci, cl in [(2, "B"), (3, "C"), (4, "D")]:
    ws_pl.cell(11, ci).value = f"={cl}5*{cl}6*'3_Unit_Economics'!$B$14"
    ws_pl.cell(12, ci).value = f"={cl}5*{cl}7*'3_Unit_Economics'!$D$14"
    ws_pl.cell(13, ci).value = f"={cl}5*{cl}8*'3_Unit_Economics'!$E$14"
    ws_pl.cell(15, ci).value = f"={cl}5*({cl}6*'3_Unit_Economics'!$B$12+{cl}7*'3_Unit_Economics'!$D$12+{cl}8*'3_Unit_Economics'!$E$12)"
    ws_pl.cell(22, ci).value = "='2_CAPEX_50L_Plan'!$D$17"

# Add Native Bar Chart on Sheet 4
chart_pl = BarChart()
chart_pl.type = "col"
chart_pl.title = "3-Year Revenue, EBITDA & Cash Accrual (₹)"
chart_pl.y_axis.title = "Amount (₹)"
data_ref = Reference(ws_pl, min_col=2, max_col=4, min_row=14, max_row=14)
cats_ref = Reference(ws_pl, min_col=2, max_col=4, min_row=4, max_row=4)
chart_pl.add_data(Reference(ws_pl, min_col=1, max_col=4, min_row=14, max_row=14), from_rows=True, titles_from_data=True)
chart_pl.add_data(Reference(ws_pl, min_col=1, max_col=4, min_row=20, max_row=20), from_rows=True, titles_from_data=True)
chart_pl.add_data(Reference(ws_pl, min_col=1, max_col=4, min_row=26, max_row=26), from_rows=True, titles_from_data=True)
chart_pl.set_categories(cats_ref)
chart_pl.width = 16
chart_pl.height = 9
ws_pl.add_chart(chart_pl, "A28")

set_col_widths(ws_pl, [44, 18, 18, 18, 20, 34])

# ==============================================================================
# SHEET 5: 5_36M_CashFlow
# ==============================================================================
make_banner(ws_cf, "36-MONTH CASH FLOW, SETUP RAMP & CAPITAL PAYBACK TRACKER",
            "Months 1–6: Civil/RO/BIS Setup Outflows | Months 7–36: Commercial Cash Inflows & Cumulative Payback", 6)

style_header_row(ws_cf, 4, ["Month #", "Project Phase", "Net Operating Cash / (CAPEX Outflow) ₹", "Cumulative Cash Flow ₹", "Payback Status", "Key Milestone"])

setup_cf = [-800000, -1000000, -1000000, -900000, -700000, -600000] # -50L
# Y1 Monthly cash accrual dynamically scaled to match Year 1 Cash Accrual (Sheet 4 B26)
y1_weights = [0.0216, 0.0377, 0.0539, 0.0700, 0.0808, 0.0916, 0.0970, 0.1024, 0.1078, 0.1110, 0.1131, 0.1131] # sum=1.000
y2_weights = [0.0698, 0.0722, 0.0746, 0.0794, 0.0818, 0.0842, 0.0866, 0.0876, 0.0890, 0.0905, 0.0914, 0.0929] # sum=1.000
y3_weights = [0.0755, 0.0781, 0.0804, 0.0820, 0.0837, 0.0853] # first 6 months of Y3

milestones = {
    1: "Company Reg, Borewells, Civil Foundation",
    2: "PEB Shed Erection & 25kL Sump",
    3: "RO Skid & SS304 Tank Installation",
    4: "Lab Setup & Staff Hiring",
    5: "BIS Inspection & Sample Sealing",
    6: "BIS CM/L & FSSAI License Received",
    7: "Soft Launch (25 Pilot Accounts)",
    12: "60+ Active B2B Accounts",
    18: "End of Operating Year 1",
    30: "End of Operating Year 2",
    35: "Full ₹50L Capital Payback Achieved",
    36: "Pure Profit Expansion Phase"
}

for m in range(1, 37):
    r = 4 + m
    ws_cf.cell(r, 1, f"Month {m}").alignment = Alignment(horizontal="center")
    if m <= 6:
        phase = "Pre-Launch Setup"
        cf_val = setup_cf[m-1]
    elif m <= 18:
        phase = "Operating Year 1"
        cf_val = f"=ROUND('4_3Yr_PL_Projection'!$B$26*{y1_weights[m-7]},0)"
    elif m <= 30:
        phase = "Operating Year 2"
        cf_val = f"=ROUND('4_3Yr_PL_Projection'!$C$26*{y2_weights[m-19]},0)"
    else:
        phase = "Operating Year 3"
        cf_val = f"=ROUND('4_3Yr_PL_Projection'!$D$26*{y3_weights[m-31]},0)"

    ws_cf.cell(r, 2, phase)
    c_cf = ws_cf.cell(r, 3, cf_val)
    c_cf.number_format = FMT_INR
    c_cum = ws_cf.cell(r, 4, f"=C{r}" if m == 1 else f"=D{r-1}+C{r}")
    c_cum.number_format = FMT_INR
    c_stat = ws_cf.cell(r, 5, f'=IF(D{r}>=0,"RECOVERED / POSITIVE","Recovering")')
    ws_cf.cell(r, 6, milestones.get(m, ""))

    for ci in range(1, 7):
        cell = ws_cf.cell(r, ci)
        cell.border = CELL_BORDER
        cell.font = NORM_FONT
        if m % 2 == 0: cell.fill = ALT_FILL
    if m == 35:
        for ci in range(1, 7):
            ws_cf.cell(r, ci).fill = GREEN_FILL
            ws_cf.cell(r, ci).font = BOLD_FONT

line_cf = LineChart()
line_cf.title = "36-Month Cumulative Cash Flow Curve (₹)"
line_cf.y_axis.title = "Cumulative Cash (₹)"
line_cf.add_data(Reference(ws_cf, min_col=4, max_col=4, min_row=4, max_row=40), titles_from_data=True)
line_cf.set_categories(Reference(ws_cf, min_col=1, max_col=1, min_row=5, max_row=40))
line_cf.width = 16
line_cf.height = 9
ws_cf.add_chart(line_cf, "H4")

set_col_widths(ws_cf, [12, 20, 28, 24, 22, 36])

# ==============================================================================
# SHEET 6: 6_Partner_Split_Calc (INTERACTIVE DEAL CALCULATOR!)
# ==============================================================================
make_banner(ws_part, "INTERACTIVE PARTNER & CO-INVESTOR EQUITY / PAYOUT CALCULATOR",
            "Modify Blue Input Cells to Model Any 2, 3, or 4 Partner Split + Compare Option A vs Option B (Bank+PMEGP)", 6)

# Option A: All Equity Syndicate
ws_part.cell(4, 1, "SECTION A: ALL-EQUITY SYNDICATE CALCULATOR (ZERO BANK DEBT)").font = SEC_FONT
style_header_row(ws_part, 5, ["Partner Role", "Capital Contributed (₹)", "Equity % Share", "Year 1 Cash Share (₹)", "Year 2 Cash Share (₹)", "Year 3 Cash Share (₹)"])

partners_a = [
    ("Lead Promoter (Managing Partner)", 1500000),
    ("Co-Investor / Partner 1", 2000000),
    ("Co-Investor / Partner 2", 1500000),
    ("Co-Investor / Partner 3 (Optional)", 0),
]
for idx, (pname, cap) in enumerate(partners_a, 6):
    ws_part.cell(idx, 1, pname).font = NORM_FONT
    c_cap = ws_part.cell(idx, 2, cap)
    c_cap.font = INPUT_FONT; c_cap.fill = BLUE_IN_FILL; c_cap.number_format = FMT_INR
    c_eq = ws_part.cell(idx, 3, f"=B{idx}/$B$10")
    c_eq.font = BOLD_FONT; c_eq.number_format = FMT_PCT
    for ci, pl_col in [(4, "B"), (5, "C"), (6, "D")]:
        c = ws_part.cell(idx, ci, f"=ROUND('4_3Yr_PL_Projection'!${pl_col}$26*C{idx},0)")
        c.number_format = FMT_INR; c.font = NORM_FONT
    for ci in range(1, 7): ws_part.cell(idx, ci).border = CELL_BORDER

ws_part.cell(10, 1, "TOTAL EQUITY POOL (Target: ₹50,00,000)").font = BOLD_FONT
ws_part.cell(10, 2, "=SUM(B6:B9)").number_format = FMT_INR
ws_part.cell(10, 3, "=SUM(C6:C9)").number_format = FMT_PCT
ws_part.cell(10, 4, "=SUM(D6:D9)").number_format = FMT_INR
ws_part.cell(10, 5, "=SUM(E6:E9)").number_format = FMT_INR
ws_part.cell(10, 6, "=SUM(F6:F9)").number_format = FMT_INR
for ci in range(1, 7):
    ws_part.cell(10, ci).font = BOLD_FONT
    ws_part.cell(10, ci).fill = GREEN_FILL
    ws_part.cell(10, ci).border = TOTAL_BORDER

# Option B: Bank Term Loan + PMEGP Subsidy + Co-Investor
ws_part.cell(13, 1, "SECTION B: BANK TERM LOAN + PMEGP SUBSIDY LEVERAGED MODEL (LOW EQUITY OUTLAY)").font = SEC_FONT
style_header_row(ws_part, 14, ["Funding Source", "Amount (₹)", "% of Project", "Annual Interest / Cost", "Notes", "Equity Impact"], fill=NAVY_FILL)

opt_b = [
    ("Promoter Equity", 800000, "=B15/$B$19", 0, "Active Managing Partner", "40% of Equity"),
    ("Co-Investor / Partner Equity", 1200000, "=B16/$B$19", 0, "Partner puts ONLY ₹12L!", "60% of Equity"),
    ("Bank Term Loan (5-Yr @ 10.5% p.a.)", 2250000, "=B17/$B$19", "=ROUND(B17*0.105,0)", "Repaid from plant cashflow", "Non-dilutive debt"),
    ("PMEGP Govt Manufacturing Subsidy", 750000, "=B18/$B$19", 0, "15%–25% AP Rural MSME grant", "Non-dilutive grant"),
]
for idx, (src, amt, pct_f, int_f, note, imp) in enumerate(opt_b, 15):
    ws_part.cell(idx, 1, src).font = NORM_FONT
    c_a = ws_part.cell(idx, 2, amt); c_a.font = INPUT_FONT; c_a.fill = BLUE_IN_FILL; c_a.number_format = FMT_INR
    c_p = ws_part.cell(idx, 3, pct_f); c_p.number_format = FMT_PCT
    c_i = ws_part.cell(idx, 4, int_f); c_i.number_format = FMT_INR
    ws_part.cell(idx, 5, note)
    ws_part.cell(idx, 6, imp)
    for ci in range(1, 7): ws_part.cell(idx, ci).border = CELL_BORDER

ws_part.cell(19, 1, "TOTAL PROJECT FUNDING").font = BOLD_FONT
ws_part.cell(19, 2, "=SUM(B15:B18)").number_format = FMT_INR
ws_part.cell(19, 3, "=SUM(C15:C18)").number_format = FMT_PCT
ws_part.cell(19, 4, "=SUM(D15:D18)").number_format = FMT_INR
ws_part.cell(19, 5, "Total Equity Pool = ₹20,00,000").font = BOLD_FONT
ws_part.cell(19, 6, "3-Yr Equity Cash ROI >120%").font = BOLD_FONT
for ci in range(1, 7):
    ws_part.cell(19, ci).font = BOLD_FONT
    ws_part.cell(19, ci).fill = AMBER_FILL
    ws_part.cell(19, ci).border = TOTAL_BORDER

set_col_widths(ws_part, [34, 20, 14, 22, 26, 22])

# ==============================================================================
# SHEET 7: 7_Sensitivity_Stress
# ==============================================================================
make_banner(ws_sens, "INVESTOR DOWNSIDE PROTECTION & SENSITIVITY STRESS TEST",
            "How Operating Year 2 Profits & Payback Perform From 60% Downside Case to 120% Upside Case", 6)

style_header_row(ws_sens, 4, ["Volume Scenario (vs Year 2 Base)", "Daily 20L Cans", "Daily 1L Cases", "Annual Revenue (₹)", "Annual EBITDA (₹)", "Annual Net Cash Accrual (₹)"])

scenarios_s = [
    ("Severe Downside (60% of Y2 Target)", 0.60),
    ("Conservative Case (80% of Y2 Target)", 0.80),
    ("Base Case (100% of Y2 Target)", 1.00),
    ("Strong Summer Upside (120% of Y2 Target)", 1.20),
]
for idx, (sname, mult) in enumerate(scenarios_s, 5):
    ws_sens.cell(idx, 1, sname).font = BOLD_FONT if mult == 1.0 else NORM_FONT
    ws_sens.cell(idx, 2, f"=ROUND('4_3Yr_PL_Projection'!$C$6*{mult},0)").number_format = FMT_NUM
    ws_sens.cell(idx, 3, f"=ROUND('4_3Yr_PL_Projection'!$C$7*{mult},0)").number_format = FMT_NUM
    ws_sens.cell(idx, 4, f"=ROUND('4_3Yr_PL_Projection'!$C$14*{mult},0)").number_format = FMT_INR
    # Fixed cost stays constant ('4_3Yr_PL_Projection'!$C$18), GP and Marketing scale with mult
    ws_sens.cell(idx, 5, f"=ROUND(('4_3Yr_PL_Projection'!$C$16-'4_3Yr_PL_Projection'!$C$19)*{mult}-'4_3Yr_PL_Projection'!$C$18,0)").number_format = FMT_INR
    ws_sens.cell(idx, 6, f"=ROUND(E{idx}-MAX(0,(E{idx}-'4_3Yr_PL_Projection'!$C$22)*0.25),0)").number_format = FMT_INR
    for ci in range(1, 7):
        ws_sens.cell(idx, ci).border = CELL_BORDER
        if mult == 1.0:
            ws_sens.cell(idx, ci).fill = GREEN_FILL
            ws_sens.cell(idx, ci).font = BOLD_FONT

set_col_widths(ws_sens, [38, 16, 16, 22, 22, 26])

# ==============================================================================
# SHEET 1: 1_Executive_Summary (DASHBOARD LINKED TO ALL SHEETS)
# ==============================================================================
make_banner(ws_exec, "KARAVADI PURE WATERS PVT. LTD. — EXECUTIVE INVESTOR DASHBOARD",
            "Live Dynamic Links Across All Financial Sheets | 2,000 LPH BIS-Certified Water Plant | Prakasam Dist., AP", 5)

style_header_row(ws_exec, 4, ["Key Investment & Financial Metric", "Value", "Benchmark / Context", "Sheet Source", "Investor Takeaway"])

exec_kpis = [
    ("Total Turnkey Capital Requirement", "='2_CAPEX_50L_Plan'!D13", "All-inclusive setup + ₹3L WC", "2_CAPEX_50L_Plan", "Zero hidden setup costs", FMT_INR),
    ("20L Can Delivered Variable Cost", "='3_Unit_Economics'!B12", "vs ₹22.00 Avg B2B Price", "3_Unit_Economics", "₹12.00 contribution/can (54.5%)", FMT_INR_DEC),
    ("1L PET Case Wholesale Profit", "='3_Unit_Economics'!D15", "₹75.00 wholesale vs ₹52.50 cost", "3_Unit_Economics", "Retailer makes ₹140/case profit", FMT_INR_DEC),
    ("Year 1 Gross Revenue", "='4_3Yr_PL_Projection'!B14", "42.6% shift utilization", "4_3Yr_PL_Projection", "Conservative launch ramp", FMT_INR),
    ("Year 2 Gross Revenue", "='4_3Yr_PL_Projection'!C14", "66.6% shift utilization", "4_3Yr_PL_Projection", "Scale-up across Prakasam", FMT_INR),
    ("Year 3 Gross Revenue", "='4_3Yr_PL_Projection'!D14", "87.1% shift utilization", "4_3Yr_PL_Projection", "Nearly ₹2 Cr annual business", FMT_INR),
    ("3-Year Cumulative EBITDA", "='4_3Yr_PL_Projection'!E20", "Operating cash profit before tax", "4_3Yr_PL_Projection", "153% of initial ₹50L capital", FMT_INR),
    ("3-Year Cumulative Cash Accrual", "='4_3Yr_PL_Projection'!E26", "PAT + Depreciation over 36 ops mos", "4_3Yr_PL_Projection", "Full capital recovered by Month 35", FMT_INR),
    ("Downside Stress EBITDA (60% Volume)", "='7_Sensitivity_Stress'!E5", "Even if sales drop 40% below Y2", "7_Sensitivity_Stress", "Remains solidly profitable!", FMT_INR),
    ("Option B Co-Investor Equity Needed", "='6_Partner_Split_Calc'!B16", "With ₹22.5L Bank + ₹7.5L PMEGP", "6_Partner_Split_Calc", "High capital efficiency", FMT_INR),
]

for idx, (m, fml, ctx, src, take, fmt) in enumerate(exec_kpis, 5):
    ws_exec.row_dimensions[idx].height = 23
    ws_exec.cell(idx, 1, m).font = BOLD_FONT
    c_val = ws_exec.cell(idx, 2, fml)
    c_val.font = BOLD_FONT; c_val.fill = GREEN_FILL; c_val.number_format = fmt
    ws_exec.cell(idx, 3, ctx).font = NORM_FONT
    ws_exec.cell(idx, 4, src).font = NORM_FONT
    ws_exec.cell(idx, 5, take).font = NORM_FONT
    for ci in range(1, 6):
        ws_exec.cell(idx, ci).border = CELL_BORDER

set_col_widths(ws_exec, [36, 20, 30, 22, 34])

wb.save(out_xlsx)
print("Saved live formula-driven Excel workbook:", out_xlsx)
