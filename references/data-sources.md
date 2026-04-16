# Data Sources

## Primary Sources

### TWSE OpenAPI
Use as the official source of truth for Taiwan-listed market data.
Typical data types:
- daily price and volume
- index and market breadth
- margin trading / short selling
- P/E, P/B, dividend yield
- disclosures and announcements
- corporate governance items

### TPEX / MOPS
Use for OTC coverage and financial disclosure support.
Typical data types:
- OTC price and volume
- company filings
- financial statements
- revenue reports

### Yahoo Finance
Use for market narrative and analyst expectation context.
Typical data types:
- quote snapshot
- analyst estimates
- price targets
- upgrades / downgrades
- peer comparison
- news headlines

### Web Search / News
Use for fresh catalysts and event-driven context.
Typical data types:
- recent news stories
- company announcements
- sector news
- macro headlines
- repeated narrative themes

### Contrarian / Reverse Indicator
Use as an auxiliary sentiment layer.
Typical data types:
- hype intensity
- crowding / consensus
- panic behavior
- reverse-risk warnings

## Source Priority

1. Official exchange data
2. Company filings / disclosures
3. Yahoo Finance narrative data
4. Fresh news and web results
5. Contrarian sentiment signals

## Notes

- Never treat sentiment as truth.
- Always label freshness when available.
- If Yahoo or news pages are incomplete, note the limitation.
- Keep the source order aligned with `SKILL.md` and the README files when you change the analysis workflow.
