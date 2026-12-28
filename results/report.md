# Backtest report: S&P 500 index, daily

## Development period 2000-01-01 to 2013-12-31
| strategy | total_return_% | yearly_return_% | max_drawdown_% | sharpe | trades | win_rate_% | worst_trade_$ |
|---|---|---|---|---|---|---|---|
| 5-factor | 27.2 | 1.74 | -10.2 | 0.36 | 240 | 43.8 | -1295.0 |
| buy and hold | 27.0 | 1.73 | -56.8 | 0.19 | 0 | 0.0 | 0.0 |

Drawdown halt: never triggered

Monthly target +2%: reached in 25 of 168 months; best 2.7%, worst -3.2%.

### Profit by year
| year | return_% |
|---|---|
| 2000 | -5.8 |
| 2001 | 1.3 |
| 2002 | 1.7 |
| 2003 | 4.9 |
| 2004 | -1.3 |
| 2005 | -2.7 |
| 2006 | 6.5 |
| 2007 | -6.6 |
| 2008 | 6.4 |
| 2009 | 6.2 |
| 2010 | 3.1 |
| 2011 | 3.2 |
| 2012 | 0.2 |
| 2013 | 8.7 |

### Does each factor help? (remove one at a time)
| removed | total_return_% | max_drawdown_% | sharpe | trades |
|---|---|---|---|---|
| none | 27.2 | -10.2 | 0.36 | 240 |
| trend | -14.7 | -15.1 | -0.68 | 45 |
| momentum | 8.3 | -13.0 | 0.14 | 269 |
| rsi | 24.5 | -10.2 | 0.33 | 220 |
| volatility | 35.6 | -11.7 | 0.45 | 214 |
| panic_absorption | -15.1 | -15.5 | -0.61 | 47 |

## Unseen period 2014-01-01 to 2018-12-31
| strategy | total_return_% | yearly_return_% | max_drawdown_% | sharpe | trades | win_rate_% | worst_trade_$ |
|---|---|---|---|---|---|---|---|
| 5-factor | -14.5 | -3.09 | -15.3 | -0.86 | 43 | 27.9 | -1071.0 |
| buy and hold | 36.8 | 6.48 | -19.8 | 0.54 | 0 | 0.0 | 0.0 |

Drawdown halt: 2015-11-18

Monthly target +2%: reached in 1 of 60 months; best 2.2%, worst -3.3%.

### Profit by year
| year | return_% |
|---|---|
| 2014 | -4.0 |
| 2015 | -10.9 |
| 2016 | 0.0 |
| 2017 | 0.0 |
| 2018 | 0.0 |

### Does each factor help? (remove one at a time)
| removed | total_return_% | max_drawdown_% | sharpe | trades |
|---|---|---|---|---|
| none | -14.5 | -15.3 | -0.86 | 43 |
| trend | -14.9 | -15.4 | -0.77 | 54 |
| momentum | -14.3 | -15.2 | -0.87 | 42 |
| rsi | -14.4 | -15.5 | -0.84 | 46 |
| volatility | -13.9 | -15.1 | -0.89 | 37 |
| panic_absorption | -14.6 | -15.2 | -0.87 | 40 |

## Latest decision (2018-12-31): SELL
score -4: trend bearish, momentum bearish, rsi neutral, volatility bearish, panic_absorption bearish
