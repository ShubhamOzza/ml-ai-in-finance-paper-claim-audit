# Research log

## 1. The submitted paper

I wrote "The Algorithmic Ledger" for the Paper Project in Fundamentals of Machine Learning and submitted it on 1 December 2025. It reviewed how AI is used in corporate finance and banking, with Google's finance function as the case study. It carried footnote numbers 1 to 18 but no reference list. The Word file stays local.

## 2. The audit

In December 2026, before putting the paper on GitHub, I listed its 20 checkable claims in `paper/claims.csv` and searched for each source. This was done after submission and with the paper open, so none of it is pre-registered.

What I found, in the order I found it:

- The opening budget figure was a year off. About $35 billion is Statista's 2023 figure for the financial sector; 2024 is about $45 billion. The 35%-of-IT-budget share appears nowhere; Tech Mahindra's survey says 8.5%.
- Google's own account of its finance transformation (Google Cloud, 2022) describes a move to SAP S/4HANA Cloud with BigQuery, TensorFlow and Document AI around it. It does not mention Vertex AI, Looker, TFX, SHAP, LIME, YouTube revenue forecasts or tax filings, all of which the paper attributed to Google's finance team.
- Karbon's 2024 accounting survey has the 66%, 46%, 58% and 59% figures, but the first three are for all 595 respondents. The paper split them between partners and junior staff.
- The McKinsey superagency figures, the descriptive-analytics finding for management accountants, Gensler and Bailey's herding argument and the UNESCO principle all check out.

`tools/audit.py` turns the CSV into `reports/results.json`, and `tools/render.py` writes the README from it.

## Project page and card (commit 3)

Added `docs/index.template.html`, rendered to `docs/index.html` by `tools/render.py`, and `tools/make_card.py` for the
portfolio card. Both read every number from `reports/results.json`.
