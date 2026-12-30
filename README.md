# How much of my AI-in-finance paper holds up against its sources?

The Paper Project for Fundamentals of Machine Learning at UT Dallas (Fall 2025), checked claim by claim a year later. The paper, "The Algorithmic Ledger: A Comprehensive Analysis of the Artificial Intelligence Reformation in Global Finance (2024-2025)", was a literature review of how AI is used in corporate finance and banking, built around a case study of Google's finance function. It was submitted on 2025-12-01. Everything below was recorded after submission.

The submitted paper had footnote numbers but no reference list, so a reader could not check it. I went back through every claim that names a number, a company's practice, a study or a framework (20 in all), looked for the source, and recorded what the source actually says in [`paper/claims.csv`](paper/claims.csv). The counts below are computed from that file by `tools/audit.py`.

## Result

6 of 20 claims (30%) are supported as written. The rest are partly supported, attached to the wrong group, contradicted by the source, or not in any source I could find.

| Verdict | Meaning | Claims |
|---|---|---|
| verified | a primary or named source says what the paper says | 6 |
| partly | the source supports part of the claim; the rest is missing or stretched | 3 |
| misattributed | the number is real but belongs to a different group, year or measure | 2 |
| wrong | the best source found says something different | 2 |
| not found | no source I could find says it | 7 |

The Google case study is the weakest part. 7 claims rest on Google's own account of its finance transformation, and 0 of them hold as written; 4 describe tools or uses that the account never mentions. Google's finance team did not leave ERP for a custom AI system, as the paper said. It moved to SAP S/4HANA Cloud and built BigQuery, TensorFlow and Document AI around it.

The parts about people and organisations hold up better. McKinsey's "superagency" report does find that only 1% of leaders call their companies mature in AI and that leaders, not employees, are the bottleneck; research on management accountants does find them stuck in descriptive analytics; and Gensler and Bailey (2020) do argue that many firms using models trained on the same data could herd.

## Every claim

| Claim | Section | What the paper said | Verdict | What the source says |
|---|---|---|---|---|
| c01 | 1.1 | Financial institutions direct over $35 billion a year to AI and this is over 35% of IT budgets at major banks | wrong | Statista puts financial-sector AI spending at about $35 billion in 2023 and $45 billion in 2024. Tech Mahindra puts AI at 8.5% of bank IT budgets. I found no source for the 35% share. |
| c02 | 1.2 | Early reviews such as Ozili (2024) focused on automation replacing manual labour and job losses | not found | The chapter exists and is a broad overview of AI in finance and its risks. I could not confirm that job displacement is its focus. |
| c03 | 1.2 | Bibliometric analyses project a 2025 pivot in AI-finance research toward 'determinants' and 'management' | not found | I found no bibliometric study that says this. |
| c04 | 2 | Google moved its finance operations from standard ERP to a custom AI-driven ecosystem | wrong | Google's own account says its finance team built on SAP S/4HANA Cloud for central finance, an ERP, with Google Cloud services added around it. |
| c05 | 2.1 | Google's finance teams use Vertex AI to predict revenue and plan budgets including YouTube ad revenue forecasts | not found | Google's account does not mention Vertex AI or YouTube revenue forecasting. |
| c06 | 2.2 | Google's finance team uses BigQuery to analyse spending and customer behaviour | partly | BigQuery is used for self-service dashboards and for supply chain spend, invoice and expense analysis. BigQuery ML and customer-behaviour analysis are not mentioned. |
| c07 | 2.3 | Google uses TensorFlow models to monitor internal transactions for fraud in internal audit | partly | The account names TensorFlow for reducing manual effort and optimising spend in the supply chain, and analysis of anomalous operating-expense variance at period close. It does not describe fraud detection or internal audit. TFX is not mentioned. |
| c08 | 2.4 | Google's finance executives use AI-driven Looker dashboards | not found | Looker is not mentioned. |
| c09 | 3.3 | Google's AI systems interpret tax rules and prepare filings in line with OECD BEPS | not found | Tax appears only as one of the back-office functions moved to the new platform. |
| c10 | 4.2 | Management accountants still use mostly descriptive analytics and little prescriptive analytics | verified | Both studies find work concentrated in descriptive analysis. |
| c11 | 5.1 | McKinsey's 2025 research describes AI as giving employees 'superagency' | verified | as the paper says |
| c12 | 5.1 | One accountant with AI agents can now do the work of a former ten-person team | not found | My own overstatement. No source I found makes this comparison. |
| c13 | 5.2 | Only 1% of leaders call their organisations mature in AI and leaders are not steering fast enough | verified | The report also finds employees three times more likely to use gen AI than their leaders expect. |
| c14 | 5.2 | Partners and directors see AI as a competitive advantage (66%) and as a way to attract talent (46%) | misattributed | Both figures are for all 595 respondents, not for partners and directors. The report says only that owners, partners and directors are more likely to embrace AI. |
| c15 | 5.2 | 58% of individual contributors are not worried about being replaced | misattributed | 58% is for all respondents, not for individual contributors. |
| c16 | 5.3 | 59% expect bookkeeping to be the function most disrupted by AI | verified | as the paper says |
| c17 | 6.1 | Google uses SHAP and LIME to explain why its finance models flag transactions | not found | Not in Google's account. |
| c18 | 6.3 | If many institutions rely on the same few models they may react to signals in the same way and raise systemic risk | verified | They argue that models built on the same data produce correlated predictions that cause crowding and herding. The paper named GPT-4 and Gemini; Gensler and Bailey wrote before either existed. |
| c19 | 6.3 | The UNESCO Recommendation on the Ethics of AI makes human oversight a principle | verified | 'Human oversight and determination' is one of its principles; adopted November 2021. |
| c20 | 7.3 | LLMs can generate and evaluate strategic options at a level comparable to human experts | partly | Csaszar et al. find LLMs roughly at the level of entrepreneurs and investors on startup strategies; Doshi et al. find single LLM judgments inconsistent and only aggregated ones close to experts. Neither tests M&A or market entry. |

## What I got wrong

- No references. Footnote numbers without a list make every claim impossible to check.
- Survey figures moved between groups. Karbon's 66%, 46% and 58% are for all 595 respondents; the paper gave the first two to partners and the third to junior staff, to fit a story about seniority.
- A product list stood in for evidence. Most of the Google section names Google Cloud products (Vertex AI, Looker, TFX) and assigns them finance tasks that Google's own account does not describe.
- One budget figure was a year off and paired with an IT-budget share I could not find anywhere.
- A sentence of my own ("one accountant can do the work of a ten-person team") read like a finding.

## What still holds, in short

Investment in AI by financial firms is large and rising (Statista puts financial-sector spending at about $35 billion in 2023 and $45 billion in 2024). Few organisations call their use of it mature, and the McKinsey survey puts the bottleneck with leaders rather than staff. Finance and accounting teams still spend most of their analytics effort describing the past. Accounting professionals expect bookkeeping to change most. The main open risks are explainability, bias learned from past decisions, and herding when many firms use similar models; the UNESCO Recommendation (2021) answers the last two with human oversight.

## What is in the repo

| Path | What it is |
|---|---|
| `paper/claims.csv` | every checked claim: section, wording, verdict, source, link, what the source says |
| `config.yaml` | the scope of the audit and the meaning of each verdict |
| `tools/audit.py` | tallies the claims into `reports/results.json` |
| `tools/render.py` | writes this README from the template and the results |
| `tests/` | checks that every verdict is a defined one and that the README is up to date |
| `HISTORY.md` | what I did and in what order |

The submitted paper itself is not in the repo. Each claim is quoted closely enough in `claims.csv` to be checked.

## How to run it

```bash
pip install pyyaml pytest
python tools/audit.py
python tools/render.py
python -m pytest tests
```

## References

| Source | Link |
|---|---|
| Csaszar, Ketkar and Kim (2024), Strategy Science; Doshi, Bell, Mirzayev and Vanneste (2025), Strategic Management Journal | https://arxiv.org/abs/2408.08811 |
| Gensler and Bailey (2020), Deep Learning and Financial Stability, SSRN | https://papers.ssrn.com/abstract=3723132 |
| Google Cloud (2022) | https://services.google.com/fh/files/misc/future_of_finance_with_sap_on_google_cloud.pdf |
| Google Cloud (2022), The Future of Finance: Google's finance transformation with SAP on Google Cloud | https://services.google.com/fh/files/misc/future_of_finance_with_sap_on_google_cloud.pdf |
| Karbon (2024) | https://karbonhq.com/resources/ebooks/state-of-ai-accounting-report-2024/ |
| Karbon (2024), The State of AI in Accounting Report, 595 respondents | https://karbonhq.com/resources/ebooks/state-of-ai-accounting-report-2024/ |
| Mayer et al. (2025) | https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/superagency-in-the-workplace-empowering-people-to-unlock-ais-full-potential-at-work |
| Mayer, Yee, Chui and Roberts (2025), Superagency in the workplace, McKinsey | https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/superagency-in-the-workplace-empowering-people-to-unlock-ais-full-potential-at-work |
| Ozili (2024), chapter in Generative Artificial Intelligence in Finance (Scrivener) | https://mpra.ub.uni-muenchen.de/125036/ |
| Spraakman, Sanchez-Rodriguez and Tuck-Riggs (2021), Qualitative Research in Accounting & Management; Kirsten, CIMA and AICPA study | https://doi.org/10.1108/QRAM-11-2019-0122 |
| Statista, AI in finance statistics; Tech Mahindra, The AI-Driven Bank of Tomorrow | https://www.statista.com/topics/7083/artificial-intelligence-AI-in-finance |
| UNESCO (2021), Recommendation on the Ethics of Artificial Intelligence | https://en.unesco.org/artificial-intelligence/ethics |

## Links

- Portfolio: [shubhamozza.github.io/shubhamoza.github.io](https://shubhamozza.github.io/shubhamoza.github.io/)
