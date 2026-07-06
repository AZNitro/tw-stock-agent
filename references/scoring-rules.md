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

### Momentum Slope Score
A medium-term companion to the short-window Trend Score. Where Trend reacts to the
last few sessions, Momentum Slope reads the whole recent close series so a name that
is down over 5 days but up over 20+ days is not mislabeled (and vice versa).

Signals:
- sign and steepness of the ordinary-least-squares slope over the recent close series
  (e.g. the last ~20-24 daily closes), normalised by the mean price to a per-day drift
- agreement (or divergence) between the medium-term slope and the short-window trend
- neutral (no contribution) when the series is too short to be meaningful

Guidance:
- treat it as a complement to Trend, not a replacement — a modest weight is enough
- a positive slope with a weak short-window trend is a "still trending up, just paused"
  read; a negative slope with a strong short-window pop warns of a fading bounce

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
- If the short-window trend and the medium-term momentum slope disagree, prefer the
  slower medium-term read and note the divergence.
- If fundamentals improve but price weakens, note divergence.
- If all sources align, confidence can be higher.
- If sources conflict, prefer an uncertainty label.

## Output Labels
## 價值投資評級 (Value Investing Rating - Stock Decision Hand)

> **[A]–[E] 是「結構品質」分級，不是買/賣指令。** 它描述護城河與商業模式的**耐久度**，
> **不構成、也不得被當成**任何證券的買賣建議或委託訊號 —— 研究/教育用途。呈現時請用
> 品質語言（「結構穩健 / 結構脆弱」），**避免**寫成「該買 / 該賣 / 出場 / 避開」。
> A grade describes structural durability, not a trade instruction — present it as
> quality language, never as a buy/sell/exit call.

### [A] 傳世資產 (10年以上耐久)
- **標準**：極寬的護城河 + 極高的轉換成本/網絡效應 + 優秀的管理層資本配置。即便宏觀經濟動盪，其行業地位也不可動搖。

### [B] 核心配置 (5年以上耐久)
- **標準**：擁有明顯競爭優勢，但護城河尚未達到壟斷級別，或行業存在週期性波動，但長期趨勢向上。

### [C] 中期觀察 (1年以上)
- **標準**：基本面良好，但面臨短期逆風、護城河受挑戰，或估值過高需要時間消化。

### [D] 結構性衰退 (結構品質低)
- **標準**：護城河崩塌、主要產品被替代、管理層誠信存疑或資本配置混亂。

### [E] 極度脆弱 (結構品質最低)
- **標準**：財務造假風險、資不抵債、商業模式已被證偽、面臨毀滅性法律訴訟。

### ETF 註記
對 ETF 而言，「護城河」應理解為**指數方法論、規模/流動性、追蹤誤差與費用率**的可持續性，
而非單一公司的護城河。For an ETF, read "moat" as the durability of its index
methodology, scale/liquidity, tracking error, and expense ratio — not a single
company's moat.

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

### Structural isolation (a stronger rule than "please don't override")
"Do not let sentiment override official data" is easy to say and easy to break by
accident — a stray numeric nudge, a weight bump, and the crowd has quietly moved a
decision. A more robust posture is to make it *structurally impossible*:

- Let the sentiment / contrarian layer emit only a **categorical** stance
  (e.g. crowded / balanced / fearful / euphoric), **never a numeric score** that
  could be summed into a decision total. If it cannot produce a number, it cannot
  silently tilt a computed verdict.
- Read sentiment **only** as a bucketed, non-authoritative signal; feed it into the
  narrative and the risk warning, **not** into the trend/fundamental/valuation math.
- Surface the **divergence** between the crowd and the official read as its own
  labelled line (e.g. low / medium / high divergence) instead of blending it in —
  a high divergence is information for the reader, not an input to the score.

The point: "sentiment is auxiliary" is enforced most reliably by *what the layer is
allowed to output*, not by remembering to be careful. Keep it categorical and it
stays a warning layer by construction.

## Maintenance Notes

- Keep labels consistent with `references/output-schema.md`.
- If score definitions change, update the English and Chinese README summaries at the same time.
