"""Runs the backtest and writes results/ (report, trades, chart)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import config as cfg
from backtest import run
from engine import build_signals, explain
from factors import FACTORS


def stats(curve, trades):
    daily = curve.pct_change().fillna(curve.iloc[0] / cfg.CAPITAL - 1)
    years = len(curve) / 252
    total = curve.iloc[-1] / cfg.CAPITAL - 1
    peak = curve.cummax().clip(lower=cfg.CAPITAL)
    return {
        "total_return_%": round(100 * total, 1),
        "yearly_return_%": round(100 * ((1 + total) ** (1 / years) - 1), 2),
        "max_drawdown_%": round(100 * (curve / peak - 1).min(), 1),
        "sharpe": round(daily.mean() / daily.std() * 252 ** 0.5, 2) if daily.std() else 0.0,
        "trades": len(trades),
        "win_rate_%": round(100 * (trades.pnl > 0).mean(), 1) if len(trades) else 0.0,
        "worst_trade_$": round(trades.pnl.min(), 0) if len(trades) else 0.0,
    }


def by_period(curve, freq):
    ends = curve.resample(freq).last()
    return ends / ends.shift(1).fillna(cfg.CAPITAL) - 1


def table(rows):
    cols = list(rows[0])
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    return "\n".join(lines + ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows])


def main():
    df = pd.read_csv(cfg.DATA_FILE, index_col=0, parse_dates=True)
    periods = {"development": (cfg.DEV_START, cfg.DEV_END),
               "unseen": (cfg.TEST_START, cfg.TEST_END)}
    out = ["# Backtest report: S&P 500 index, daily"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 7))

    for ax, (label, (start, end)) in zip(axes, periods.items()):
        curve, trades, halted = run(df, start, end)
        hold = df.Close.loc[start:end] / df.Close.loc[start:end].iloc[0] * cfg.CAPITAL
        trades.to_csv(f"results/trades_{label}.csv", index=False)
        out += [f"\n## {label.title()} period {start} to {end}",
                table([{"strategy": "5-factor", **stats(curve, trades)},
                       {"strategy": "buy and hold", **stats(hold, pd.DataFrame())}]),
                f"\nDrawdown halt: {halted.date() if halted is not None else 'never triggered'}"]
        monthly = by_period(curve, "ME")
        out += [f"\nMonthly target +{cfg.MONTHLY_TARGET:.0%}: reached in "
                f"{(monthly >= cfg.MONTHLY_TARGET).sum()} of {len(monthly)} months; "
                f"best {monthly.max():.1%}, worst {monthly.min():.1%}.",
                "\n### Profit by year",
                table([{"year": d.year, "return_%": round(100 * r, 1)}
                       for d, r in by_period(curve, "YE").items()])]
        monthly.rename("return").to_csv(f"results/monthly_{label}.csv")
        ax.plot(curve, label="5-factor")
        ax.plot(hold, label="buy and hold", alpha=0.6)
        ax.set_title(label)
        ax.legend()

        rows = []
        for dropped in [None, *FACTORS]:
            names = tuple(n for n in FACTORS if n != dropped)
            c, t, _ = run(df, start, end, names=names)
            s = stats(c, t)
            rows.append({"removed": dropped or "none", **{k: s[k] for k in
                        ("total_return_%", "max_drawdown_%", "sharpe", "trades")}})
        out += ["\n### Does each factor help? (remove one at a time)", table(rows)]

    votes, score, side = build_signals(df, cfg.ENTRY_SCORE)
    decision = {1: "BUY", -1: "SELL", 0: "STAY OUT"}[int(side.iloc[-1])]
    out += [f"\n## Latest decision ({df.index[-1].date()}): {decision}",
            explain(votes.iloc[-1], score.iloc[-1])]
    fig.tight_layout()
    fig.savefig("results/equity.png", dpi=120)
    with open("results/report.md", "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
