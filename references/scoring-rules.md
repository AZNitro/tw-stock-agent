# Scoring Rules

## Goal
Convert mixed Taiwan market data into an interpretable research scorecard.

## Recommended Scores

### Trend Score
Signals:
- price above key moving averages
- rising highs and higher lows
- broad participation
- healthy volume confirmation

### Fundamental Score
Signals:
- revenue growth
- earnings momentum
- margin stability or expansion
- valuation not excessively stretched

### Catalyst Score
Signals:
- upcoming earnings
- guidance upgrades
- favorable disclosures
- positive sector or policy news

### Sentiment / Contrarian Score
Signals:
- crowded bullish consensus
- repeated hype language
- panic or euphoric headlines
- divergence between news tone and price action

### Risk Score
Signals:
- extreme valuation
- volume exhaustion
- narrow leadership
- weak follow-through
- negative divergence between price, volume, and news

## Decision Guidance

- If trend is strong but sentiment is crowded, raise caution.
- If fundamentals improve but price weakens, note divergence.
- If all sources align, confidence can be higher.
- If sources conflict, prefer an uncertainty label.

## Output Labels
- Strong bullish
- Bullish
- Neutral
- Caution
- Bearish

## Banini / Reverse Indicator Usage
Use as a modifier only.
- Do not let it override official data.
- Use it to warn about overheat, overcrowding, or crowd reversal risk.

## Maintenance Notes

- Keep labels consistent with `references/output-schema.md`.
- If score definitions change, update the English and Chinese README summaries at the same time.
