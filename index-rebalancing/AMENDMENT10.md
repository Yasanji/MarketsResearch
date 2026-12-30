# Amendment 10: an extended panel of local ETF markets

Written 28 December 2026, before any price data for the markets in Section 2 have been downloaded. Author name withheld for review.

## 0. What has already been seen (disclosure)

- Every result for the US, UK, Germany, Canada and Australia under Amendments 4 to 8, and the rough run of most Amendment 9 tests on those markets (15 October 2026). These five markets are **not** part of the confirmatory tests below.
- On 28 December 2026 the five markets were re-run on two bond-return bases (with and without carry) to reconcile the two SSRN papers (`merged_reconcile.csv`). No result in that run concerns a market in Section 2.
- The break test after March 2023 with all coefficients free was run on the five markets (pooled Threshold change +0.377, t 2.62). The choice of break test in 4.3 is made knowing this.
- Amendment 4.3 checked official 10-year yields for Japan, Sweden and Switzerland against traded bond series and rejected them. That check used bond returns only; no equity return for these markets has been computed.

## 1. Question

Do local rebalancing signals predict next-day local equity-minus-bond returns in markets not yet studied, is the effect larger when volatility is high, and did it weaken after March 2023?

## 2. Candidate markets

Developed markets with a main equity index and a government bond market, not yet studied: **Japan, Switzerland, Sweden, Norway, Denmark, France, Netherlands, Belgium, Italy, Spain, Austria, Finland, Ireland, Korea, Hong Kong, Singapore and New Zealand.** A candidate enters only if it meets every rule in Section 3. Markets that fail are listed with the reason. No market is added or dropped for any other reason.

## 3. Data rules, applied before any equity return is computed

1. **Bond leg.** A government bond ETF listed on the local exchange, in local currency, holding the country's own government bonds (all maturities, or maturities above five years). Listed on or before 1 January 2013 and still trading on 30 September 2026. Where several qualify, the one with the largest assets under management on the issuer's website is used, chosen before prices are downloaded. Tickers and sources are recorded in `RESULTS_LOG.md` before any price is downloaded.
2. **Liquidity.** Over 2013 to September 2026, at most 10% of trading days with a zero close-to-close return and no gap longer than ten trading days. Checked on the bond ETF only.
3. **Equity leg.** The main local equity index from Yahoo Finance (price index), covering the same period. Equity returns, signals and regressions are not computed for any market until every market's inclusion under rules 1 and 2 has been recorded.
4. **Return basis.** Equity: price index. Bond: the ETF price adjusted for splits but not for distributions, so that both legs exclude income, as in Amendment 4.4. The bond ETF adjusted for distributions is used as a check.

## 4. Design

1. **Signals, controls and timing** as in Amendments 4, 5 and 7: Threshold signal averaged over bands 0% to 2.5%; Calendar signal reset at month-end; last-week indicator; momentum; current return; lagged US Threshold and US Calendar in the last week from the last US close before the local close.
2. **Windows.** Main window: from the first date with a year of data for momentum (no earlier than 1 January 2014) to 17 March 2023. Full window: to 30 September 2026.
3. **Primary tests** (pooled across admitted markets, market-specific constants and controls, common signal coefficients, standard errors clustered by date):
   - **H1.** Threshold coefficient, main window. Prediction: negative.
   - **H2.** Calendar × last week coefficient, main window. Prediction: negative.
   - **H3. State dependence.** Full window, adding Threshold × z(RV), where RV is local realised volatility over the previous 22 trading days and z standardises it by its own expanding mean and standard deviation (at least 252 days of history). Prediction: negative interaction.
   - **H4. Change after March 2023.** Full window, every coefficient (signals, controls and constants) interacted with an indicator for dates from 20 March 2023. Test on the Threshold interaction. Prediction: positive (weaker effect). Chosen over the fixed-controls version of Amendment 4.6.2, which is reported as a check.
   - **H5. Mechanism across markets.** Each admitted market's main-window Threshold coefficient regressed on funded pension assets as a share of GDP (OECD *Pension Markets in Focus*, the 2025 edition, end-2024 values; the nearest available year if a market is missing). Prediction: negative slope. Run on the new markets (primary) and on all markets including the five seen (secondary). The p-value is from a permutation of pension assets across markets, 9,999 draws.
4. **Multiple testing.** Romano–Wolf step-down over H1 to H4 from a joint wild bootstrap by date (Rademacher weights, B = 1,999, seed 20261228). Holm adjustment over H1 to H5 reported alongside. A hypothesis is supported if its adjusted p-value is below 0.05 and the sign matches the prediction.
5. **Single markets** (secondary): Newey–West, with the existing lag rule and pass rule.

## 5. Checks specified now (not primary)

1. Driscoll–Kraay standard errors; excluding February to May 2020; the bond ETF with distributions.
2. Same-day US signal for markets that close at or after the US close.
3. Local projections over 1, 5, 10 and 20 days.

## 6. Later checks (labelled as such in the paper)

Run on the new markets and on all markets, after the primary tests:

1. **Nonlinear reversal.** Add the previous 1-, 5- and 20-day equity-minus-bond returns, each on its own and interacted with z(RV). If the Threshold × z(RV) interaction survives these, it is not short-run reversal in volatile markets.
2. **Placebo portfolios.** Threshold and Calendar signals rebuilt for 50/50 and 80/20 targets and entered alongside the 60/40 signals. These signals are highly correlated with the 60/40 ones (the 40% and 30% checks under Amendment 4 gave similar coefficients), so this test has low power to tell them apart; it is reported as such.
3. **Foreign-signal placebo.** Each market's return regressed on another admitted market's Threshold signal in place of its own; the local signal should predict and the foreign one should not.
4. **Global versus local drift.** Add a global signal: the equal-weighted average of the other admitted markets' Threshold signals (leaving out the market itself), beside the lagged US signals. The local coefficient then measures drift specific to that market.
5. **Month-end cash need.** (a) Calendar × last week split into positive and negative deviations: liquidity-driven selling predicts pressure in the last week whatever the sign, while rebalancing predicts it in both signs with the matching direction. (b) A control for last-week trading volume in the local equity ETF relative to its trailing 252-day mean, where an ETF with volume history from 2013 exists.
6. **Mechanism with a size control.** H5 repeated with stock market capitalisation as a share of GDP (World Bank, same year) as a second regressor, so that pension assets are not standing in for market size or depth.
7. Amendment 9 tests E1 to E6 on the five seen markets, labelled exploratory because a rough version was seen on 15 October 2026.

## 7. Unchanged

Band range, Calendar construction, last-week definition, momentum, the 60% target and the March 2023 split date. Anything not specified here is labelled exploratory.
