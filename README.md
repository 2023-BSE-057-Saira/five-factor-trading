# 5-Factor Trading Decision System

Decides BUY, SELL or STAY OUT on the S&P 500 index from five factors, gives a reason
for every trade, and backtests it with costs and loss limits. No real money.

## Setup (Python 3.10+)
    pip install -r requirements.txt
    python run.py        # writes results/report.md, trade CSVs, equity.png
    python -m pytest     # look-ahead, position size and trade-reason checks

## Files
| File | Purpose |
|---|---|
| config.py | all settings |
| factors.py | the five factors |
| engine.py | score, decision, reason |
| backtest.py | entries, exits, sizing, limits, costs |
| run.py | report and chart |

Data: `data/sp500.csv`, daily S&P 500 1999-2018 (Yahoo Finance data as bundled in the
Python `arch` package).
