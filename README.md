# Biotech catalyst event study

Three companies in our sample received FDA approval and still underperformed the S&P 500 over the event window. I wanted to know how often an investment would have to pay off to cover the losses when a decision went against us.

I originally worked on this part of the 2025 UK Investment Competition in Excel. Here I reconstruct the biotech analysis in Python, from the event returns to our valuation of Cytokinetics.

## What happened around the decisions?

I measured each stock's return from the close before the decision to the close five trading days afterwards, then subtracted the S&P 500 return over the same period.

| FDA outcome | Events | Mean abnormal return | Median abnormal return |
|---|---:|---:|---:|
| Approval | 12 | +17.7% | +8.8% |
| Complete response letter (CRL) | 3 | -13.7% | -15.5% |

Precigen outperformed the index by 125.9 percentage points in this window. That one observation helps explain why the mean approval return is twice the median. Using the two means gives a break-even approval probability of 43.6%. Using the medians raises it to 63.7%. With only three CRLs, the downside estimate is particularly uncertain.

[Notebook 01](notebooks/01_event_study_and_payoffs.ipynb) shows the distributions and both calculations. The [event data](data/biotech_event_returns.csv) includes the stock and benchmark returns for each decision.

## Cytokinetics

At a share price of `$60.32`, our approval and failure scenarios of `$71.19` and `$43.77` implied an approval probability of about 60.36%. Our presentation used 90% for the case. The gap depends on both price assumptions and the assessment of the drug.

[Notebook 02](notebooks/02_probability_gap_case_study.ipynb) reconciles the numbers with the presentation. The five individual checklist scores were unavailable, so I kept those fields blank and illustrated the scoring rule separately.

[Notebook 03](notebooks/03_position_sizing_sanity_checks.ipynb) varies the probability estimate while keeping both scenario prices fixed. It compares expected returns with an illustrative capped allocation. The [model notes](docs/catalyst_probability_model.md) cover the assumptions and the [limitations](docs/limitations.md) explain where the estimates are sensitive.

## Run locally

From the repository root in macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
jupyter notebook notebooks/
```

This reconstruction covers the biotech sleeve of the competition portfolio. The estimates are historical research assumptions and should not be used as investment advice.
