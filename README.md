# Week 1 — Data Science Project Planning and Strategy Design

YuvaIntern Virtual Data Science Explorer Internship — Week 1 deliverable.

## What this is

A full project plan for a hypothetical data science problem: predicting customer
churn for a subscription-based telecom service using Python. No dataset is
processed this week — the focus is on planning, architecture, and strategy for
the entire pipeline before any code is written against real data.

## Contents

- [`Week1_Project_Plan_Customer_Churn_Prediction.docx`](Week1_Project_Plan_Customer_Churn_Prediction.docx) —
  the project plan: background, objectives, scope, methodology, timeline, tools,
  expected outcomes, and risk mitigations.
- `diagrams/` — the three planning diagrams embedded in the doc (pipeline
  flowchart, effort timeline, tooling stack), generated with Matplotlib.
- `scripts/` — the Python scripts used to generate the diagrams and assemble
  the .docx (`make_diagrams.py`, `build_doc.py`), kept for reproducibility.

## Regenerating the document

```bash
pip install -r requirements.txt
python scripts/make_diagrams.py
python scripts/build_doc.py
```

## Plan summary

- **Problem:** predict which subscribers are at risk of churning next billing
  cycle, and why.
- **Pipeline:** business understanding → data collection → cleaning → EDA →
  feature engineering → modeling → evaluation → reporting.
- **Timeline:** ~34 hours across Week 1.
- **Tools:** pandas, NumPy, scikit-learn, XGBoost, Matplotlib/Seaborn, SHAP,
  Jupyter, Git.

Full detail is in the document itself.
