# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.style import WD_STYLE_TYPE

DIA = os.path.join(os.path.dirname(__file__), '..', 'diagrams')
OUT = os.path.join(os.path.dirname(__file__), '..', 'Week1_Project_Plan_Customer_Churn_Prediction.docx')

NAVY = RGBColor(0x1B, 0x2A, 0x4A)
BLUE = RGBColor(0x2E, 0x5E, 0xAA)
GREY = RGBColor(0x55, 0x55, 0x55)

doc = Document()

# ---- page setup (US Letter) ----
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.top_margin = Inches(0.9)
section.bottom_margin = Inches(0.9)

# ---- base font ----
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
rPr = normal.element.get_or_add_rPr()
rFonts = rPr.find(qn('w:rFonts'))
if rFonts is None:
    rFonts = OxmlElement('w:rFonts')
    rPr.append(rFonts)
rFonts.set(qn('w:eastAsia'), 'Calibri')

# heading colors
for lvl, size, color in [(1, 20, NAVY), (2, 15, BLUE), (3, 12.5, NAVY)]:
    st = doc.styles[f"Heading {lvl}"]
    st.font.name = "Calibri"
    st.font.size = Pt(size)
    st.font.color.rgb = color
    st.font.bold = True

def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def style_table(table, header_fill="2E5EAA"):
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, cell in enumerate(table.rows[0].cells):
        set_cell_shading(cell, header_fill)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for row in table.rows[1:]:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(10)

def add_bullets(items, bold_lead=None):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        if isinstance(it, tuple):
            lead, rest = it
            r = p.add_run(lead)
            r.bold = True
            p.add_run(rest)
        else:
            p.add_run(it)

def add_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = GREY
    p.paragraph_format.space_after = Pt(14)

def add_image_centered(path, width_in):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(path, width=Inches(width_in))

def hr():
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), 'C9D2DE')
    pBdr.append(bottom)
    pPr.append(pBdr)

# =====================================================================
# TITLE PAGE
# =====================================================================
doc.add_paragraph().paragraph_format.space_before = Pt(60)

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("Data Science Project Plan & Strategy")
r.font.size = Pt(28)
r.font.bold = True
r.font.color.rgb = NAVY

st = doc.add_paragraph()
st.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = st.add_run("Predicting Customer Churn for a Subscription-Based Telecom Service Using Python")
r.font.size = Pt(15)
r.font.color.rgb = BLUE
r.italic = True

doc.add_paragraph().paragraph_format.space_before = Pt(20)

meta_lines = [
    "Week 1 Deliverable: Project Planning and Strategy Design",
    "Program: Virtual Data Science Explorer Internship (YuvaIntern)",
    "Prepared by: Vishnu Badasheshi",
    "Date: 19 August 2026",
]
for line in meta_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(line)
    r.font.size = Pt(11.5)
    r.font.color.rgb = GREY

doc.add_page_break()

# =====================================================================
# TABLE OF CONTENTS (static, since headings are simple)
# =====================================================================
doc.add_heading("Table of Contents", level=1)
toc_items = [
    "1. Introduction & Background",
    "2. Project Objectives & Scope",
    "3. Methodology & Strategy",
    "4. Timeline & Tools",
    "5. Expected Outcomes & Challenges",
    "6. Conclusion",
]
for item in toc_items:
    p = doc.add_paragraph()
    p.add_run(item).font.size = Pt(11.5)
    p.paragraph_format.space_after = Pt(6)
doc.add_page_break()

# =====================================================================
# 1. INTRODUCTION & BACKGROUND
# =====================================================================
doc.add_heading("1. Introduction & Background", level=1)

doc.add_heading("1.1 Problem Statement", level=2)
doc.add_paragraph(
    "Subscription-based businesses — telecom carriers, streaming services, SaaS platforms — "
    "depend on retaining paying customers far more than on acquiring new ones, since replacing a "
    "lost customer typically costs 5-7 times more than retaining an existing one. This hypothetical "
    "project addresses customer churn: the phenomenon where subscribers cancel or stop renewing a "
    "service. A mid-sized telecom operator (hypothetical, ~50,000 active subscribers) wants to know, "
    "in advance, which customers are at high risk of leaving in the next billing cycle, and why."
)

doc.add_heading("1.2 Motivation", level=2)
add_bullets([
    ("Business impact: ", "Even a 5% reduction in churn can increase profitability by 25-95% "
     "(a well-established SaaS/telecom retention benchmark), making this one of the highest-leverage "
     "analytics problems a subscription business can invest in."),
    ("Data richness: ", "Telecom operators generate structured, well-labeled data — billing history, "
     "usage logs, support tickets, contract metadata — that is well-suited to supervised machine "
     "learning without requiring exotic data engineering."),
    ("Learning value: ", "Churn prediction is a classic binary classification problem that exercises "
     "the full data science lifecycle end-to-end: ingestion, cleaning, EDA, feature engineering, "
     "model comparison, evaluation under class imbalance, and business-facing reporting — making it "
     "an ideal vehicle for this internship's technical foundation."),
])

doc.add_heading("1.3 Why Python", level=2)
doc.add_paragraph(
    "Python is selected as the sole implementation language because its ecosystem "
    "(pandas, NumPy, scikit-learn, Matplotlib/Seaborn, XGBoost) covers every stage of this pipeline "
    "under one consistent syntax, has the largest community support base for troubleshooting, and "
    "integrates cleanly with Jupyter notebooks for the exploratory and reporting work this project "
    "requires."
)

# =====================================================================
# 2. OBJECTIVES & SCOPE
# =====================================================================
doc.add_heading("2. Project Objectives & Scope", level=1)

doc.add_heading("2.1 Primary Objectives", level=2)
add_bullets([
    "Build a reproducible Python pipeline that ingests raw customer records and produces a clean, "
    "analysis-ready dataset.",
    "Identify, through EDA, the behavioral and account attributes most strongly associated with churn "
    "(e.g., contract type, tenure, monthly charges, support ticket volume).",
    "Engineer features that capture customer engagement and risk signals not present in the raw data "
    "(e.g., tenure buckets, usage trend deltas, service-count ratios).",
    "Train and compare at least three classification models (e.g., Logistic Regression, Random Forest, "
    "Gradient Boosting) to predict churn probability per customer.",
    "Evaluate models using metrics appropriate to imbalanced classification (precision, recall, F1, "
    "ROC-AUC) rather than accuracy alone.",
    "Translate model output into a business-facing deliverable: a ranked list of at-risk customers and "
    "the top factors driving each prediction.",
])

doc.add_heading("2.2 In-Scope", level=2)
add_bullets([
    "Planning and architecture for a supervised, tabular-data classification project.",
    "Design of data cleaning, feature engineering, modeling, and evaluation strategies (conceptual — "
    "no live dataset is processed in Week 1).",
    "Selection and justification of Python tools/libraries for each pipeline stage.",
    "Risk, ethics, and mitigation planning around data privacy and model fairness.",
])

doc.add_heading("2.3 Out-of-Scope", level=2)
add_bullets([
    "Real-time / streaming churn scoring infrastructure (this plan targets batch, periodic scoring).",
    "Building or hosting a production web application or API around the model.",
    "Collecting or processing real customer PII — all data referenced is treated as hypothetical or "
    "will later be sourced from a public, anonymized dataset (e.g., the Telco Customer Churn dataset).",
    "Deep hyperparameter-tuning automation (e.g., full AutoML/Bayesian search) — only lightweight "
    "grid/random search is planned given the time budget.",
    "Causal inference — the project predicts churn risk; it does not claim to prove why a change would "
    "cause a customer to stay.",
])

# =====================================================================
# 3. METHODOLOGY & STRATEGY
# =====================================================================
doc.add_heading("3. Methodology & Strategy", level=1)
doc.add_paragraph(
    "The project follows an eight-stage pipeline, adapted from the CRISP-DM process and tailored to "
    "a Python-only toolchain. Each stage's output feeds the next, with a planned feedback loop between "
    "model evaluation and feature engineering to support iteration."
)

add_image_centered(f"{DIA}\\diagram1_pipeline.png", 6.4)
add_caption("Figure 1. End-to-end data science pipeline planned for the churn prediction project.")

doc.add_heading("3.1 Data Collection", level=2)
doc.add_paragraph(
    "Data will be sourced from (a) a billing/CRM export (contract type, tenure, charges), "
    "(b) usage logs (call minutes, data consumption, service add-ons), and (c) a support-ticket system "
    "(ticket count, resolution time). For this planning phase, the public Telco Customer Churn dataset "
    "structure is used as the reference schema, since it mirrors the hypothetical operator's data shape. "
    "A data dictionary will be drafted before ingestion to fix column names, types, and units."
)

doc.add_heading("3.2 Data Cleaning & Preparation", level=2)
add_bullets([
    "Audit for missing values, duplicate customer IDs, and inconsistent categorical labels (e.g., "
    "\"Yes\"/\"Y\"/\"1\").",
    "Impute or drop missing values based on missingness pattern (MCAR vs. MAR) — median/mode imputation "
    "for low-missing numeric/categorical fields, row exclusion only where missingness exceeds ~5%.",
    "Standardize data types (e.g., TotalCharges cast from string to float) and correct out-of-range "
    "values (e.g., negative tenure).",
    "Encode target leakage risks out — remove any field that could only be known after a customer has "
    "already churned.",
])

doc.add_heading("3.3 Exploratory Data Analysis (EDA)", level=2)
add_bullets([
    "Univariate analysis: distribution of tenure, monthly charges, contract type via histograms and "
    "count plots.",
    "Bivariate analysis: churn rate broken down by contract type, payment method, and internet service "
    "using grouped bar charts and box plots.",
    "Correlation analysis among numeric features using a heatmap to flag multicollinearity before "
    "modeling.",
    "Class balance check on the churn label itself — expected to be imbalanced (~25-30% churn), which "
    "will directly inform the modeling and evaluation strategy below.",
])

doc.add_heading("3.4 Feature Engineering", level=2)
add_bullets([
    "Tenure buckets (0-6mo, 6-12mo, 1-2yr, 2yr+) to capture non-linear lifecycle risk.",
    "Ratio features such as monthly-charge-to-tenure and services-per-dollar to normalize spend "
    "against usage.",
    "One-hot / target encoding for categorical fields (contract type, payment method, internet "
    "service) depending on cardinality.",
    "Scaling (StandardScaler) for distance-sensitive models; tree-based models will use unscaled "
    "features to preserve interpretability.",
])

doc.add_heading("3.5 Modeling", level=2)
add_bullets([
    "Baseline: Logistic Regression, for interpretability and as a performance floor.",
    "Ensemble models: Random Forest and Gradient Boosting (XGBoost), expected to capture non-linear "
    "interactions better than the baseline.",
    "Class imbalance handling: class-weighting and/or SMOTE oversampling on the training fold only, "
    "to avoid leaking synthetic samples into validation.",
    "Train/validation/test split (70/15/15), stratified on the churn label, with 5-fold cross-validation "
    "during model selection.",
])

doc.add_heading("3.6 Evaluation", level=2)
add_bullets([
    "Primary metrics: Precision, Recall, F1-score, and ROC-AUC — accuracy is explicitly de-prioritized "
    "given class imbalance.",
    "Confusion matrix review per model to understand the cost trade-off between false positives "
    "(wasted retention spend) and false negatives (missed at-risk customers).",
    "Feature importance / SHAP values on the best model to make predictions explainable to a "
    "non-technical business stakeholder.",
    "Final model selected on validation F1/ROC-AUC, then confirmed once on the held-out test set.",
])

# =====================================================================
# 4. TIMELINE & TOOLS
# =====================================================================
doc.add_heading("4. Timeline & Tools", level=1)
doc.add_paragraph(
    "The Week 1 effort is budgeted at approximately 34 hours, allocated across planning and design "
    "tasks for each pipeline stage (no dataset is processed this week — the hours below cover research, "
    "strategy design, and documentation)."
)

add_image_centered(f"{DIA}\\diagram2_timeline.png", 6.4)
add_caption("Figure 2. Planned effort allocation across Week 1 (\u2248 34 hours total).")

doc.add_heading("4.1 Timeline Table", level=2)
table = doc.add_table(rows=1, cols=3)
table.columns[0].width = Inches(3.4)
table.columns[1].width = Inches(1.2)
table.columns[2].width = Inches(2.0)
hdr = table.rows[0].cells
hdr[0].text, hdr[1].text, hdr[2].text = "Task", "Hours", "Days (approx.)"
rows = [
    ("Problem framing & background research", "2 h", "Day 1"),
    ("Data source design & simulated collection plan", "4 h", "Day 1"),
    ("Data cleaning & preprocessing strategy", "5 h", "Day 2"),
    ("Exploratory data analysis (EDA) design", "5 h", "Day 2-3"),
    ("Feature engineering plan", "3 h", "Day 3"),
    ("Model selection & training strategy", "6 h", "Day 4"),
    ("Evaluation framework & metrics design", "4 h", "Day 5"),
    ("Documentation, diagrams & final report", "5 h", "Day 5-6"),
    ("Total", "34 h", "6 days"),
]
for name, hrs, days in rows:
    row = table.add_row().cells
    row[0].text, row[1].text, row[2].text = name, hrs, days
style_table(table)
# bold total row
for cell in table.rows[-1].cells:
    for p in cell.paragraphs:
        for r in p.runs:
            r.font.bold = True
doc.add_paragraph().paragraph_format.space_after = Pt(6)

doc.add_heading("4.2 Python Tooling Stack", level=2)
add_image_centered(f"{DIA}\\diagram3_tools.png", 6.4)
add_caption("Figure 3. Python libraries mapped to each pipeline layer.")

table2 = doc.add_table(rows=1, cols=2)
table2.columns[0].width = Inches(2.3)
table2.columns[1].width = Inches(4.3)
hdr = table2.rows[0].cells
hdr[0].text, hdr[1].text = "Category", "Libraries / Tools"
rows2 = [
    ("Data handling", "pandas, NumPy, SQLAlchemy"),
    ("Visualization", "Matplotlib, Seaborn, Plotly"),
    ("Preprocessing & ML", "scikit-learn, XGBoost, imbalanced-learn (SMOTE)"),
    ("Statistics", "SciPy, statsmodels"),
    ("Explainability", "SHAP"),
    ("Environment & workflow", "Jupyter Notebook, venv / conda, Git & GitHub"),
    ("Reporting", "python-docx, Matplotlib (exported figures)"),
]
for a, b in rows2:
    row = table2.add_row().cells
    row[0].text, row[1].text = a, b
style_table(table2)

# =====================================================================
# 5. EXPECTED OUTCOMES & CHALLENGES
# =====================================================================
doc.add_heading("5. Expected Outcomes & Challenges", level=1)

doc.add_heading("5.1 Expected Outcomes", level=2)
add_bullets([
    "A ranked churn-risk score (0-1 probability) for every customer, usable by a retention team to "
    "prioritize outreach.",
    "A short list of the top 5-7 churn drivers (e.g., month-to-month contracts, high monthly charges, "
    "low tenure) that can inform retention offers.",
    "A benchmarked comparison of at least three models, with a documented rationale for the final "
    "choice.",
    "A reusable, version-controlled Python codebase that can be re-run on refreshed data each billing "
    "cycle.",
])

doc.add_heading("5.2 Anticipated Challenges & Mitigations", level=2)
table3 = doc.add_table(rows=1, cols=2)
table3.columns[0].width = Inches(3.1)
table3.columns[1].width = Inches(3.5)
hdr = table3.rows[0].cells
hdr[0].text, hdr[1].text = "Challenge", "Mitigation Strategy"
rows3 = [
    ("Class imbalance skews naive accuracy",
     "Use F1/ROC-AUC as primary metrics; apply class weighting or SMOTE on training data only."),
    ("Missing or inconsistent raw data",
     "Build a data-quality audit step before modeling; document and justify every imputation rule."),
    ("Overfitting on a relatively small feature set",
     "Use cross-validation, regularization (L2 for logistic regression), and hold out a true test set "
     "untouched until final evaluation."),
    ("Model results hard to explain to non-technical stakeholders",
     "Use SHAP values and simple feature-importance charts; pair every prediction with a plain-language "
     "reason."),
    ("Data privacy / ethical risk with customer-level data",
     "Anonymize identifiers, avoid storing PII in notebooks, and restrict any real deployment to "
     "aggregated or access-controlled outputs."),
    ("Scope creep beyond the Week 1 time budget",
     "Timebox each stage per the Section 4.1 schedule; defer stretch goals (e.g., AutoML tuning) to "
     "later weeks."),
]
for a, b in rows3:
    row = table3.add_row().cells
    row[0].text, row[1].text = a, b
style_table(table3, header_fill="C0553A")

# =====================================================================
# 6. CONCLUSION
# =====================================================================
doc.add_heading("6. Conclusion", level=1)
doc.add_paragraph(
    "This plan lays out a complete, time-boxed strategy for tackling a customer churn prediction "
    "problem using Python — from problem framing through to a business-usable output — without yet "
    "requiring a live dataset. It establishes the scope boundaries, pipeline architecture, tooling, "
    "schedule, and risk mitigations that will guide the hands-on technical work in the weeks that "
    "follow this internship's Week 1 milestone."
)

cp = doc.core_properties
cp.author = "Vishnu Badasheshi"
cp.last_modified_by = "Vishnu Badasheshi"
cp.title = "Data Science Project Plan & Strategy — Customer Churn Prediction"
cp.subject = "Week 1: Data Science Project Planning and Strategy Design"
cp.comments = ""
cp.category = ""
cp.keywords = ""

doc.save(OUT)
print("Saved:", OUT)
