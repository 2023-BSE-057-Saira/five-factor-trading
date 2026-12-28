"""Five factors. Each returns +1 (bullish), -1 (bearish) or 0, using past data only."""
import numpy as np
import pandas as pd


def trend(df):
    """Price above or below its 200-day average."""
    return np.sign(df.Close - df.Close.rolling(200).mean())


def momentum(df):
    """Direction of the last 63 trading days (about 3 months)."""
    return np.sign(df.Close.pct_change(63))


def rsi(df):
    """Contrarian: oversold (RSI < 35) is bullish, overbought (> 65) bearish."""
    change = df.Close.diff()
    gain = change.clip(lower=0).ewm(alpha=1 / 14, min_periods=14).mean()
    loss = (-change.clip(upper=0)).ewm(alpha=1 / 14, min_periods=14).mean()
    value = 100 - 100 / (1 + gain / loss)
    return (value < 35).astype(int) - (value > 65).astype(int)


def volatility(df):
    """Calm market (20-day vol under its 1-year median) is bullish."""
    vol = df.Close.pct_change().rolling(20).std()
    return np.sign(vol.rolling(252).median() - vol)


def panic_absorption(df):
    """Our factor: on wide-range days, did price close near the high or the low?"""
    span = df.High - df.Low
    location = ((df.Close - df.Low) - (df.High - df.Close)) / span.replace(0, np.nan)
    relative = span / df.Close
    stormy = relative > relative.rolling(60).median()
    score = location.where(stormy).rolling(20, min_periods=5).mean()
    return (score > 0.1).astype(int) - (score < -0.1).astype(int)


FACTORS = {
    "trend": trend,
    "momentum": momentum,
    "rsi": rsi,
    "volatility": volatility,
    "panic_absorption": panic_absorption,
}
