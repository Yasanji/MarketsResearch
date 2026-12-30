# Clarification 10.2: panel tests, log scales and a global-move control

Written 28 December 2026, after clarification 10.1 and before any price data for the markets admitted under Amendment 10 have been downloaded. Author name withheld for review.

## 0. What has already been seen (disclosure)

On 28 December 2026 two checks were run on the five seen markets only (`a10_step0b_panel_checks.py`):

- With date fixed effects, the pooled five-market Threshold coefficient falls from −0.265 (t −3.35) to −0.092 (t −1.89), and about 70% of the variance of the Threshold signal is common across markets on the same day (`merged_dateFE.csv`).
- Pooling the UK, Germany, Canada and Australia, controlling for the US equity-minus-bond move on the same and the previous day leaves Threshold at −0.245 (t −4.60, against −0.233, t −2.73, without it) and removes Calendar (0.002, t 0.05) (`merged_usnorm.csv`).

The tests below were chosen knowing these results. On the five seen markets they are exploratory. On the new markets they are registered here before any data.

## 1. Changes to the primary tests

1. **H3.** The state variable is z(log RV): the log of realised volatility over the previous 22 trading days, standardised by its own expanding mean and standard deviation (at least 252 days). z(RV) in levels is reported as a check.
2. **H5.** Pension assets enter as log(pension assets / GDP). The level is reported as a check.

Nothing else in Section 4 of Amendment 10 changes. The Romano–Wolf family stays H1 to H4.

## 2. Added checks (Section 5 of Amendment 10)

1. **Date fixed effects.** The H1 and H2 pooled regressions with a fixed effect for each calendar date, on dates with at least two markets. The coefficient then measures drift specific to a market relative to the others on the same day. Markets close at different times, so this is reported with that caveat.
2. **Pension assets inside the panel.** The H1 regression with Threshold × log(pension assets / GDP), demeaned across admitted markets, added. Prediction: negative. Repeated with log(stock market capitalisation / GDP) × Threshold alongside (World Bank, same year as the pension data).
3. **Mean-group estimate.** Each market's H1 coefficient estimated separately (Newey–West), then averaged with equal weights; the standard error is the cross-market standard deviation divided by the square root of the number of markets.
4. **Global-move control.** The H1 and H2 pooled regressions with two added controls, each with a market-specific coefficient: the US equity-minus-bond return on the date of the local next-day return, and the US equity-minus-bond return on the local signal day. These are known only after the local close, so the test is about inference, not forecasting.
5. **Shape of impact.** The Threshold signal replaced by sign(Threshold) × |Threshold|^½, scaled to the same standard deviation, and compared with the linear version by the difference in R² (both reported; no prediction).
6. **Market capitalisation in Section 6.6** enters as log(stock market capitalisation / GDP).

## 3. Unchanged

Market list, data rules (with clarification 10.1), signals, windows, H1, H2, H4 and the multiple-testing rule.
