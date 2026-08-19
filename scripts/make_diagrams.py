import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.font_manager as fm

OUT = r"C:\Users\vishn\AppData\Local\Temp\claude\D--Virtual-Data-Science-Explorer-Intern---YuvaIntern-week-1\7749aef9-cf0d-419d-9761-91631649c9f6\scratchpad"

NAVY = "#1B2A4A"
BLUE = "#2E5EAA"
TEAL = "#2FA6A6"
AMBER = "#E0A62B"
GREY = "#6B7280"
LIGHT = "#EEF2F8"
WHITE = "#FFFFFF"

plt.rcParams["font.family"] = "DejaVu Sans"


def box(ax, x, y, w, h, text, fc=BLUE, tc=WHITE, fs=11, ec=None, lw=0):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                        fc=fc, ec=ec if ec else fc, lw=lw, mutation_aspect=1)
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
             color=tc, fontsize=fs, fontweight="bold", wrap=True)
    return b


def arrow(ax, x1, y1, x2, y2, color=GREY, style="-|>", lw=1.8, connectionstyle="arc3,rad=0.0"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=16,
                         color=color, lw=lw, connectionstyle=connectionstyle)
    ax.add_patch(a)


# ---------------------------------------------------------------
# DIAGRAM 1: Methodology / Pipeline flowchart
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 7.2))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8.6)
ax.axis("off")
ax.set_title("Customer Churn Prediction \u2014 Data Science Pipeline",
             fontsize=16, fontweight="bold", color=NAVY, pad=14)

stages = [
    ("1. Business\nUnderstanding", 0.4, BLUE),
    ("2. Data\nCollection", 0.4, BLUE),
    ("3. Data\nCleaning &\nPreparation", 0.4, TEAL),
    ("4. Exploratory\nData Analysis", 0.4, TEAL),
    ("5. Feature\nEngineering", 0.4, AMBER),
    ("6. Model\nBuilding", 0.4, AMBER),
    ("7. Model\nEvaluation", 0.4, "#C0553A"),
    ("8. Reporting &\nDeployment Plan", 0.4, "#C0553A"),
]

n = len(stages)
bw, bh = 1.28, 1.5
gap = (12 - n * bw) / (n + 1)
y = 5.3
xs = []
for i, (label, _, color) in enumerate(stages):
    x = gap + i * (bw + gap)
    xs.append(x)
    box(ax, x, y, bw, bh, label, fc=color, fs=9.5)

for i in range(n - 1):
    x1 = xs[i] + bw
    x2 = xs[i + 1]
    arrow(ax, x1, y + bh / 2, x2, y + bh / 2, color=NAVY, lw=2)

# Feedback loop arrow (evaluation -> feature engineering, iterate)
arrow(ax, xs[6] + bw / 2, y - 0.05, xs[4] + bw / 2, y - 0.05, color=GREY, lw=1.6,
      connectionstyle="arc3,rad=-0.35", style="-|>")
ax.text((xs[4] + xs[6]) / 2 + 0.5, y - 1.15, "iterate: tune features / re-train if metrics fall short",
        ha="center", fontsize=8.5, color=GREY, style="italic",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"))

# Bottom row: cross-cutting concerns
cc_y = 1.3
cc_items = [
    ("Version control\n(Git/GitHub)", "#4C4C6D"),
    ("Reproducible\nenvironments\n(venv / requirements)", "#4C4C6D"),
    ("Documentation &\nnotebooks", "#4C4C6D"),
    ("Ethics & data\nprivacy checks", "#4C4C6D"),
]
cw = 2.55
cgap = (12 - 4 * cw) / 5
for i, (label, color) in enumerate(cc_items):
    x = cgap + i * (cw + cgap)
    box(ax, x, cc_y, cw, 0.95, label, fc=LIGHT, tc=NAVY, fs=8.5)

ax.text(6, cc_y + 1.35, "Cross-Cutting Practices (apply throughout all stages)",
        ha="center", fontsize=10, color=NAVY, fontweight="bold")

# connecting bracket line
arrow(ax, 6, y - 0.05, 6, cc_y + 2.05, color="none", lw=0)  # placeholder spacer

plt.tight_layout()
plt.savefig(f"{OUT}/diagram1_pipeline.png", dpi=200, facecolor="white")
plt.close()

# ---------------------------------------------------------------
# DIAGRAM 2: Timeline / Gantt-style chart (30-35 hours across ~3 weeks)
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 6.2))

tasks = [
    ("Problem framing & background research", 0, 2, BLUE),
    ("Data source design & simulated data collection plan", 2, 4, BLUE),
    ("Data cleaning & preprocessing strategy", 6, 5, TEAL),
    ("Exploratory data analysis (EDA) design", 11, 5, TEAL),
    ("Feature engineering plan", 16, 3, AMBER),
    ("Model selection & training strategy", 19, 6, AMBER),
    ("Evaluation framework & metrics design", 25, 4, "#C0553A"),
    ("Documentation, diagrams & final report", 29, 5, "#7A5CA0"),
]

ax.set_xlim(0, 34)
ax.set_ylim(-0.5, len(tasks) - 0.5)

for i, (name, start, dur, color) in enumerate(tasks):
    yy = len(tasks) - 1 - i
    ax.barh(yy, dur, left=start, height=0.55, color=color, edgecolor="white")
    ax.text(start + dur / 2, yy, f"{dur}h", ha="center", va="center",
             color="white", fontsize=9, fontweight="bold")

ax.set_yticks([len(tasks) - 1 - i for i in range(len(tasks))])
ax.set_yticklabels([t[0] for t in tasks], fontsize=10)
ax.set_xlabel("Hours of effort (cumulative, ~30\u201335 hr budget across Week 1)", fontsize=10, color=NAVY)
ax.set_xticks(range(0, 35, 5))
ax.xaxis.grid(True, color="#DDE3EC", linewidth=1)
ax.set_axisbelow(True)
for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color(GREY)
ax.tick_params(left=False)
ax.set_title("Week 1 Work Plan Timeline (\u2248 34 hours)", fontsize=15, fontweight="bold", color=NAVY, pad=14)

plt.tight_layout()
plt.savefig(f"{OUT}/diagram2_timeline.png", dpi=200, facecolor="white")
plt.close()

# ---------------------------------------------------------------
# DIAGRAM 3: Tooling / architecture stack diagram
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 6.8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis("off")
ax.set_title("Python Tooling Stack by Pipeline Layer", fontsize=16, fontweight="bold", color=NAVY, pad=14)

layers = [
    ("Data Ingestion & Storage", "pandas \u00b7 NumPy \u00b7 SQLAlchemy \u00b7 CSV/SQL/API connectors", BLUE, 6.3),
    ("Cleaning & Preprocessing", "pandas \u00b7 NumPy \u00b7 scikit-learn (impute, scale, encode)", TEAL, 5.0),
    ("Exploratory Analysis & Visualization", "Matplotlib \u00b7 Seaborn \u00b7 Plotly \u00b7 pandas-profiling", AMBER, 3.7),
    ("Modeling & Evaluation", "scikit-learn \u00b7 XGBoost \u00b7 statsmodels \u00b7 SciPy", "#C0553A", 2.4),
    ("Reporting, Env & Version Control", "Jupyter \u00b7 python-docx \u00b7 Git/GitHub \u00b7 venv/conda", "#7A5CA0", 1.1),
]

for label, tools, color, y in layers:
    box(ax, 0.4, y, 4.6, 0.95, label, fc=color, fs=10.5)
    b = FancyBboxPatch((5.2, y), 6.4, 0.95, boxstyle="round,pad=0.02,rounding_size=0.08",
                        fc=LIGHT, ec=color, lw=1.8)
    ax.add_patch(b)
    ax.text(5.55, y + 0.475, tools, ha="left", va="center", color=NAVY, fontsize=9.5)

plt.tight_layout()
plt.savefig(f"{OUT}/diagram3_tools.png", dpi=200, facecolor="white")
plt.close()

print("done")
