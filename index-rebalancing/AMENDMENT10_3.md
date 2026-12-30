# Clarification 10.3: three interaction checks

Written 28 December 2026, after clarification 10.2 and before any price data for the markets admitted under Amendment 10 have been downloaded. Author name withheld for review.

## 0. What has already been seen (disclosure)

The three checks below were run on the five seen markets on 28 December 2026, after they were specified and before this file was committed (`a10_step0c_interactions.py`, `merged_interactions.csv`):

- I1 (all five markets): negative drift −0.430 (t −3.79, wild bootstrap p 0.001); positive drift −0.157 (t −1.60, p 0.103); difference −0.272 (t −1.95, normal p 0.051).
- I2 (UK, Germany, Canada, Australia): Threshold −0.087 (t −0.62) when the local and US signals disagree; added effect when they agree −0.202 (t −1.44, wild bootstrap p 0.159).
- I3 (all five): Calendar × last week −0.184 (t −2.86); added effect at quarter-ends +0.063 (t 0.79, p 0.446).
- Holm over the three tests: 0.153, 0.318 and 0.446. None is significant after adjustment. (The `wild_p` column of the `neg minus pos` row holds the normal p-value.)

On the five seen markets these are exploratory. On the new markets they are registered here before any data.

## 1. The checks

Each is run on the pooled H1/H2 regression of Amendment 10 (main window, market-specific constants and controls, common signal coefficients, standard errors clustered by date).

1. **I1. Direction.** The Threshold signal split into its positive part and its negative part, each with a common coefficient. Prediction: the negative part (equities underweight, so rebalancers buy equities) has the larger negative coefficient, because buying into a fall absorbs scarce liquidity. Test: the difference between the two coefficients.
2. **I2. Agreement with the US drift.** Threshold × 1[the local Threshold signal and the lagged US Threshold signal have the same sign], added beside Threshold. Non-US markets only. Prediction: negative, because local and global flows add up when they agree.
3. **I3. Quarter-ends.** Calendar × last week × 1[March, June, September or December], added beside Calendar × last week. Prediction: negative, because many pension funds rebalance quarterly.

## 2. Inference

Wild bootstrap by date (Rademacher, B = 1,999 on the new markets), with a Romano–Wolf step-down over I1 to I3 as their own family, separate from the primary family H1 to H4. They do not enter the adjustment of the primary tests.

## 3. Unchanged

Everything else in Amendment 10 and clarifications 10.1 and 10.2.
