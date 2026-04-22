"""
Company Analysis Dashboard
===========================
Top 10 companies from Companies_dataset.csv:
  1. Headquarters summary (console)
  2. Funnel Chart  - review count
  3. Bar Chart     - company age
  4. Line Chart    - rating
  5. Pie Chart     - employee size
"""

import re
import pandas as pd
import matplotlib
matplotlib.use("TkAgg")          # interactive window
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib.gridspec import GridSpec

# ─────────────────────────────────────────────
# 1.  LOAD & CLEAN DATA
# ─────────────────────────────────────────────
CSV_PATH = r"D:\Desktop\company's record\Companies_dataset.csv"
df = pd.read_csv(CSV_PATH)
df = df[["name", "ratings", "review_count", "years", "hq", "employees"]].copy()

def parse_reviews(s):
    s = str(s)
    m = re.search(r"[\d.]+", s)
    if not m:
        return 0
    num = float(m.group())
    if "k" in s.lower():
        num *= 1_000
    return int(num)

def parse_years(s):
    s = str(s)
    m = re.search(r"\d+", s)
    return int(m.group()) if m else np.nan

def parse_employees(s):
    s = str(s).lower()
    for key, val in EMP_ORDER.items():
        if key in s:
            return val
    return np.nan

def parse_hq(s):
    s = str(s)
    s = re.sub(r"\+\s*\d+\s*more", "", s)
    parts = s.split(",")
    return parts[0].strip().strip('"')

EMP_ORDER = {
    "11-50":      30,
    "51-200":     125,
    "201-500":    350,
    "501-1k":     750,
    "1k-5k":      3_000,
    "5k-10k":     7_500,
    "10k-50k":    30_000,
    "50k-1 lakh": 75_000,
    "1 lakh+":    150_000,
}

df["review_num"] = df["review_count"].apply(parse_reviews)
df["age"]        = df["years"].apply(parse_years)
df["rating"]     = pd.to_numeric(df["ratings"], errors="coerce")
df["emp_num"]    = df["employees"].apply(parse_employees)
df["hq_city"]    = df["hq"].apply(parse_hq)

top10 = df.dropna(subset=["review_num"]).nlargest(10, "review_num").reset_index(drop=True)
top10["short_name"] = top10["name"].str.slice(0, 14)

# ─────────────────────────────────────────────
# 2.  PRINT HEADQUARTERS
# ─────────────────────────────────────────────
print("=" * 60)
print("   TOP 10 COMPANIES - HEADQUARTERS")
print("=" * 60)
for i, row in top10.iterrows():
    print(f"  {i+1:>2}. {row['name']:<25}  HQ: {row['hq_city']}")
print("=" * 60)

# ─────────────────────────────────────────────
# 3.  THEME
# ─────────────────────────────────────────────
PALETTE = [
    "#6C63FF", "#FF6584", "#43D9AD", "#F7C948",
    "#FF8C42", "#3BCEAC", "#EF5DA8", "#0EAD69",
    "#F15152", "#4CC9F0"
]
BG     = "#0F0F1A"
PANEL  = "#16213E"
TEXT   = "#E0E0FF"
ACCENT = "#6C63FF"
GRID_C = "#2A2A4A"

plt.rcParams.update({
    "figure.facecolor":  BG,
    "axes.facecolor":    PANEL,
    "axes.edgecolor":    GRID_C,
    "axes.labelcolor":   TEXT,
    "xtick.color":       TEXT,
    "ytick.color":       TEXT,
    "text.color":        TEXT,
    "grid.color":        GRID_C,
    "grid.linestyle":    "--",
    "grid.linewidth":    0.6,
    "font.family":       "DejaVu Sans",
    "font.size":         10,
})

# ─────────────────────────────────────────────
# 4.  FIGURE  (4 rows × 2 cols, fixed heights)
# ─────────────────────────────────────────────
# Row heights:  title-row = 0 (suptitle only), funnel, bar+line, pie
fig = plt.figure(figsize=(20, 30), facecolor=BG)
fig.suptitle(
    "Company Analytics Dashboard  -  Top 10 Companies",
    fontsize=20, fontweight="bold", color=TEXT, y=0.995
)

gs = GridSpec(
    nrows=3, ncols=2,
    figure=fig,
    height_ratios=[1.1, 1.0, 1.2],   # funnel taller, pie tallest
    hspace=0.55,                       # generous vertical gap
    wspace=0.38,                       # horizontal gap between col 0/1
    top=0.975,
    bottom=0.03,
    left=0.10,                         # extra left margin for long names
    right=0.97,
)

ax_funnel = fig.add_subplot(gs[0, :])   # row 0 – full width
ax_bar    = fig.add_subplot(gs[1, 0])   # row 1 – left
ax_line   = fig.add_subplot(gs[1, 1])   # row 1 – right
ax_pie    = fig.add_subplot(gs[2, :])   # row 2 – full width

# ─────────────────────────────────────────────
# 5.  FUNNEL CHART
# ─────────────────────────────────────────────
funnel_df = top10.sort_values("review_num", ascending=False).reset_index(drop=True)
max_rev   = funnel_df["review_num"].iloc[0]
BAR_H     = 0.60
NAME_GAP  = 0.16   # fraction of x-axis reserved for name on the left
VAL_GAP   = 0.03   # gap between bar end and value text

# x-axis: 0 → 1+NAME_GAP  (names sit in [0, NAME_GAP], bars in [NAME_GAP, 1+NAME_GAP])
for idx, row in funnel_df.iterrows():
    frac  = row["review_num"] / max_rev        # 0-1
    left  = NAME_GAP + (1 - frac) / 2         # centre-align bars
    color = PALETTE[idx % len(PALETTE)]

    ax_funnel.barh(
        -idx, frac, left=left,
        height=BAR_H, color=color, alpha=0.88,
        edgecolor="white", linewidth=0.4
    )

    # Company name – inside the reserved name zone
    ax_funnel.text(
        NAME_GAP - 0.01, -idx,
        row["short_name"],
        va="center", ha="right",
        fontsize=9.5, fontweight="bold", color=TEXT
    )

    # Review count – just right of bar
    ax_funnel.text(
        left + frac + VAL_GAP, -idx,
        f"{row['review_num']:,}",
        va="center", ha="left",
        fontsize=9, color=color, fontweight="bold"
    )

ax_funnel.set_xlim(0, 1 + NAME_GAP + 0.14)   # room for value labels
ax_funnel.set_ylim(-len(funnel_df) + 0.3, 0.65)
ax_funnel.axis("off")
ax_funnel.set_title(
    "Funnel Chart  -  Companies by Review Count",
    fontsize=13, fontweight="bold", color=TEXT, pad=10, loc="left", x=0.0
)

# ─────────────────────────────────────────────
# 6.  BAR CHART  (company age)
# ─────────────────────────────────────────────
bar_df = top10.dropna(subset=["age"]).sort_values("age", ascending=True).reset_index(drop=True)
colors_bar = [PALETTE[i % len(PALETTE)] for i in range(len(bar_df))]

bars = ax_bar.barh(
    bar_df["short_name"], bar_df["age"],
    color=colors_bar, alpha=0.88,
    edgecolor="white", linewidth=0.4, height=0.6
)

max_age = bar_df["age"].max()
ax_bar.set_xlim(0, max_age * 1.22)   # extra space for labels

for bar, val in zip(bars, bar_df["age"]):
    ax_bar.text(
        val + max_age * 0.015,
        bar.get_y() + bar.get_height() / 2,
        f"{int(val)} yrs",
        va="center", ha="left",
        fontsize=8.5, color=TEXT, fontweight="bold"
    )

ax_bar.set_xlabel("Company Age (Years)", fontsize=10, labelpad=6)
ax_bar.set_title(
    "Bar Chart  -  Companies by Age",
    fontsize=12, fontweight="bold", color=TEXT, pad=8
)
ax_bar.xaxis.grid(True, alpha=0.4)
ax_bar.set_axisbelow(True)
ax_bar.tick_params(axis="y", labelsize=9)
ax_bar.tick_params(axis="x", labelsize=9)
ax_bar.spines["top"].set_visible(False)
ax_bar.spines["right"].set_visible(False)

# ─────────────────────────────────────────────
# 7.  LINE CHART  (rating)
# ─────────────────────────────────────────────
line_df = (
    top10.dropna(subset=["rating"])
         .sort_values("rating", ascending=True)
         .reset_index(drop=True)
)
x_pos = np.arange(len(line_df))

ax_line.plot(
    x_pos, line_df["rating"],
    color=ACCENT, linewidth=2.4,
    marker="o", markersize=9,
    markerfacecolor=BG,
    markeredgecolor=ACCENT,
    markeredgewidth=2.2,
    zorder=3
)
ax_line.fill_between(x_pos, line_df["rating"].min() - 0.25,
                     line_df["rating"], alpha=0.15, color=ACCENT)

r_min = line_df["rating"].min()
r_max = line_df["rating"].max()
ax_line.set_ylim(r_min - 0.35, r_max + 0.45)

for xi, row in zip(x_pos, line_df.itertuples()):
    ax_line.annotate(
        f"{row.rating}",
        xy=(xi, row.rating),
        xytext=(0, 11),
        textcoords="offset points",
        ha="center", fontsize=9,
        color=TEXT, fontweight="bold"
    )

ax_line.set_xticks(x_pos)
ax_line.set_xticklabels(
    line_df["short_name"], rotation=38, ha="right", fontsize=8.5
)
ax_line.set_ylabel("Rating (out of 5)", fontsize=10, labelpad=6)
ax_line.set_title(
    "Line Chart  -  Companies by Rating",
    fontsize=12, fontweight="bold", color=TEXT, pad=8
)
ax_line.yaxis.grid(True, alpha=0.4)
ax_line.set_axisbelow(True)
ax_line.tick_params(axis="both", labelsize=9)
ax_line.spines["top"].set_visible(False)
ax_line.spines["right"].set_visible(False)

# ─────────────────────────────────────────────
# 8.  PIE CHART  (employee band) – donut style
# ─────────────────────────────────────────────
EMP_LABELS = {
    30:      "11-50",
    125:     "51-200",
    350:     "201-500",
    750:     "501-1k",
    3_000:   "1k-5k",
    7_500:   "5k-10k",
    30_000:  "10k-50k",
    75_000:  "50k-1 Lakh",
    150_000: "1 Lakh+",
}

pie_df = top10.dropna(subset=["emp_num"]).copy()
pie_df["emp_label"] = pie_df["emp_num"].map(EMP_LABELS).fillna("Unknown")

sizes  = pie_df.groupby("emp_label").size().reset_index(name="count")
grpd   = (pie_df.groupby("emp_label")["short_name"]
                .apply(lambda x: ", ".join(x))
                .reset_index())
merged = sizes.merge(grpd, on="emp_label")

pie_colors = [PALETTE[i % len(PALETTE)] for i in range(len(merged))]

wedges, _, autotexts = ax_pie.pie(
    merged["count"],
    labels=None,
    autopct=lambda p: f"{p:.0f}%" if p > 4 else "",
    startangle=130,
    colors=pie_colors,
    wedgeprops=dict(width=0.52, edgecolor=BG, linewidth=2),
    pctdistance=0.76,
    textprops={"color": TEXT, "fontsize": 10, "fontweight": "bold"},
    radius=0.85,       # slightly smaller so legend fits
)

# Build legend with wrapped company names
legend_items = []
for i, row in merged.iterrows():
    label = f"{row['emp_label']:>10}  |  {row['count']} co.  -  {row['short_name']}"
    legend_items.append(
        mpatches.Patch(facecolor=pie_colors[i], edgecolor="white",
                       linewidth=0.4, label=label)
    )

ax_pie.legend(
    handles=legend_items,
    loc="center left",
    bbox_to_anchor=(0.82, 0.5),
    fontsize=9,
    framealpha=0.12,
    labelcolor=TEXT,
    title="Band  |  Count  -  Companies",
    title_fontsize=9.5,
    handlelength=1.4,
    borderpad=0.8,
    labelspacing=0.7,
)

ax_pie.set_title(
    "Pie Chart  -  Companies by Employee Size",
    fontsize=13, fontweight="bold", color=TEXT, pad=14
)

# ─────────────────────────────────────────────
# 9.  SAVE & SHOW
# ─────────────────────────────────────────────
OUT_PATH = r"D:\Desktop\company's record\company_dashboard.png"
plt.savefig(OUT_PATH, dpi=150, bbox_inches="tight", facecolor=BG)
print(f"\nDashboard saved -> {OUT_PATH}")
plt.show()
