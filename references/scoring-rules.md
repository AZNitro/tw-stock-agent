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
## 價值投資評級 (Value Investing Rating - Stock Decision Hand)

### [A] 傳世資產 (10年以上長期持有)
- **標準**：極寬的護城河 + 極高的轉換成本/網絡效應 + 優秀的管理層資本配置。即便宏觀經濟動盪，其行業地位也不可動搖。

### [B] 核心配置 (5年以上長期持有)
- **標準**：擁有明顯競爭優勢，但護城河尚未達到壟斷級別，或行業存在週期性波動，但長期趨勢向上。

### [C] 中期觀察 (1年以上持有)
- **標準**：基本面良好，但面臨短期逆風、護城河受挑戰，或估值過高需要時間消化。適合波段操作或密切追蹤。

### [D] 結構性衰退 (找機會賣出)
- **標準**：護城河崩塌、主要產品被替代、管理層誠信存疑或資本配置混亂。

### [E] 極度危險 (盡快賣出/避開)
- **標準**：財務造假風險、資不抵債、商業模式已被證偽、面臨毀滅性法律訴訟。

## 輸出標籤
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
