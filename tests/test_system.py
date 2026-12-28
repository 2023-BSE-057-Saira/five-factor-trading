import pandas as pd

import config as cfg
from backtest import position_size, run
from engine import build_signals

df = pd.read_csv(cfg.DATA_FILE, index_col=0, parse_dates=True)


def test_no_look_ahead():
    """Cutting off the future must not change past signals."""
    full = build_signals(df, 2)[2]
    for n in (500, 1500, 3000):
        assert build_signals(df.iloc[:n], 2)[2].equals(full.iloc[:n])


def test_position_size_respects_limits():
    units = position_size(100_000, 2000, 50)
    assert units * 50 <= 100_000 * cfg.RISK_PER_TRADE + 1e-6
    assert units * 2000 <= 100_000 * cfg.MAX_LEVERAGE


def test_every_trade_has_reasons():
    trades = run(df, cfg.DEV_START, cfg.DEV_END)[1]
    assert trades.entry_reason.str.len().gt(0).all()
    assert trades.exit_reason.str.len().gt(0).all()
