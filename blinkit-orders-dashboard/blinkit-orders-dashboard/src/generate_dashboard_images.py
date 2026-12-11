"""Re-draws the 4 charts of the Excel 'DASHBOARD' sheet (same data, same slicer
state = payment_method: UPI + Wallet, Year: 2023 + 2024) in the dashboard's
yellow / green colour theme.

Usage:  python src/generate_dashboard_images.py
Writes: images/dashboard.png and images/chart_*.png
Also prints headline numbers for the full (unfiltered) dataset.
"""
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"; OUT.mkdir(exist_ok=True)
BG, HEAD, PANEL, GREEN, GREEN2 = "#DFD82E", "#F9CD46", "#FFFF00", "#275317", "#4EA72E"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
plt.rcParams.update({"font.family": "DejaVu Sans"})

raw = pd.read_excel(ROOT / "data" / "blinkit_orders_dashboard.xlsx", sheet_name="blinkit_orders", usecols="A:L")
raw = raw[raw["order_id"].astype(str) != "Total"].dropna(subset=["order_total"])   # drop the trailing "Total" row
df = raw[raw["payment_method"].isin(["UPI", "Wallet"])]          # slicer state saved in the workbook

monthly = df.groupby("month name").agg(sales=("order_total", "sum"), orders=("order_id", "count")).reindex(MONTHS)
status = df.groupby("delivery_status")["order_total"].sum().reindex(["On Time", "Slightly Delayed", "Significantly Delayed"])
pay = df.groupby("payment_method")["order_total"].sum()
k = lambda v, _: f"{v/1e3:,.0f}K"


def base(ax, title):
    ax.set_facecolor(PANEL); ax.set_title(title, fontweight="bold", fontsize=12, pad=10)
    for s in ("top", "right"): ax.spines[s].set_visible(False)


def c_combo(ax):
    base(ax, "MONTHLY ORDER SALES VS ORDERS COUNT")
    x = range(12)
    ax.bar(x, monthly.sales, color=GREEN, width=.6, label="Sales")
    ax.yaxis.set_major_formatter(FuncFormatter(k)); ax.set_xticks(list(x)); ax.set_xticklabels([m[:3] for m in MONTHS])
    a2 = ax.twinx(); a2.plot(x, monthly.orders, color="#C00000", marker="o", lw=2, label="Orders")
    for i, v in enumerate(monthly.orders): a2.annotate(int(v), (i, v), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=7)
    a2.set_ylim(0, 350); a2.spines["top"].set_visible(False)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = a2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, loc="upper left", fontsize=8)


def c_status(ax):
    base(ax, "DELIVERY STATUS VS VALUE")
    ax.barh([i.replace(" ", "\n") for i in status.index[::-1]], status.values[::-1], color=GREEN, height=.55)
    for i, v in enumerate(status.values[::-1]): ax.text(v, i, f" {v/1e6:,.2f}M", va="center", fontsize=9)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:.0f}M")); ax.set_xlim(0, status.max() * 1.2)


def c_line(ax):
    base(ax, "MONTHLY REVENUE")
    ax.plot(range(12), monthly.sales, color=GREEN, marker="o", lw=2.5)
    for i, v in enumerate(monthly.sales): ax.annotate(f"{v/1e3:,.0f}K", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(range(12)); ax.set_xticklabels([m[:3] for m in MONTHS]); ax.yaxis.set_major_formatter(FuncFormatter(k))
    ax.set_ylim(0, monthly.sales.max() * 1.2)


def c_pie(ax):
    ax.set_facecolor(PANEL); ax.set_title("PAYMENT METHOD CONTRIBUTION %", fontweight="bold", fontsize=12)
    w, _, t = ax.pie(pay, autopct="%1.1f%%", startangle=90, colors=[GREEN, GREEN2], textprops={"color": "white", "fontweight": "bold"})
    ax.legend(w, pay.index, loc="center left", bbox_to_anchor=(1, .5), frameon=False)


charts = {"chart_1_monthly_sales_vs_orders": c_combo, "chart_2_delivery_status_vs_value": c_status,
          "chart_3_monthly_revenue": c_line, "chart_4_payment_method_contribution": c_pie}
for name, fn in charts.items():
    fig, ax = plt.subplots(figsize=(7.5, 4.2), facecolor=PANEL); fn(ax); fig.tight_layout()
    fig.savefig(OUT / f"{name}.png", dpi=140, facecolor=PANEL); plt.close(fig)

fig = plt.figure(figsize=(18, 9), facecolor=BG)
hd = fig.add_axes([0, .88, .2, .12]); hd.imshow(mpimg.imread(ROOT / "assets" / "blinkit_logo.jpg")); hd.axis("off")
fig.text(.23, .93, "Blinkit Orders Dashboard", fontsize=24, fontweight="bold", color=GREEN)
fig.text(.23, .895, "Slicers: payment_method = UPI + Wallet  |  Year = 2023 + 2024", fontsize=11, color=GREEN)
gs = fig.add_gridspec(2, 5, left=.04, right=.96, top=.83, bottom=.08, hspace=.4, wspace=1.1)
for sl, fn in [(gs[0, 0:3], c_combo), (gs[0, 3:5], c_status), (gs[1, 0:3], c_line), (gs[1, 3:5], c_pie)]:
    fn(fig.add_subplot(sl))
fig.savefig(OUT / "dashboard.png", dpi=110, facecolor=BG); plt.close(fig)

# ---- headline numbers (full dataset, all payment methods)
print("orders", len(raw), "| revenue", round(raw.order_total.sum()), "| AOV", round(raw.order_total.mean(), 1),
      "| customers", raw.customer_id.nunique(), "| stores", raw.store_id.nunique(), "| partners", raw.delivery_partner_id.nunique())
print((raw.delivery_status.value_counts(normalize=True) * 100).round(1).to_dict())
print((raw.groupby("payment_method").order_total.sum() / raw.order_total.sum() * 100).round(1).to_dict())
print(raw.groupby("payment_method").order_id.count().to_dict())
print("range", raw.order_date.min(), raw.order_date.max())
print("filtered: orders", len(df), "revenue", round(df.order_total.sum()))
m = raw.groupby("month name").order_total.sum().reindex(MONTHS); print(m.round(0).to_dict())
print("avg delay mins (delayed only):", ((raw.actual_delivery_time - raw.promised_delivery_time).dt.total_seconds() / 60).groupby(raw.delivery_status).mean().round(1).to_dict())
