# From the event study to a position

For the UK Investment Competition I looked at biotech companies with FDA decisions due during the investment window. I used the [event study](event_study_method.md) to compare the size of gains and losses around earlier decisions.

For each candidate the question was how much the share price already reflected the prospect of approval. I set an approval price and a failure price, solved for the probability consistent with the current share price, then compared it with our assessment of the drug.

For Cytokinetics the probability gap was about 29.6 percentage points. The sensitivity of the result to the two prices matters because changing the failure price changes the probability implied by the market even if our assessment of the drug stays the same.

In the Python [sizing example](../notebooks/03_position_sizing_sanity_checks.ipynb), a gap of five percentage points or less gives zero weight. Above that the weight increases linearly, subject to a 10% cap. Those settings illustrate the rule. The notebook does not reconstruct the portfolio's actual weights.
