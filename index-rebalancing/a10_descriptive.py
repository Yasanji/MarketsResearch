"""Registered descriptive analyses of Amendment 10, Section 7a and data rule 3b.9 (not tests), run after the hold-out.
Legs: H1 with the next-day equity return and the next-day bond return as separate dependent variables.
Cost to rebalancers: the annual return a daily-rebalancing 60/40 investor forgoes by trading a day late, from the
  pre- and post-March-2023 Threshold coefficients (H4 regression, full window) and each market's realised drift.
Implied price impact (appendix only): single-market Threshold coefficient divided by pension assets over market
  capitalisation (the equity allocation of pension assets was not available in harmonised form: deviation, disclosed).
Tradability: Abdi and Ranaldo (2017) spread by market, leg and year.
Writes a10_legs.csv, a10_cost.csv, a10_price_impact.csv, a10_spreads_by_year.csv, a10_spreads_summary.csv."""
import pickle, numpy as np, pandas as pd, yfinance as yf
import a10_pipeline as P, a4_step3_battery as Bt

SD = P.build_discovery()
USf = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, _ = P.build_holdout(P.PRIMARY + P.EURO, USf)
S = {**SD, **SH}; RAW = pickle.load(open('a10_holdout_raw.pkl', 'rb'))
GROUPS = {'Discovery five': P.DISC, 'Primary hold-out five': P.PRIMARY, 'Euro bloc': [m for m in P.EURO if m in S]}
start = lambda mk: pd.Timestamp(min(S[m].index[0] for m in mk))

# Legs
rows = []
for g, mk in GROUPS.items():
    for leg, col in (('equity', 're'), ('bond', 'rb'), ('equity minus bond', 'xa')):
        T = {m: S[m].assign(y_next=S[m][col].shift(-1)) for m in mk}
        z = P.panel(T, mk, start(mk), P.MAIN_END); f = Bt.ols_cluster(z)
        rows.append(dict(group=g, leg=leg, thr=f.params['thr'], se=f.bse['thr'], t=f.tvalues['thr'], n=len(z)))
pd.DataFrame(rows).to_csv('a10_legs.csv', index=False)

# Cost to rebalancers
rows = []
for g, mk in GROUPS.items():
    z = P.panel(S, mk, start(mk), P.END, post=True); f = Bt.ols_cluster(z)
    b_pre, b_post = f.params['thr'], f.params['thr'] + f.params['thr_P']
    for m in mk:
        d = S[m].loc[:P.END].dropna(subset=['thr', 're', 'rb'])
        w = 0.6 * (1 + d.re) / (0.6 * (1 + d.re) + 0.4 * (1 + d.rb)); D = w - 0.6     # one-day drift of a daily rebalancer
        for per, sel, b in (('to 17 Mar 2023', d.index <= P.MAIN_END, b_pre), ('from 20 Mar 2023', d.index >= P.POST, b_post)):
            gain = -b * (D[sel] * d.thr[sel])                                            # portfolio return per day
            rows.append(dict(group=g, market=m, period=per, coef=b, bp_per_year=gain.mean() * 252 * 1e4,
                             mean_abs_drift_pct=D[sel].abs().mean() * 100, days=int(sel.sum())))
pd.DataFrame(rows).to_csv('a10_cost.csv', index=False)

# Implied price impact (appendix)
mi = pd.read_csv('a10_macro_inputs.csv').set_index('market'); V = pd.read_csv('a10x_mech_vars.csv').set_index('market')
pi = pd.DataFrame(dict(group=V.group, thr=V.thr, pension_over_mcap=mi.pension_gdp / mi.mcap_gdp)).dropna()
pi['implied'] = pi.thr / pi.pension_over_mcap
pi.to_csv('a10_price_impact.csv')

# Spreads
def ar_monthly(h):
    h = h[(h.High > 0) & (h.Low > 0) & (h.High > h.Low) & (h.Close > 0)]
    c, H, L = np.log(h.Close), np.log(h.High), np.log(h.Low); eta = (H + L) / 2
    s2 = 4 * (c - eta) * (c - eta.shift(-1)); m = s2.groupby(s2.index.to_period('M')).mean()
    return np.sqrt(m.clip(lower=0))
EQ = dict(US='^GSPC', UK='^FTSE', DE='^GDAXIP', CA='^GSPTSE', AU='^AXJO')
legs = {}
for m, t in EQ.items():
    h = yf.Ticker(t).history(start='1997-01-01', end='2026-12-02', auto_adjust=False); h.index = h.index.tz_localize(None).normalize()
    legs[(m, 'equity')] = h
for m in P.PRIMARY + [x for x in P.EURO if x in S]:
    legs[(m, 'equity')] = RAW[m]['he']; legs[(m, 'bond')] = RAW[m]['hb']
by = []
for (m, leg), h in legs.items():
    a = pd.Timestamp(S[m].index[0]); h = h.loc[a:P.END]
    mo = ar_monthly(h); yr = mo.groupby(mo.index.year).mean()
    for y, v in yr.items(): by.append(dict(market=m, leg=leg, year=y, spread_bp=v * 1e4))
B = pd.DataFrame(by); B.to_csv('a10_spreads_by_year.csv', index=False)
B.groupby(['market', 'leg']).spread_bp.agg(['mean', 'min', 'max', 'count']).round(1).to_csv('a10_spreads_summary.csv')
for f in ('a10_legs', 'a10_cost', 'a10_price_impact', 'a10_spreads_summary'):
    print('\n==', f); print(pd.read_csv(f + '.csv').round(4).to_string(index=False))
