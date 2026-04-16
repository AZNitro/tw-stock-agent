# Output Schema

## Single Stock Report

```yaml
ticker: "2330.TW"
company_name: "Taiwan Semiconductor Manufacturing Company Limited"
market: "TWSE"
report_type: "single_stock"
summary:
  trend: "bullish | neutral | bearish"
  confidence: "low | medium | high"
  verdict: "short sentence"
market_snapshot:
  price: "number or string"
  change: "number or string"
  volume: "number or string"
  valuation:
    pe: "number or string"
    pb: "number or string"
    dividend_yield: "number or string"
official_data:
  price_action: []
  disclosures: []
  margin_short: []
  financials: []
market_narrative:
  analyst_targets: []
  estimate_trends: []
  peer_comparison: []
news:
  headlines: []
  catalysts: []
contrarian_view:
  hype_level: "low | medium | high"
  crowdedness: "low | medium | high"
  risk_note: "string"
risks: []
conclusion:
  text: "string"
  caveat: "string"
```

## Watchlist Comparison

Required fields:
- ticker
- company name
- trend
- valuation
- earnings momentum
- news intensity
- contrarian score
- risk rating
- final note

## Market / Sector Report

Required fields:
- macro context
- sector strength
- top names
- breadth
- liquidity
- risk factors
- conclusion

## Notes

- Keep the schema minimal enough to support partial-data reports.
- If a source is unavailable, omit the field or mark it clearly as unavailable rather than inventing a value.
- Update this file together with `README.md`, `README_zh.md`, and `SKILL.md` when the reporting format changes.
