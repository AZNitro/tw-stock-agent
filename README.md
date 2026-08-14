

# Taiwan Stock Analysis Agent

A structured AI agent for analyzing Taiwan equities using official exchange data, market narrative sources, web/news search, and optional contrarian sentiment signals.

## Current Status

This repository currently provides:
- documentation for the analysis workflow
- reference material for data sources, output structure, and scoring rules
- placeholder Python helpers for future TWSE, Yahoo Finance, and news integrations

The scripts in `scripts/` are intentionally minimal starting points. They are not yet production-grade data collectors.

## Purpose

This agent is designed for:
- Taiwan stock analysis
- Market and sector monitoring
- Single-stock deep dives
- Watchlist comparison
- Daily pre-market and post-market summaries
- Event-driven analysis

It is intended for **research and decision support**, not for autonomous trading.

## Repository Layout

- `README.md` and `README_zh.md`: project overview in English and Chinese
- `SKILL.md`: agent instructions and response framework
- `references/`: source, schema, and scoring notes
- `scripts/`: lightweight Python placeholders for future data connectors

## Quick Start

1. Read `SKILL.md` to understand the analysis workflow.
2. Review `references/data-sources.md` for source priority.
3. Review `references/output-schema.md` and `references/scoring-rules.md` before wiring automation.
4. Replace the placeholder scripts in `scripts/` with real fetchers when you are ready to implement data collection.

## Core Data Sources

### 1. TWSE OpenAPI
Official Taiwan Stock Exchange data for:
- price and volume
- market index data
- margin trading and short selling
- valuation metrics
- disclosures and announcements
- corporate governance data

### 2. TPEX / MOPS
Supplementary data for:
- OTC-listed companies
- financial statements
- revenue trends
- corporate filings

### 3. Yahoo Finance
Used for:
- quote snapshots
- analyst estimates
- target prices
- peer comparison
- news headlines
- market narrative context

### 4. Web Search / News Crawling
Used to collect:
- fresh financial news
- company-specific catalysts
- macro / sector developments
- public announcements
- event-driven context

### 5. Contrarian Sentiment / Reverse Indicator
Optional auxiliary signal inspired by Banini-style contrarian analysis.
Used to detect:
- crowded consensus
- hype / overreaction
- panic behavior
- reverse-risk situations

This is a **supporting signal only**, not the core decision layer.

### 6. Stock Decision Hand
Integrates a senior value investing and moat analysis framework.
Used to analyze:
- long-term intrinsic value
- moat depth and trend changes
- business model antifragility
- A-E long-term investment ratings

## Agent Architecture

The agent is organized into six layers:

### 1. Query Orchestration
Responsible for:
- understanding the request
- normalizing tickers
- deciding the time horizon
- selecting the appropriate report type

### 2. Data Acquisition
Responsible for:
- fetching TWSE data
- fetching Yahoo Finance data
- collecting news and web results
- optionally loading sentiment signals

### 3. Normalization
Responsible for:
- aligning tickers
- unifying dates and units
- cleaning duplicated sources
- standardizing currencies and formats

### 4. Feature Extraction
Responsible for:
- trend analysis
- volume anomalies
- valuation features
- earnings / revenue momentum
- news intensity
- sentiment / contrarian flags

### 5. Scoring and Reasoning
Responsible for:
- trend score
- fundamental score
- catalyst score
- risk score
- uncertainty score
- final qualitative interpretation

### 6. Output Generation
Responsible for:
- markdown reports
- structured JSON output
- watchlist tables
- daily market summaries
- risk warnings

## Recommended Workflow

1. Normalize the user request
2. Fetch official market data first
3. Add Yahoo Finance context
4. Collect relevant news and web results
5. Apply optional contrarian sentiment signals
6. Synthesize the evidence
7. Generate a concise and source-aware report

## What the Agent Should Output

A good report should include:
- ticker and company name
- market snapshot
- price / volume context
- fundamentals and valuation
- analyst expectations
- recent news catalysts
- contrarian risk signal
- risks and uncertainties
- final interpretation

## Suggested Output Structure

### Single Stock Report
- Snapshot
- Market View
- Official Data
- Catalysts
- Risks
- Contrarian View
- Conclusion

### Watchlist Comparison
- ticker
- trend
- valuation
- earnings momentum
- news intensity
- sentiment / contrarian score
- risk rating
- final note

### Market / Sector Report
- macro context
- sector strength
- leading names
- breadth
- liquidity
- risk factors
- conclusion

## Usage Examples

### Single Stock
```text
Analyze 2330.TW using TWSE, Yahoo Finance, news, and contrarian sentiment.
```

### Comparison
```text
Compare 2330.TW, 2454.TW, and 2317.TW in terms of valuation, fundamentals, news, and risk.
```

### Market Summary
```text
Summarize today’s Taiwan market and highlight sector rotation and contrarian warnings.
```

### Watchlist
```text
Analyze this watchlist: 2330.TW, 2454.TW, 2317.TW, 2303.TW.
```

## Design Principles

- Prefer official data over narrative sources
- Use Yahoo Finance as a context layer, not truth source
- Treat news as catalyst context
- Treat contrarian signals as auxiliary risk indicators
- Separate facts from interpretation
- Be explicit when data is incomplete
- Avoid overly confident buy/sell language

## Limitations

- Yahoo pages may fail or render partially
- News sources may be duplicated across outlets
- Contrarian signals can be noisy
- Real-time certainty is not guaranteed
- This agent does not replace risk management or backtesting

## Future Extensions

Possible future modules:
- cache layer
- structured JSON schema
- sector rotation engine
- backtesting hooks
- alerting / cron support
- OTC-specific mode
- small-cap risk mode

## Development Notes

- Prefer official exchange data over narrative sources when the two disagree.
- Keep factual observations separate from interpretation in future implementations.
- If you add a real fetch layer, document its dependencies and update the output schema at the same time.

## License

MIT
