"""Day-by-day simulation. A signal from day t's close is filled at day t+1's close."""
import pandas as pd

import config as cfg
from engine import build_signals, explain
from factors import FACTORS


def average_true_range(df, days=14):
    prev = df.Close.shift(1)
    tr = pd.concat([df.High - df.Low, (df.High - prev).abs(), (df.Low - prev).abs()], axis=1)
    return tr.max(axis=1).rolling(days).mean()


def position_size(equity, price, stop_distance):
    """Units such that hitting the stop loses RISK_PER_TRADE, capped by leverage."""
    by_risk = equity * cfg.RISK_PER_TRADE / stop_distance
    by_cash = equity * cfg.MAX_LEVERAGE / (price * (1 + cfg.COST_PER_SIDE))
    return min(by_risk, by_cash)


def run(df, start, end, entry_score=cfg.ENTRY_SCORE, names=tuple(FACTORS)):
    """Returns (daily equity, trade list, halt date or None)."""
    votes, score, side = build_signals(df, entry_score, names)
    atr = average_true_range(df)
    dates = df.loc[start:end].index
    cash, pos, trades, curve = cfg.CAPITAL, None, [], {}
    peak = month_base = last_equity = cfg.CAPITAL
    month, month_done, halted = None, False, None

    def close(date, price, why):
        nonlocal cash, pos
        cost = abs(pos["units"]) * price * cfg.COST_PER_SIDE
        cash += pos["units"] * price - cost
        pnl = pos["units"] * (price - pos["entry"]) - cost - pos["costs"]
        trades.append({"entry_date": pos["date"], "exit_date": date,
                       "side": "BUY" if pos["units"] > 0 else "SELL",
                       "entry": round(pos["entry"], 2), "exit": round(price, 2),
                       "pnl": round(pnl, 2), "entry_reason": pos["reason"],
                       "exit_reason": why})
        pos = None

    for date in dates:
        i = df.index.get_loc(date)
        bar, y = df.iloc[i], i - 1          # y = yesterday, the only signal we may use
        if (date.year, date.month) != month:
            month, month_base, month_done = (date.year, date.month), last_equity, False

        if pos:
            long = pos["units"] > 0
            if pos["units"] < 0:
                fee = -pos["units"] * bar.Close * cfg.SHORT_FEE_YEARLY / 252
                cash -= fee
                pos["costs"] += fee
            stop = pos["stop"]
            if (bar.Low <= stop) if long else (bar.High >= stop):
                fill = min(bar.Open, stop) if long else max(bar.Open, stop)  # gaps fill worse
                close(date, fill, "stop-loss hit")
            elif side.iat[y] != (1 if long else -1):
                close(date, bar.Close, "signal ended: " + explain(votes.iloc[y], score.iat[y]))
        elif side.iat[y] != 0 and not month_done and not halted:
            distance = cfg.STOP_ATR * atr.iat[y]
            direction = int(side.iat[y])
            units = direction * position_size(cash, bar.Close, distance)
            cost = abs(units) * bar.Close * cfg.COST_PER_SIDE
            cash -= units * bar.Close + cost
            pos = {"date": date, "entry": bar.Close, "units": units, "costs": cost,
                   "stop": bar.Close - direction * distance,
                   "reason": explain(votes.iloc[y], score.iat[y])}

        equity = cash + (pos["units"] * bar.Close if pos else 0)
        peak = max(peak, equity)
        hit_target = equity / month_base - 1 >= cfg.MONTHLY_TARGET
        hit_limit = not halted and equity / peak - 1 <= -cfg.MAX_DRAWDOWN
        if hit_limit:
            halted = date
        if pos and (hit_limit or hit_target or date == dates[-1]):
            why = ("max drawdown limit" if hit_limit
                   else "monthly target reached" if hit_target else "end of test")
            close(date, bar.Close, why)
            equity = cash
        month_done = month_done or hit_target
        curve[date] = last_equity = equity

    return pd.Series(curve), pd.DataFrame(trades), halted
