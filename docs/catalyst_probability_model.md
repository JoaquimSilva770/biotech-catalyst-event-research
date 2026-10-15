# Catalyst Probability Model

Each catalyst is modelled as a two-outcome event:

```text
S = current price
A = approval scenario price
F = failure / CRL scenario price
P = market-implied approval probability
P* = model approval probability
```

The approval probability implied by the assumed scenario prices is:

```text
P = (S - F) / (A - F)
```

This is a two-scenario pricing weight conditional on `A` and `F`, with no discounting. It is not an independently observed approval forecast and does not separate risk premia from expectations.

The break-even approval probability can also be written in return space:

```text
breakeven p = abs(D) / (abs(U) + abs(D))
```

where:

- `U` is the upside return if approved
- `D` is the downside return if the event fails

The checklist structures the judgement behind the model probability estimate `P*`:

- endpoint strength
- safety
- regulatory classification
- CMC/manufacturing risk
- current standard of care

Each item is scored from 0 to 4, where lower is better. The deck logic used a baseline probability of 80%, an average score of 10, and a five percentage point probability adjustment for each point above or below that average.

The final edge is:

```text
edge = P* - P
```

That edge is only useful if the scenario prices and downside are realistic.

## Cytokinetics Source Inputs

The source is *Platypus Partners Final Presentation*, page 11 for the scoring rule and page 12 for the Cytokinetics case. The case reports `S = $60.32`, `A = $71.19`, `F = $43.77` and `P* = 90%`, but does not give the five numeric checklist scores. The CSV preserves the reported 90% and leaves the score fields missing. The valuation, probability chart and case-specific sizing diagnostic all use that reported probability.

Recalculating from the displayed prices gives `P = 60.3574%` and a gap of `29.6426` percentage points. The slide reports `60.37%` and `29.63` percentage points. Both reported and recalculated figures are shown in the notebook; the displayed prices are not changed to force an exact match.

The separate checklist sensitivity table uses illustrative total scores. A total of 6 gives 100% under the bounded formula, while 8 gives 90%. Neither total establishes the missing item-level scores. The 100% boundary is a consequence of the scoring rule, not evidence of certain approval or a Cytokinetics forecast.
