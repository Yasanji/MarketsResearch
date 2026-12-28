# Amendment 10, final: a ten-market study with a prospective hold-out

Written 28 December 2026, before any price data for the hold-out markets have been downloaded. Yasanji Ratnaike.

Revised 28 December 2026 at about 23:40, still before any hold-out data: date fixed effects moved to the headline tables (D2), and a turnover control added to H5. These follow a referee-style review by Gemini; nothing else changed.

Revised again at about 23:55, still before any hold-out equity data: a power statement for the hold-out (Section 5), a timing test of the post-2023 change (C18), and three descriptive analyses (Section 7a).

This document is the single statement of the design and replaces, as the single statement of the design, `AMENDMENT10.md` (PR #7), `A10_SCREEN.md` with clarification 10.1 (PR #8), `AMENDMENT10_2.md` (PR #9) and `AMENDMENT10_3.md` (PR #10). Those files stay in the repository as the dated record. Where they differ from this document, this document holds.

## 1. Design in brief

The study has ten markets in two samples.

- **Discovery sample (seen):** the US, UK, Germany, Canada and Australia, 1999 to 2026. Every result on these markets under Amendments 1 to 8, and every check in Section 7, has been seen. They are reported as discovery and replication, not as confirmation.
- **Hold-out sample (unseen):** Switzerland, Korea, Italy, France and Spain, from 2014 to 2026, admitted by the screen in Section 3. No price data for these markets had been downloaded when this document was committed. The confirmatory tests in Section 5 are run on the hold-out once.

- **Pooled ten-market test (secondary):** H1 to H4 on all ten markets together, as a summary, with the same inference. The discovery results are shown on both bond-return bases (with and without carry).

The hold-out has no 2008. Because the discovery sample suggests the effect is concentrated in stress periods, a null in the hold-out on H1 or H2 would be weaker evidence against the effect than a null over a sample containing 2008, and the paper will say so.

## 2. Question

Do local rebalancing signals predict next-day local equity-minus-bond returns, how much of that is common across markets and how much is local, is the effect larger in volatile markets, and has it weakened since March 2023?

## 3. Hold-out markets and data rules

1. **Bond leg.** A government bond ETF in local currency, holding the country's own government bonds (all maturities, or above five years), listed on or before 1 January 2013 and still trading on 30 September 2026. It must be listed on the local exchange or, for euro-area markets, on any euro-area exchange that closes at 17:30 CET (clarification 10.1).
2. **Screen result** (issuer and exchange pages, 28 December 2026):

| Market | Bond ETF (Yahoo) | Equity index (Yahoo, price) |
|---|---|---|
| Switzerland | CSBGC0.SW (SBI Domestic Government 7-15, listed 2003) | ^SSMI |
| Korea | 148070.KS (KIS 10Y KTB, listed 2011) | ^KS11 |
| Italy | IITB.MI (Bloomberg Italy Treasury, listed 2012) | FTSEMIB.MI |
| France | IFRB.AS (Bloomberg France Treasury, listed 2012) | ^FCHI |
| Spain | IS0P.DE (Bloomberg Spain Treasury, listed 2012) | ^IBEX |

   Excluded: Japan, Sweden and New Zealand (bond ETFs listed after 2013; Sweden's also holds mortgage bonds); Hong Kong and Singapore (funds hold quasi-government and supranational bonds); the Netherlands, Austria, Belgium and Finland (funds closed in 2017); Norway, Denmark and Ireland (no candidate).
3. **Liquidity**, checked on the bond ETF alone, before any equity series is downloaded: over 2013 to September 2026, at most 10% of trading days with a zero close-to-close return and no gap longer than ten trading days. A market that fails is dropped and recorded.
4. **Return basis.** Equity: price index. Bond: ETF price adjusted for splits but not distributions. The distribution-adjusted bond series is a check.

## 4. Signals, controls and windows

As in Amendments 4, 5 and 7: Threshold signal averaged over bands 0% to 2.5%; Calendar signal reset at month-end; last-week indicator; momentum; current return; lagged US Threshold and US Calendar × last week from the last US close before the local close; 60% target. Main window: from the first date with a year of data (no earlier than 1 January 2014) to 17 March 2023. Full window: to 30 September 2026. Pooled regressions have market-specific constants and controls, common signal coefficients and standard errors clustered by date.

## 5. Confirmatory tests (hold-out, run once)

- **H1.** Threshold coefficient, main window. Negative.
- **H2.** Calendar × last week coefficient, main window. Negative.
- **H3.** Full window, Threshold × z(log RV), where RV is local realised volatility over the previous 22 trading days, standardised by its expanding mean and standard deviation (at least 252 days). Negative.
- **H4.** Full window, every coefficient interacted with an indicator for dates from 20 March 2023; test on the Threshold interaction. Positive.
- **H5.** Main window, H1 regression with Threshold × log(pension assets / GDP) added, the log demeaned across the markets in the regression, with Threshold × log(stock market capitalisation / GDP) and Threshold × log(stock turnover ratio) alongside as controls for market size and liquidity (OECD Pension Markets in Focus 2025; World Bank stock market capitalisation and turnover ratio of domestic shares, end-2024 or the nearest year available). Negative. Run on the hold-out (primary) and on all ten markets (secondary). Reported as consistent or inconsistent with the mechanism, not as proof of it. The regression of each market's Threshold coefficient on log(pension assets / GDP) across markets is shown as an illustrative figure only, with a permutation p-value.

**Multiple testing.** Romano–Wolf step-down over H1 to H4 from a joint wild bootstrap by date (Rademacher, B = 1,999, seed 20261228); Holm over H1 to H5 alongside. Supported if the adjusted p-value is below 0.05 and the sign matches.

**Power of the hold-out (computed before any hold-out data).** Using the five discovery markets over the hold-out's main window (January 2014 to March 2023, 11,571 market-days) as a proxy, the standard error of the pooled Threshold coefficient is 0.134 and of Calendar × last week 0.105 (`a10_mde.csv`). The minimum effect detectable with 80% power is 0.376 for Threshold and 0.293 for Calendar at 5% two-sided, and 0.448 and 0.350 with a Bonferroni adjustment over four tests. The discovery estimates (−0.265 and −0.162) are below these, so the hold-out alone has roughly even odds of detecting an effect of the discovery size. A hold-out null on H1 or H2 will therefore be reported as "no effect larger than about the minimum detectable effect", with its confidence interval, and not as evidence that the effect is absent. The pooled ten-market test carries the inference on size.

## 6. Headline tables, reported first (hold-out and all ten markets)

**D1.** Each market's Threshold signal is split into a common part and a local part. The common part is the mean of all ten markets' Threshold signals as known at that market's close: a market that closes at or before it enters with that day's value, one that closes later with its previous value (close order in UTC: Australia, Korea, Europe, the Americas). The local part is the market's deviation from that mean. Both enter the H1 regression with common coefficients, with and without the global-move control of check C4. The paper reports this table before the single-market results, because it shows how much of the effect is common across markets and whether the local part adds anything. Predictions: both coefficients negative. Not part of the Romano–Wolf family.

**D2.** Date fixed effects on the H1 and H2 regressions, on dates with at least two markets, reported beside D1. Markets close at different times, so a calendar date is not a common moment; the paper says so and reads D1 as the timing-correct version.

## 7. Checks (labelled as such in the paper; run on the hold-out and on all ten markets)

**Inference and data**
- C1. Driscoll–Kraay standard errors; excluding February to May 2020; the distribution-adjusted bond ETF; z(RV) in levels; pension assets in levels.
- C2. Same-day US signal for markets that close at or after the US close.
- C3. Local projections over 1, 5, 10 and 20 days.

**Common against local pressure**
- C4. Global-move control: the US equity-minus-bond return on the date of the local next-day return and on the local signal day, each with a market-specific coefficient. Known only after the local close, so the test is about inference, not forecasting. It is a robustness check, not the test of a local channel: if US prices carry rebalancing pressure themselves, it removes some genuine effect. The paper treats the Calendar effect as a global, US-led month-end flow, because on the discovery sample it vanishes under this control.
- C5. Moved to Section 6 as D2.
- C6. A global Threshold signal (the mean of the other markets' signals) beside the local one and the lagged US signals.
- C7. Agreement: Threshold × 1[local and lagged US Threshold share a sign]. Negative.

**Rebalancing against reversal**
- C8. Past 1-, 5- and 20-day equity-minus-bond returns, each on its own, interacted with z(log RV), and split into their negative parts interacted with z(log RV), so that a sharper rebound after falls in volatile markets can absorb the signal if that is all it is.
- C9. Quadratic and cubic terms in the 20-day and 60-day cumulative equity-minus-bond return.
- C10. Equity-only placebo: the Threshold signal rebuilt with bond returns set to zero, entered in place of the real signal and then beside it. If the effect were reversal after equity moves, the placebo would predict as well; rebalancing predicts that the real signal dominates.
- C11. Placebo portfolios: Threshold and Calendar rebuilt for 50/50 and 80/20 targets. These are highly correlated with 60/40, so the test has low power, and the paper says so.
- C12. Foreign-signal placebo: another hold-out market's Threshold signal in place of the market's own.
- C13. Direction: the Threshold signal split into its positive and negative parts; test on the difference. Negative part larger in magnitude.
- C14. Shape of impact: sign(Threshold) × |Threshold|^½, scaled to the same standard deviation, compared with the linear signal by R².

**Heterogeneity**
- C15. Mean-group estimate: each market's H1 coefficient estimated separately (Newey–West), averaged with equal weights, standard error from the cross-market dispersion.

**Month-end**
- C16. Calendar × last week split into positive and negative deviations; and a control for last-week equity ETF volume relative to its trailing 252-day mean, where a volume history from 2013 exists.
- C17. Quarter-ends: Calendar × last week × 1[March, June, September, December]. Negative.

**Timing of the post-2023 change**
- C18. The next-day equity return is split into an overnight part (close to open) and an intraday part (open to close), on the equity leg only. The H4 regression is run on each part. Crowding by traders acting ahead of rebalancers predicts that after March 2023 the Threshold effect moves towards the overnight part and away from the intraday part; a decline in mechanical rebalancing predicts both parts weaken together. Test: the difference between the two post-2023 interactions. A market is left out of C18 if its index open equals the previous close on more than 5% of days, since Yahoo opens are then not real opens.

C7, C13 and C17 form one family with its own Romano–Wolf step-down (wild bootstrap by date, B = 1,999), separate from H1 to H4. The other checks are reported without adjustment and are described as such.

**Exploratory, discovery sample only.** Amendment 9 tests E1 to E6, labelled exploratory because a rough version was seen on 15 October 2026.

## 7a. Descriptive analyses (in the paper, not tests)

- **Implied price impact.** For each market, the Threshold coefficient divided by the share of the equity market traded by mechanical rebalancers for a unit of drift, proxied by pension assets in equities as a share of market capitalisation (OECD, World Bank). Read in the framework of Gabaix and Koijen's inelastic markets hypothesis, as a rough measure of how much a flow of 1% of market capitalisation moves prices, with the proxy's limits stated.
- **Cost to rebalancers.** The annual return a 60/40 investor in each market forgoes by trading at the close on which the signal is observed rather than a day later, from the estimated coefficients and each market's realised drift, before and after March 2023.
- **Legs.** The H1 regression with the next-day equity return and the next-day bond return as separate dependent variables, shown as a main-text table.

## 8. What had been seen when this was written (disclosure)

All results on the discovery sample under Amendments 1 to 8 and the rough Amendment 9 run. On 28 December 2026, on the discovery sample only:

- Reconciliation across bond-return bases: pooled five-market Threshold −0.265 without carry and −0.261 with it (`merged_reconcile.csv`).
- Change after March 2023, all coefficients free: +0.377 (t 2.62).
- Date fixed effects: Threshold −0.092 (t −1.89); about 70% of the signal's variance common across markets on the same day (`merged_dateFE.csv`).
- Global-move control, four non-US markets: Threshold −0.245 (t −4.60), Calendar 0.002 (t 0.05) (`merged_usnorm.csv`).
- Direction, agreement and quarter-end checks (`merged_interactions.csv`): negative drift −0.430 (t −3.79), positive drift −0.157 (t −1.60), difference t −1.95; agreement −0.202 (t −1.44); quarter-end +0.063 (t 0.79).
- Common and local parts, D1 on the discovery sample (`merged_common_local.csv`):

  - All five: common part −0.305 (t −2.67, wild bootstrap p 0.012); local part −0.231 (t −3.13, p 0.003).
  - Four non-US: common −0.176 (t −1.31, p 0.203); local −0.268 (t −3.29, p 0.001).
  - Four non-US with the US-move control: common −0.217 (t −2.36, p 0.021); local −0.263 (t −4.92, p 0.001).

On the discovery sample the common part in D1 is the mean over its five markets, as known at each close. A first run of D1 used each date's mean without regard to closing times, which let US drift known only after the Australian and European closes into the common part; it was corrected before this file was committed, and only the corrected numbers are reported. No price data for any hold-out market had been downloaded. Checks C6, C8 to C12, C14 and C15 (mean-group) and C16 have not been run on any market. H5 has not been run in its panel form on any market.

## 9. Unchanged

Band range, Calendar construction, last-week definition, momentum, the 60% target and the March 2023 split date. Anything not specified here is labelled exploratory.
