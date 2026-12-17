# Catalyst Probability Model

I model the decision with two possible share prices.

```text
S = current price
A = approval scenario price
F = failure / CRL scenario price
P = market-implied approval probability
P* = model approval probability
```

Solving for the weight on the approval scenario gives

```text
P = (S - F) / (A - F)
```

This is a two-scenario pricing weight conditional on `A` and `F`, with no discounting. It is not an independently observed approval forecast and does not separate risk premia from expectations.

The same calculation works with an upside return and a downside return.

```text
breakeven p = abs(D) / (abs(U) + abs(D))
```

Here `U` is the positive return on approval and `D` is the negative return on failure.

The checklist behind `P*` covers five factors.

- endpoint strength
- safety
- regulatory classification
- CMC/manufacturing risk
- current standard of care

Each item is scored from 0 to 4, where lower is better. The presentation used a baseline probability of 80%, an average score of 10, and a five percentage point probability adjustment for each point above or below that average.

I measure the probability gap in the same units as the two probabilities.

```text
edge = P* - P
```

For example, 0.90 minus 0.60 is a gap of 30 percentage points. The expected share return also depends on the distance between the two scenario prices.

## Cytokinetics Source Inputs

The source is *Platypus Partners Final Presentation*, page 11 for the scoring rule and page 12 for the Cytokinetics case. The case reports `S = $60.32`, `A = $71.19`, `F = $43.77` and `P* = 90%`, but does not give the five numeric checklist scores. The CSV preserves the reported 90% and leaves the score fields missing. The valuation, probability chart and case-specific sizing diagnostic all use that reported probability.

Recalculating from the displayed prices gives `P = 60.3574%` and a gap of `29.6426` percentage points. The slide reports `60.37%` and `29.63` percentage points. The notebook shows both calculations side by side.

The separate checklist sensitivity table uses illustrative total scores. A total of 6 gives 100% under the bounded formula, while 8 gives 90%. Neither total establishes the missing item-level scores. The formula caps the output at 100%. This ceiling does not establish certainty of approval.
