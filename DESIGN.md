# Design note

**Product and market:** S&P 500 index (US stocks), daily. Treated as a proxy for an index fund.

**Factors** (each votes +1, 0 or -1; equal weights)
| Factor | Why we chose it |
|---|---|
| Trend (200-day average) | avoid fighting the long-term direction |
| Momentum (63 days) | recent moves often persist |
| RSI (14) | counterweight when a move looks stretched |
| Volatility (20 days vs 1-year median) | turbulent markets carry more risk |
| Panic absorption (own factor) | on wide-range days, closing near the high suggests buyers absorbed the selling. Idea suggested by our AI assistant, adapting close-location indicators to stormy days only |

**Rules:** score >= 1 buy, <= -1 sell short, 0 stay out. Signal at one close, fill at the next
close. Exit on signal change, 2 x ATR stop, +2% month target, or 15% drawdown halt.
Size for a planned 1% loss at the stop, no leverage. Costs 0.05% per side plus short fee.

**Did each factor help?** In development, removing trend or panic absorption turned +27% into about -15%, and removing momentum cut it to +8%. RSI added little and volatility slightly hurt. In the unseen period every variant lost about 14%.

**Honest result:** development (2000-2013) +27.2%, max drawdown -10.2%. Unseen (2014-2018)
-14.5%, halted in November 2015; buy and hold made +36.8%. **The system has no proven edge
and should not be traded.** The entry score was picked from 1, 2, 3 on development data only,
and 2 and 3 both lost there, so the good development result is fragile. Removing factors in
the unseen period changed little, so we cannot claim any factor helped there.

**Limits:** data ends 2018; one market; stops can fill worse than planned (close-only limits
can overshoot too, worst trade lost 1.08% against the 1% plan); many opening prices before 2006 just repeat the previous close, which
understates gap losses in development; the drawdown halt is permanent.

**Left out (time):** machine learning, weight optimisation, several markets, live data, a web
app. With little time, a small system we can explain and test was the better choice.

**AI log**
- Used AI (Claude) for: factor selection, code, tests, backtest and this draft.
- What went wrong: the AI's first entry score of 2 lost 15% on development data.
- Changed or rejected: entry score 2 rejected in favour of 1.
- Our own checks and changes: (team to add)
