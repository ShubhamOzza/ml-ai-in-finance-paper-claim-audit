# How much of my AI-in-finance paper holds up against its sources?

The Paper Project for Fundamentals of Machine Learning at UT Dallas (Fall 2025), checked claim by claim a year later. The paper, "{{config.paper.title}}", was a literature review of how AI is used in corporate finance and banking, built around a case study of Google's finance function. It was submitted on {{config.paper.submitted}}. Everything below was {{config.paper.status}}.

The submitted paper had footnote numbers but no reference list, so a reader could not check it. I went back through every claim that names a number, a company's practice, a study or a framework ({{results.n_claims}} in all), looked for the source, and recorded what the source actually says in [`paper/claims.csv`](paper/claims.csv). The counts below are computed from that file by `tools/audit.py`.

## Result

{{results.n_supported}} of {{results.n_claims}} claims ({{results.share_supported:.0%}}) are supported as written. The rest are partly supported, attached to the wrong group, contradicted by the source, or not in any source I could find.

{{table:summary}}

The Google case study is the weakest part. {{results.google.n}} claims rest on Google's own account of its finance transformation, and {{results.google.verified}} of them hold as written; {{results.google.not_found}} describe tools or uses that the account never mentions. Google's finance team did not leave ERP for a custom AI system, as the paper said. It moved to SAP S/4HANA Cloud and built BigQuery, TensorFlow and Document AI around it.

The parts about people and organisations hold up better. McKinsey's "superagency" report does find that only {{targets.mckinsey.mature_pct}}% of leaders call their companies mature in AI and that leaders, not employees, are the bottleneck; research on management accountants does find them stuck in descriptive analytics; and Gensler and Bailey ({{targets.gensler_bailey.year}}) do argue that many firms using models trained on the same data could herd.

## Every claim

{{table:audit}}

## What I got wrong

- No references. Footnote numbers without a list make every claim impossible to check.
- Survey figures moved between groups. Karbon's {{targets.karbon.competitive_advantage_pct}}%, {{targets.karbon.attract_talent_pct}}% and {{targets.karbon.not_worried_pct}}% are for all {{targets.karbon.n}} respondents; the paper gave the first two to partners and the third to junior staff, to fit a story about seniority.
- A product list stood in for evidence. Most of the Google section names Google Cloud products (Vertex AI, Looker, TFX) and assigns them finance tasks that Google's own account does not describe.
- One budget figure was a year off and paired with an IT-budget share I could not find anywhere.
- A sentence of my own ("one accountant can do the work of a ten-person team") read like a finding.

## What still holds, in short

Investment in AI by financial firms is large and rising (Statista puts financial-sector spending at about ${{targets.statista.fin_ai_spend_2023_bn}} billion in 2023 and ${{targets.statista.fin_ai_spend_2024_bn}} billion in 2024). Few organisations call their use of it mature, and the McKinsey survey puts the bottleneck with leaders rather than staff. Finance and accounting teams still spend most of their analytics effort describing the past. Accounting professionals expect bookkeeping to change most. The main open risks are explainability, bias learned from past decisions, and herding when many firms use similar models; the UNESCO Recommendation ({{targets.unesco.year}}) answers the last two with human oversight.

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

{{table:references}}

## Links

- Portfolio: [shubhamozza.github.io/shubhamoza.github.io](https://shubhamozza.github.io/shubhamoza.github.io/)
