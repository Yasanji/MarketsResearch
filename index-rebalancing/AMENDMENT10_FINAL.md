# Amendment 10, final: a ten-market study with a prospective hold-out

Written 28 December 2026, before any price data for the hold-out markets have been downloaded. Author name withheld for review.

Revised 28 December 2026 at about 23:40, still before any hold-out data: date fixed effects moved to the headline tables (D2), and a turnover control added to H5. These follow a referee-style review by Gemini; nothing else changed.

Revised again at about 23:55, still before any hold-out equity data: a power statement for the hold-out (Section 5), a timing test of the post-2023 change (C18), and three descriptive analyses (Section 7a).

Revised a third time at 23:59 on 28 December, still before any hold-out equity data: the hold-out widened with six euro-area markets on a euro-area government bond leg (Section 3a), Japan screened and excluded on liquidity, and the data requirements for every series written out (Section 3b).

Revised a fourth time on 29 December 2026 after a second review, still before any hold-out equity data: the primary tests are run on the five own-country hold-out markets, with the six euro-area-leg markets as a correlated bloc check; the H1 window and the H5 inference are stated exactly; and the discovery start dates are given per market.

Revised a fifth time on 29 December 2026, still before any hold-out equity data: each hold-out market starts as early as its bond leg allows; every market's full window ends on 30 November 2026; and every market with usable data is kept, those outside the data rules in a separate, labelled block (Section 3c).

Revised a sixth time on 29 December 2026 after a third review, still before any hold-out equity data: the test of a local channel is date fixed effects within markets that close together (D2, chiefly the ten European hold-out markets); a null on H1 to H4 is read by an equivalence rule; the extended block moves to an appendix; data-handling and tradability rules are added; the price-impact calculation and C18 are demoted.

This document is the single statement of the design and replaces, as the single statement of the design, `AMENDMENT10.md` (PR #7), `A10_SCREEN.md` with clarification 10.1 (PR #8), `AMENDMENT10_2.md` (PR #9) and `AMENDMENT10_3.md` (PR #10). Those files stay in the repository as the dated record. Where they differ from this document, this document holds.

## 1. Design in brief

The study has ten markets in two samples.

- **Discovery sample (seen):** the US, UK, Germany, Canada and Australia. Main-window start dates (first date with all controls): US, UK and Australia 4 January 1999; Canada 4 January 2002; Germany 7 March 2014, because the DAX price index starts in 2013. All end on 17 March 2023 (main window) and 30 November 2026 (full window) (`a10_discovery_dates.csv`). Germany, like the hold-out, has no 2008. Every result on these markets under Amendments 1 to 8, and every check in Section 7, has been seen. They are reported as discovery and replication, not as confirmation.
- **Hold-out sample (unseen):** Switzerland, Korea, Italy, France and Spain (Section 3) and the Netherlands, Belgium, Austria, Finland, Ireland and Portugal (Section 3a), each from one year after the first Yahoo close of its bond leg (Section 3c) to 30 November 2026. No price data for these markets had been downloaded when this document was committed. The confirmatory tests in Section 5 are run on the hold-out once.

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

## 3a. Widened hold-out: euro-area markets on a euro-area bond leg

A pension fund or balanced investor in a small euro-area country holds euro-area government bonds broadly, not only its own government's, so for euro-area members a euro-area government bond ETF is an economically natural bond leg.

1. **Bond leg:** iShares Core € Govt Bond UCITS ETF, Xetra (EUNH.DE), listed 20 October 2009, holding investment-grade euro-area government bonds. Liquidity (bond prices only, 2013 to September 2026): 1.1% zero-return days, longest gap 3 weekdays; passes (`a10_bond_liquidity_ext.csv`).
2. **Markets added:** the Netherlands, Belgium, Austria, Finland, Ireland and Portugal, each with its main local price index against EUNH.
3. **France, Italy and Spain** keep their own-country bond ETF as the primary bond leg; the same markets on EUNH are a check (C19).
4. **Japan** was screened for this revision: NEXT FUNDS Japan Bond NOMURA-BPI (2510.T), listed December 2017, had a zero close-to-close return on 18.2% of days from listing to September 2026, against the 10% limit. Japan is excluded.
5. **Independence.** The six markets share one bond leg and a currency, and euro-area equity markets are strongly correlated, so they add less information than six independent countries. Standard errors stay clustered by date; the paper reports the euro-area-leg and own-country-leg hold-out markets separately as well as pooled (C20).

The hold-out therefore has five own-country markets (Switzerland, Korea, Italy, France, Spain), which carry the primary tests, and six euro-area-leg markets (the Netherlands, Belgium, Austria, Finland, Ireland, Portugal), which form a correlated bloc check. The study has sixteen markets in all.

**Power.** The primary tests use the five own-country markets, whose minimum detectable effects are given in Section 5. Pooling all eleven could take the minimum detectable Threshold effect towards roughly 0.25 if the euro-area markets carried independent information; because they are correlated, the gain is smaller, and the eleven-market estimate is reported as a check (C20), not as the confirmatory test.

## 3c. Start dates and the extended block

**Start dates.** Each market starts one year after the first Yahoo close of its bond leg, so that the momentum control has a year of history (`a10_bond_liquidity_full.csv`, bond prices only):

| Market | Bond leg | First bond close | Start date |
|---|---|---|---|
| Switzerland | CSBGC0.SW | 3 Jan 2008 | 5 Jan 2009 |
| Korea | 148070.KS | 20 Oct 2011 | 22 Oct 2012 |
| Spain | IS0P.DE | 8 May 2012 | 8 May 2013 |
| France | IFRB.AS | 13 Aug 2012 | 13 Aug 2013 |
| Italy | IITB.MI | 5 Sep 2012 | 5 Sep 2013 |
| Netherlands, Belgium, Austria, Finland, Ireland, Portugal | EUNH.DE | 17 Apr 2009 | 19 Apr 2010 |

Yahoo's history for CSBGC0 begins in January 2008, not at the fund's 2003 launch, so Switzerland covers the end of the 2008 crisis but not September to December 2008. The euro-area-leg markets cover the euro-area debt crisis of 2011 and 2012.

**Power with these start dates.** Re-estimated as in Section 5, with each discovery market standing in for one primary hold-out market over that market's window: the minimum detectable effect with 80% power is 0.330 for Threshold and 0.245 for Calendar (5% two-sided), and 0.394 and 0.292 with a Bonferroni adjustment over four tests (`a10_mde_earliest.csv`). These replace the figures in Section 5.

**Extended block (outside the data rules).** Every other market with usable data is kept as a labelled check, C21. These markets enter no confirmatory test and no adjusted family; the paper names the rule each one breaks.

| Market | Bond leg | Start date | Rule broken | Diagnostic |
|---|---|---|---|---|
| Japan | 2510.T (NOMURA-BPI) | 7 Dec 2018 | Liquidity: 17.8% zero-return days | None claimed; the fund's NAV history is not freely available to test why |
| Singapore | A35.SI (ABF Singapore) | 2 Jan 2009 | Liquidity (15.4% zero-return days) and composition (quasi-government bonds) | 94% of zero-return days had trading volume |
| Sweden | XACT Obligation (XACT-OBLIGATION.ST) | 9 Feb 2017 | Listed after 2013; holds covered mortgage bonds | 10.0% zero-return days |
| New Zealand | NGB.NZ | 14 Jul 2021 | Listed in 2020, after the 2013 cutoff | 9.3% zero-return days; main window under two years |

Equity indices for the extended block, fixed now: Japan ^N225 (price), fallback 1306.T (TOPIX ETF); Singapore ^STI; Sweden ^OMX; New Zealand ^NZ50. They meet the equity rules of Section 3b.

**Excluded for lack of data.** Hong Kong: Yahoo holds the ABF Hong Kong fund only from April 2024, too short for any test before the March 2023 break. Norway and Denmark: no local government bond ETF.

**Reporting.** The main text reports the primary five (confirmatory) and the euro-area bloc (C20). The extended block (C21) and a pooled summary over every market with data (twenty markets with the discovery five) are reported in an appendix only, the pooled summary as descriptive and the least clean estimate.

## 3b. Data requirements

Every series must meet these rules; a market that fails any of them is dropped and recorded before any equity return is computed.

1. **Equity index (all hold-out markets).** Daily closes of the main local price index from Yahoo, from one year before the market's start date (Section 3c) to 30 November 2026, with no gap longer than ten weekdays and at most 1% of weekdays missing outside local holidays. Coverage is checked from dates alone, before any return is computed. Tickers, fixed now, with one named fallback where the first may return no data: Netherlands ^AEX; Belgium ^BFX; Austria ^ATX; Finland ^OMXH25, fallback ^OMXHPI; Ireland ^ISEQ; Portugal PSI20.LS, fallback ^PSI20; Switzerland ^SSMI; Korea ^KS11; Italy FTSEMIB.MI; France ^FCHI; Spain ^IBEX.
2. **Close alignment.** Every equity and bond series is a closing price on the local or euro-area exchange. Close order (UTC): Australia, Korea, Europe, the Americas; used for the US signal lag and for D1.
3. **Opens (C18 only).** Yahoo daily opens for each equity index; a market is left out of C18 if its open equals the previous close on more than 5% of days.
4. **Volume (C16 only).** Daily volume of a local equity ETF tracking the main index, listed by 2013, where one exists; otherwise the market is left out of C16.
5. **Pension assets.** OECD Pension Markets in Focus 2025, total funded pension assets as a share of GDP, end-2024; the nearest year if a market is missing, recorded.
6. **Market size and liquidity.** World Bank World Development Indicators: market capitalisation of listed domestic companies (% of GDP) and stocks traded, turnover ratio of domestic shares (%), end-2024 or the nearest year available, recorded.
7. **Calendars.** Each market keeps its own trading calendar; no returns are forward-filled across closures, and the month-end Calendar signal uses each market's own last trading day.
8. **Corporate actions and splicing.** Bond and equity legs use Yahoo closes adjusted for splits and not for distributions; no NAV series is used or spliced; no ticker changes or delistings are known for the admitted series. Any daily bond-ETF return beyond ±5% is checked against the fund's distribution and split records before use; a confirmed distribution day is set to the price change excluding the distribution, and an unexplained one is recorded and kept.
9. **Tradability (descriptive).** For every equity and bond leg, the Abdi and Ranaldo (2017) bid-ask spread estimate from daily close, high and low prices, by year, reported beside the results.

## 4. Signals, controls and windows

As in Amendments 4, 5 and 7: Threshold signal averaged over bands 0% to 2.5%; Calendar signal reset at month-end; last-week indicator; momentum; current return; lagged US Threshold and US Calendar × last week from the last US close before the local close; 60% target. Main window: from each market's start date (Section 3c; for the discovery markets, Section 1) to 17 March 2023. Full window: to 30 November 2026. Pooled regressions have market-specific constants and controls, common signal coefficients and standard errors clustered by date.

## 5. Confirmatory tests (hold-out, run once)

The primary tests H1 to H5 are run on the **five own-country hold-out markets** (Switzerland, Korea, Italy, France and Spain), which are the independent hold-out. The six euro-area-leg markets share a bond leg and a currency, so they enter as a correlated bloc: alone, and pooled with the five (C20). The power statement below applies to the five.

- **H1.** Threshold coefficient, main window, which for each hold-out market runs from its start date (Section 3c) to 17 March 2023 and does not overlap the post-break period of H4. Negative.
- **H2.** Calendar × last week coefficient, main window. Negative.
- **H3.** Full window, Threshold × z(log RV), where RV is local realised volatility over the previous 22 trading days, standardised by its expanding mean and standard deviation (at least 252 days). Negative.
- **H4.** Full window, every coefficient interacted with an indicator for dates from 20 March 2023; test on the Threshold interaction. Positive.
- **H5.** Main window, H1 regression with Threshold × log(pension assets / GDP) added, the log demeaned across the markets in the regression, with Threshold × log(stock market capitalisation / GDP) and Threshold × log(stock turnover ratio) alongside as controls for market size and liquidity (OECD Pension Markets in Focus 2025; World Bank stock market capitalisation and turnover ratio of domestic shares, end-2024 or the nearest year available). Negative. Run on the hold-out (primary) and on all ten markets (secondary). Reported as consistent or inconsistent with the mechanism, not as proof of it. The regression of each market's Threshold coefficient on log(pension assets / GDP) across markets is shown as an illustrative figure only, with a permutation p-value.

**Multiple testing.** Romano–Wolf step-down over H1 to H4 from a joint wild bootstrap by date (Rademacher, B = 1,999, seed 20261228); Holm over H1 to H5 alongside. In every pooled test, H5 included, standard errors are clustered by date, and the wild bootstrap draws one weight per date shared by all markets, so correlation across markets on the same day, within the euro area or otherwise, is kept in the inference. Supported if the adjusted p-value is below 0.05 and the sign matches.

**Power of the hold-out (computed before any hold-out data).** With the start dates of Section 3c, the minimum effect detectable with 80% power is 0.330 for Threshold and 0.245 for Calendar at 5% two-sided, and 0.394 and 0.292 with a Bonferroni adjustment over four tests (`a10_mde_earliest.csv`; the first estimate, with a common 2014 start, is in `a10_mde.csv`). The discovery estimates (−0.265 and −0.162) are below these. H1 to H4 are therefore tests for effects at least as large as the minimum detectable effect, not for effects of any size.

**Reading a null (equivalence rule).** For H1 and H2, the smallest effect of interest is the discovery estimate (Threshold −0.265, Calendar −0.162). A hold-out estimate whose two-sided 90% confidence interval excludes that value counts as evidence against an effect of the discovery size (a two one-sided tests reading at 5%). An estimate that is not significant and whose interval includes it is reported as inconclusive. This is a heuristic bound, not a formal equivalence test: it is unadjusted for multiple testing and treats the discovery estimate as fixed. The paper therefore also reports the difference between the hold-out and discovery estimates with a standard error combining both. The pooled estimates over all markets are descriptive and carry no confirmatory weight.

## 5a. Estimation lock (seventh revision, 29 December 2026, before any hold-out equity data)

This section fixes every estimation choice for H1 to H5, D1, D1b and D2. Where it differs from earlier wording, it holds.

**Base equation.** For market i on its trading day t, with y the next-day equity-minus-bond return (bond leg as in Section 3, euro-area-leg markets on EUNH):

y(i,t+1) = a(i) + bT·Thr(i,t) + bC·Cal(i,t)·W4(i,t) + c1(i)·Cal(i,t) + c2(i)·W4(i,t) + c3(i)·Mom(i,t) + c4(i)·Ret(i,t) + c5(i)·ThrUS(i,t) + c6(i)·CalW4US(i,t) + e(i,t+1)

The signal coefficients bT and bC are common across markets; the constant a(i) and the controls c1 to c6 are market-specific. ThrUS and CalW4US are the US signals from the last US close before market i's close, as in Amendment 7. Estimated by ordinary least squares, unweighted, on an unbalanced panel in which each market keeps its own trading days.

**Tests.**
- H1, H2: the base equation on the main window (each market's start date to 17 March 2023); tests on bT and bC.
- H3: full window (to 30 November 2026), adding z(i,t) = standardised log realised volatility (Section 5) with a market-specific coefficient and Thr(i,t)·z(i,t) with a common coefficient; test on the interaction.
- H4: full window, every term of the base equation (constants, controls and both signals) also interacted with P(t) = 1 from 20 March 2023; test on Thr·P.
- H5: main window, adding Thr(i,t)·(L(i) − mean L), where L is log(pension assets / GDP) and the mean is over the markets in the regression, and the same for log(market capitalisation / GDP) and log(turnover ratio); common coefficients; test on the pension term.
- D1 and D1b: Thr(i,t) replaced by its local and common parts (Section 6), each with a common coefficient; D1b adds the previous-day average of all markets' Threshold signals with a common coefficient. Main window.
- D2: the base equation with a fixed effect for each date within a close-time group, estimated by demeaning y and every regressor across the group's markets on each date. Only dates on which at least two markets of the group trade are used. Main window; the full window is a check.

**Inference.** Standard errors clustered by date (one cluster per calendar date across all markets). The wild bootstrap draws one Rademacher weight per date, shared by every market, imposes the null on the tested coefficient (restricted residuals), and uses B = 1,999 with seed 20261228. Romano–Wolf and Holm are applied to the bootstrap p-values as in Section 5.

**The euro-area bloc in D2 and H5.** Same-date correlation within the bloc is already inside each date cluster. In addition:
- D2 is reported for the four own-ETF European markets (Switzerland, Italy, France, Spain) first and for all ten European hold-out markets beside it.
- A local channel is claimed only if the ten-market within-Europe Threshold coefficient is negative with bootstrap p below 0.05 and the four-market estimate is also negative.
- Sensitivity, for D2 and H5: the six euro-area-leg markets weighted 1/6 each (so the bloc counts as one market), and the six dropped.

**Calendars and missing data.** No return is filled across a closure; a market's signal and controls on day t use only its own closes up to t. A market's next-day return is its next own trading day. Dates in D2 are calendar dates in each market's own exchange calendar.

**Framing rule restated.** H1 to H5, D1 and D2 are reported first and in full whatever their outcome, in the order of Section 5 and Section 6. The framing rule in PAPER_PLAN.md decides only the order of the abstract and introduction; it does not change which tests are primary or how any result is reported.

## 6. Headline tables, reported first (hold-out and all ten markets)

**D1.** Each market's Threshold signal is split into a common part and a local part. The common part is the mean of all ten markets' Threshold signals as known at that market's close: a market that closes at or before it enters with that day's value, one that closes later with its previous value (close order in UTC: Australia, Korea, Europe, the Americas). The local part is the market's deviation from that mean. Both enter the H1 regression with common coefficients, with and without the global-move control of check C4. The paper reports this table before the single-market results, because it shows how much of the effect is common across markets and whether the local part adds anything. Predictions: both coefficients negative. Not part of the Romano–Wolf family.

**D1b.** D1 with every market's previous-day Threshold signal, averaged, added as a control. If D1's local part were stale global drift, it would fall towards zero.

**D2. The test of a local channel.** Date fixed effects on the H1 and H2 regressions within groups of markets that close at the same time, so that each date is a common moment: Europe (17:30 CET: Switzerland, Italy, France and Spain with the six euro-area-leg markets in the hold-out; the UK and Germany in the discovery sample) and the Americas (the US and Canada). The Threshold coefficient within the ten-market European hold-out group, with a wild bootstrap by date, is the decisive test: the paper claims a local channel only if it is negative with p below 0.05. Date fixed effects across all markets regardless of close time are reported as a check, with the timing caveat.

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
- C19. France, Italy and Spain on the euro-area bond leg.
- C20. The six euro-area-leg markets as a bloc, alone and pooled with the five own-country markets, including the comparison of France, Italy and Spain on their own bond ETFs and on the euro-area leg (C19).
- C18 (diagnostic, not a test). The next-day equity return is split into an overnight part (close to open) and an intraday part (open to close), on the equity leg only. The H4 regression is run on each part. Crowding by traders acting ahead of rebalancers predicts that after March 2023 the Threshold effect moves towards the overnight part and away from the intraday part; a decline in mechanical rebalancing predicts both parts weaken together. Test: the difference between the two post-2023 interactions. A market is left out of C18 if its index open equals the previous close on more than 5% of days, since Yahoo opens are then not real opens.

C7, C13 and C17 form one family with its own Romano–Wolf step-down (wild bootstrap by date, B = 1,999), separate from H1 to H4. The other checks are reported without adjustment and are described as such.

**Exploratory, discovery sample only.** Amendment 9 tests E1 to E6, labelled exploratory because a rough version was seen on 15 October 2026.

## 7a. Descriptive analyses (in the paper, not tests)

- **Implied price impact (appendix only).** A back-of-envelope figure: the Threshold coefficient divided by pension assets in equities as a share of market capitalisation. It is not presented as an estimate of demand elasticity or as evidence for the inelastic markets hypothesis, because rebalancing quantities are not observed.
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

On the discovery sample the common part in D1 is the mean over its five markets, as known at each close. A first run of D1 used each date's mean without regard to closing times, which let US drift known only after the Australian and European closes into the common part; it was corrected before this file was committed, and only the corrected numbers are reported. No price data for any hold-out market had been downloaded. Checks C6, C8 to C12, C14 and C15 (mean-group) and C16 have not been run on any market.

On 29 December 2026, after the third review and before this revision, on the discovery sample (`a10_step0e_D1_timing.py`, `merged_D1_timing.csv`): D1b leaves the local part at −0.233 (t −2.71), against −0.231 (t −3.13) without it. Date fixed effects within same-close groups give a local Threshold coefficient of +0.035 (t 0.44) within the UK and Germany and −0.057 (t −0.83) within the US and Canada; each group has two markets, and Germany starts in 2014. A third specification that added signals from markets closing after the local close was run and discarded because it uses information not known at the close. H5 has not been run in its panel form on any market.

## 9. Unchanged

Band range, Calendar construction, last-week definition, momentum, the 60% target and the March 2023 split date. Anything not specified here is labelled exploratory.
