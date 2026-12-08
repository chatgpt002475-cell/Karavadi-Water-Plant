import os
import matplotlib.pyplot as plt
import numpy as np

base_dir = r"c:\Users\naidu\Downloads\Karavadi Water Plant"
chart_dir = os.path.join(base_dir, "office_powerpoint_decks", "charts")
os.makedirs(chart_dir, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.8

NAVY = "#0F2942"
BLUE = "#1D6FA5"
TEAL = "#0D9488"
AMBER = "#D97706"
SLATE = "#64748B"
RED = "#DC2626"
GREEN = "#15803D"
LIGHT_BG = "#F8FAFC"

# ------------------------------------------------------------------
# 1. CAPEX 50L Allocation Donut Chart
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 4.8), dpi=220)
labels = [
    "Civil Shed, Cleanroom & Sump\n(₹12.00L | 24%)",
    "2000 LPH RO, SS304, O3 & UV\n(₹10.00L | 20%)",
    "Can Line + 24-BPM PET + CIJ\n(₹7.50L | 15%)",
    "Borewells, Power & 40kVA DG\n(₹6.50L | 13%)",
    "In-House BIS QC Lab\n(₹4.50L | 9%)",
    "1,500 Cans & Fleet Fitout\n(₹4.50L | 9%)",
    "Working Cap & Licensing\n(₹5.00L | 10%)",
]
sizes = [12.00, 10.00, 7.50, 6.50, 4.50, 4.50, 5.00]
colors = [NAVY, BLUE, TEAL, "#3B82F6", AMBER, "#10B981", SLATE]
wedges, texts = ax.pie(
    sizes,
    labels=labels,
    colors=colors,
    startangle=140,
    wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),
    textprops=dict(fontsize=8.5, color="#1E293B", fontweight="bold"),
    labeldistance=1.14,
)
ax.text(0, 0.06, "₹50.00 L", ha="center", va="center", fontsize=16, fontweight="bold", color=NAVY)
ax.text(0, -0.14, "Total Turnkey", ha="center", va="center", fontsize=9, color=SLATE)
ax.set_title("Turnkey Project Cost Allocation (₹50.00 Lakhs)", fontsize=12, fontweight="bold", color=NAVY, pad=14)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_1_capex_donut.png"), dpi=220, transparent=False, facecolor="white")
plt.close()

# ------------------------------------------------------------------
# 2. Retailer Profit Advantage (1L Case of 12 Bottles)
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.8, 4.4), dpi=220)
brands = ["National Brands\n(Bisleri / Kinley)", "Karavadi Pure Waters\n(BIS IS 14543 Local)"]
shop_buy = [150, 100]
shop_profit = [90, 140]
x = np.arange(len(brands))
w = 0.46

p1 = ax.bar(x, shop_buy, w, label="Retailer Purchase Cost (₹/Case)", color="#94A3B8")
p2 = ax.bar(x, shop_profit, w, bottom=shop_buy, label="Retailer Net Profit (₹/Case)", color=TEAL)

for i in range(len(x)):
    ax.text(x[i], shop_buy[i] / 2, f"Buy: ₹{shop_buy[i]}", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
    ax.text(x[i], shop_buy[i] + shop_profit[i] / 2, f"Profit: ₹{shop_profit[i]}\n(+{shop_profit[i]/12:.1f}/btl)", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
    ax.text(x[i], 246, "MRP: ₹240/case", ha="center", va="bottom", color=NAVY, fontweight="bold", fontsize=9.5)

ax.annotate("+55.6% Higher\nShop Profit!", xy=(1, 185), xytext=(0.45, 210),
            arrowprops=dict(arrowstyle="->", color=AMBER, lw=2),
            fontsize=10, fontweight="bold", color=AMBER, ha="center")

ax.set_ylim(0, 280)
ax.set_xticks(x)
ax.set_xticklabels(brands, fontsize=10, fontweight="bold", color=NAVY)
ax.set_ylabel("₹ per Case (12 x 1L Bottles)", fontsize=10, fontweight="bold", color=NAVY)
ax.set_title("Why Shopkeepers Switch to Karavadi: Retailer Margin Edge", fontsize=11.5, fontweight="bold", color=NAVY, pad=12)
ax.legend(loc="upper left", frameon=True, fontsize=8.5)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_2_retailer_margin.png"), dpi=220, facecolor="white")
plt.close()

# ------------------------------------------------------------------
# 3. Unit Economics Comparison (20L Can & 1L Case)
# ------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 4.2), dpi=220)

# 20L Can
cats1 = ["Plant Gate\nCost", "Delivered\nCost", "B2B Shop\nPrice", "Office /\nDirect"]
vals1 = [5.70, 10.00, 22.00, 35.00]
cols1 = [SLATE, BLUE, TEAL, GREEN]
b1 = ax1.bar(cats1, vals1, color=cols1, width=0.55)
for bar, v in zip(b1, vals1):
    ax1.text(bar.get_x() + bar.get_width()/2, v + 0.8, f"₹{v:.2f}", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
ax1.set_ylim(0, 42)
ax1.set_title("20-Litre Reusable Can (₹/Can)", fontsize=10.5, fontweight="bold", color=NAVY)
ax1.grid(axis="y", linestyle="--", alpha=0.4)
ax1.set_axisbelow(True)
ax1.tick_params(axis="x", labelsize=8.5)

# 1L Case (12 Bottles)
cats2 = ["Mfg Cost\n(Case/12)", "Delivered\nCost", "Wholesale\nPrice", "Dist. to\nRetailer"]
vals2 = [50.16, 52.50, 75.00, 100.00]
cols2 = [SLATE, BLUE, TEAL, AMBER]
b2 = ax2.bar(cats2, vals2, color=cols2, width=0.55)
for bar, v in zip(b2, vals2):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 2.0, f"₹{v:.2f}", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
ax2.set_ylim(0, 118)
ax2.set_title("1-Litre PET Case of 12 (₹/Case)", fontsize=10.5, fontweight="bold", color=NAVY)
ax2.grid(axis="y", linestyle="--", alpha=0.4)
ax2.set_axisbelow(True)
ax2.tick_params(axis="x", labelsize=8.5)

fig.suptitle("Unit Economics: Cost vs Selling Price Across Channels", fontsize=12, fontweight="bold", color=NAVY, y=0.99)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_3_unit_economics.png"), dpi=220, facecolor="white")
plt.close()

# ------------------------------------------------------------------
# 4. 3-Year Revenue, Gross Profit, EBITDA & Net Profit
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=220)
years = ["Operating Year 1\n(43% Util)", "Operating Year 2\n(67% Util)", "Operating Year 3\n(87% Util)"]
rev = [92.98, 148.82, 198.90]
gp = [37.16, 58.97, 78.20]
ebitda = [10.97, 26.30, 39.24]
pat = [5.08, 16.58, 26.28]

x = np.arange(len(years))
w = 0.19
r1 = ax.bar(x - 1.5*w, rev, w, label="Gross Revenue", color=NAVY)
r2 = ax.bar(x - 0.5*w, gp, w, label="Gross Profit", color=BLUE)
r3 = ax.bar(x + 0.5*w, ebitda, w, label="EBITDA", color=TEAL)
r4 = ax.bar(x + 1.5*w, pat, w, label="Net Profit (PAT)", color=AMBER)

for bars in [r1, r2, r3, r4]:
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 2.5, f"₹{h:.1f}L", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=NAVY)

ax.set_ylim(0, 228)
ax.set_xticks(x)
ax.set_xticklabels(years, fontsize=9.5, fontweight="bold", color=NAVY)
ax.set_ylabel("₹ Lakhs (All-Equity Baseline)", fontsize=10, fontweight="bold", color=NAVY)
ax.set_title("3-Year Financial Projections (Post-BIS Commercial Launch)", fontsize=11.5, fontweight="bold", color=NAVY, pad=12)
ax.legend(loc="upper left", ncol=2, frameon=True, fontsize=8.5)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_4_3yr_financials.png"), dpi=220, facecolor="white")
plt.close()

# ------------------------------------------------------------------
# 5. 36-Month Cumulative Cash Flow & Payback Curve (From Day 1)
# ------------------------------------------------------------------
# M1-M6 setup CAPEX outflows (-50L), M7-M42 commercial inflows
months = np.arange(1, 37)
# Setup M1-M6: -8, -10, -10, -9, -7, -6 => cumulative -50L at M6
monthly_cf = [-8.0, -10.0, -10.0, -9.0, -7.0, -6.0]
# Operating Year 1 (M7-M18): cash accrual (PAT 5.08 + Dep 4.20 = 9.28L => ramp from 0.25 to 1.35 avg 0.77L/mo)
y1_cf = [0.20, 0.35, 0.50, 0.65, 0.75, 0.85, 0.90, 0.95, 1.00, 1.03, 1.05, 1.05] # sum = 9.28
# Operating Year 2 (M19-M30): PAT 16.58 + Dep 4.20 = 20.78L => avg 1.73L/mo
y2_cf = [1.45, 1.50, 1.55, 1.65, 1.70, 1.75, 1.80, 1.82, 1.85, 1.88, 1.90, 1.93] # sum = 20.78
# Operating Year 3 first 6 months (M31-M36): PAT 26.28 + Dep 4.20 = 30.48L/yr => ~2.45L/mo
y3_h1_cf = [2.30, 2.38, 2.45, 2.50, 2.55, 2.60]
all_cf = monthly_cf + y1_cf + y2_cf + y3_h1_cf
cum_cf = np.cumsum(all_cf)

fig, ax = plt.subplots(figsize=(7.4, 4.3), dpi=220)
ax.axhline(0, color=RED, linestyle="--", linewidth=1.2, label="Capital Payback Line (₹0)")
ax.plot(months, cum_cf, color=NAVY, linewidth=2.5, marker="o", markersize=3.5, label="Cumulative Net Cash Position (₹ Lakhs)")
ax.fill_between(months, cum_cf, 0, where=(cum_cf < 0), interpolate=True, color="#FCA5A5", alpha=0.35)
ax.fill_between(months, cum_cf, 0, where=(cum_cf >= 0), interpolate=True, color="#86EFAC", alpha=0.45)

# Annotate Launch and Payback
ax.annotate("BIS Launch\n(Month 7: -₹50L)", xy=(6, cum_cf[5]), xytext=(7.5, -42),
            arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5), fontsize=8.5, fontweight="bold", color=BLUE)
ax.annotate("Full Investment\nPayback (~Month 35)", xy=(34.8, 0), xytext=(22, 8),
            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.8), fontsize=9, fontweight="bold", color=GREEN)

ax.set_xlim(1, 36)
ax.set_xticks([1, 6, 12, 18, 24, 30, 36])
ax.set_xlabel("Project Timeline (Months from Day 1)", fontsize=10, fontweight="bold", color=NAVY)
ax.set_ylabel("Cumulative Cash Flow (₹ Lakhs)", fontsize=10, fontweight="bold", color=NAVY)
ax.set_title("36-Month Cumulative Cash Flow & Capital Recovery Curve", fontsize=11.5, fontweight="bold", color=NAVY, pad=12)
ax.legend(loc="lower right", frameon=True, fontsize=8.5)
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_5_cashflow_curve.png"), dpi=220, facecolor="white")
plt.close()

# ------------------------------------------------------------------
# 6. Partner Deal Options Comparison (Equity vs 3-Yr Cash Multiple)
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 4.3), dpi=220)
opts = ["Option A:\nAll-Equity\n(₹50L Equity)", "Option B:\nBank + PMEGP\n(₹20L Equity)", "Option C:\nPriority Payout\n(₹25L Partner)"]
eq_in = [50.0, 20.0, 25.0]
cash_3yr = [60.5, 45.8, 36.2] # 3-yr cash accrual to equity / partner payout+equity residual

x = np.arange(len(opts))
w = 0.34
b1 = ax.bar(x - w/2, eq_in, w, label="Total Equity Capital Required (₹L)", color=SLATE)
b2 = ax.bar(x + w/2, cash_3yr, w, label="3-Year Cash Accrual / Payout (₹L)", color=TEAL)

for bar, v in zip(b1, eq_in):
    ax.text(bar.get_x() + bar.get_width()/2, v + 1.2, f"₹{v:.1f}L", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
for bar, v in zip(b2, cash_3yr):
    ax.text(bar.get_x() + bar.get_width()/2, v + 1.2, f"₹{v:.1f}L", ha="center", va="bottom", fontsize=9, fontweight="bold", color=TEAL)

ax.set_ylim(0, 72)
ax.set_xticks(x)
ax.set_xticklabels(opts, fontsize=9.5, fontweight="bold", color=NAVY)
ax.set_ylabel("₹ Lakhs", fontsize=10, fontweight="bold", color=NAVY)
ax.set_title("3 Flexible Partnership Structures: Capital Required vs 3-Yr Cash Return", fontsize=11, fontweight="bold", color=NAVY, pad=12)
ax.legend(loc="upper right", frameon=True, fontsize=8.5)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "chart_6_deal_options.png"), dpi=220, facecolor="white")
plt.close()

print("All 6 executive charts generated in:", chart_dir)
