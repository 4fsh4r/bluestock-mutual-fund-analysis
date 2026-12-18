# Daily NAV Return Distribution Validation

- Formula: daily_return = NAV_t / NAV_(t-1) - 1
- Schemes analysed: 40
- Observed daily-return observations: 45,960
- Mean daily return: 0.063105%
- Median daily return: 0.034021%
- Daily volatility: 1.029041%
- 1st percentile: -2.598194%
- 99th percentile: 2.761652%
- Minimum: -5.810201%
- Maximum: 6.471309%
- Negative days: 45.4961%
- Positive days: 54.4909%
- Absolute moves above 5%: 9
- Absolute moves above 10%: 0

**Validation:** PASS — no daily return beyond ±10% was observed in the supplied series. Nine moves exceeded ±5% and should be reviewed, not silently deleted.

The calculations use consecutive observed NAV dates. Calendar-filled weekend/holiday rows are excluded from the return distribution to avoid artificial zero-return observations. Per-scheme results are exported to `data/processed/daily_return_distribution_by_scheme.csv`.

Risk-free rate is assumed to be zero for Sharpe/Sortino examples. Annualisation uses 252 trading days. These metrics are educational, not investment advice.
