"""Every tunable number lives here."""
DATA_FILE = "data/sp500.csv"

DEV_START, DEV_END = "2000-01-01", "2013-12-31"    # used to make choices
TEST_START, TEST_END = "2014-01-01", "2018-12-31"  # unseen until the final run

ENTRY_SCORE = 1          # chosen on development data only (tried 1, 2, 3)
CAPITAL = 100_000.0
RISK_PER_TRADE = 0.01    # planned loss at the stop: 1% of equity
STOP_ATR = 2.0           # stop distance in average true ranges
MAX_LEVERAGE = 1.0       # never borrow to buy more
MONTHLY_TARGET = 0.02    # after +2% in a month, stop for that month
MAX_DRAWDOWN = 0.15      # overall limit: 15% below the peak halts trading
COST_PER_SIDE = 0.0005   # 5 basis points for fees plus slippage
SHORT_FEE_YEARLY = 0.005
