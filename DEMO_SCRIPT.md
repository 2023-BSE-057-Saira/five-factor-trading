# Demo script (about 2.5 minutes)

**0:00 Problem** (show README)
"Our system looks at five factors on the S&P 500 and decides to buy, sell or stay out,
with a reason for every trade. No real money is used."

**0:20 Factors** (show factors.py)
"Trend, momentum, RSI and volatility, plus panic absorption: on wide-range days,
did the price close near the high or the low? Each votes +1, 0 or -1."

**0:50 Rules** (show config.py)
"A score of 1 or more buys, -1 or less sells. We plan to risk 1% per trade with a
stop at two average true ranges. The month target is 2% and a 15% drawdown halts trading.
Costs are included."

**1:20 Run it** (run: python run.py)
"We made our choices on 2000 to 2013 and kept 2014 to 2018 unseen."

**1:40 One trade** (open results/trades_unseen.csv)
"Each row shows the entry reason, exit reason and profit or loss." Read one row aloud.

**2:00 Result** (show results/equity.png)
"Development made 27%. Unseen data lost 14.5% and hit our loss limit in 2015, while
buy and hold made 37%. We did not tune it afterwards. It has no proven edge and we would
not trade it. Next we would test more markets and a better rule for restarting after a halt."
