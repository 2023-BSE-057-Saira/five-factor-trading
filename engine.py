"""Combines the factors into BUY, SELL or STAY OUT, with a reason."""
import pandas as pd

from factors import FACTORS


def build_signals(df, entry_score, names=tuple(FACTORS)):
    votes = pd.DataFrame({n: FACTORS[n](df) for n in names}).fillna(0).astype(int)
    score = votes.sum(axis=1)
    side = (score >= entry_score).astype(int) - (score <= -entry_score).astype(int)
    return votes, score, side


def explain(vote_row, score):
    words = {1: "bullish", -1: "bearish", 0: "neutral"}
    parts = ", ".join(f"{name} {words[v]}" for name, v in vote_row.items())
    return f"score {score:+d}: {parts}"
