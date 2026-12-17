# Event window and payoffs

I used 15 FDA decisions between March and September 2025. The [return table](../data/biotech_event_returns.csv) records the trading day of the event, the previous close and the close five trading days later.

```text
stock return    = adjusted close at t+5 / adjusted close at t-1 - 1
abnormal return = stock return - S&P 500 return over the same dates
```

For example, Precigen gained 125.95% while the benchmark gained about 0.06%. Its abnormal return of 125.89% is large enough to move the approval mean substantially.

[Notebook 01](../notebooks/01_event_study_and_payoffs.ipynb) groups the individual abnormal returns by FDA outcome and calculates the mean and median in each group. It uses the event rows for these calculations. The three summary fields at the end of the first CSV row come from the original spreadsheet and are excluded from the calculation.

For a positive approval payoff and negative CRL payoff, the break-even probability is the absolute loss divided by the sum of the gain and the absolute loss. I compare the mean and median scenarios because they give different answers in this sample.
