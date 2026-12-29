"""Exploratory, after the hold-out (labelled post hoc in the paper). Four blocks asked for in review:
A. cross-market characteristics against each market's Threshold coefficient (inverse-variance WLS, permutation p);
B. local projections by horizon, discovery five against primary hold-out five, cumulative and single-day;
C. power and equivalence for the primary hold-out H1/H2 and the European same-close test;
D. bond-leg and calendar audit, and Italy and New Zealand sensitivity (leave-one-quarter-out, high-spread days).
Writes a10x_mech_vars.csv, a10x_meta.csv, a10x_lp.csv, a10x_power.csv, a10x_audit2.csv, a10x_rolling.csv."""
import pickle, numpy as np, pandas as pd, yfinance as yf
from scipy import stats
import a10_pipeline as P, a4_step2_main as M, a4_step3_battery as Bt

SD = P.build_discovery()
USf = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, _ = P.build_holdout(P.PRIMARY + P.EURO + P.EXT, USf)
S = {**SD, **SH}; RAW = pickle.load(open('a10_holdout_raw.pkl', 'rb'))
CLEAN = P.DISC + P.PRIMARY + [m for m in P.EURO if m in S]
EQ = dict(US='^GSPC', UK='^FTSE', DE='^GDAXIP', CA='^GSPTSE', AU='^AXJO')
hl = {}
for m, t in EQ.items():
    h = yf.Ticker(t).history(start='1997-01-01', end='2026-12-02', auto_adjust=False); h.index = h.index.tz_localize(None).normalize(); hl[m] = h
for m in CLEAN:
    if m in RAW: hl[m] = RAW[m]['he']


def abdi_ranaldo(h):
    """Abdi and Ranaldo (2017) spread from close, high and low, monthly estimates (negatives set to zero), averaged."""
    c, H, L = np.log(h['Close']), np.log(h['High']), np.log(h['Low']); eta = (H + L) / 2
    s2 = 4 * (c - eta) * (c - eta.shift(-1)); m = s2.groupby(s2.index.to_period('M')).mean()
    return np.sqrt(m.clip(lower=0)).mean()


mi = pd.read_csv('a10_macro_inputs.csv').set_index('market')
rows = []
for m in CLEAN:
    d = S[m].loc[:P.MAIN_END]
    r, dd = Bt.fit(d, 'y_next', ['thr', 'calw4'] + P.terms(m))
    re = d.re.dropna(); r5 = re.rolling(5).sum()
    h = hl[m].loc[d.index[0]:P.MAIN_END]; h = h[(h.High > 0) & (h.Low > 0) & (h.High >= h.Low) & (h.High != h.Low)]
    rows.append(dict(market=m, group='discovery' if m in P.DISC else ('primary hold-out' if m in P.PRIMARY else 'euro bloc'),
                     thr=r.params['thr'], se=r.bse['thr'], n=len(dd),
                     ac1=re.autocorr(1), vr5=r5.var() / (5 * re.var()), rv_ann=re.rolling(22).std().mean() * np.sqrt(252),
                     high_rv_share=(d.zrv > 1).mean(), spread_bp=abdi_ranaldo(h) * 1e4, high_low_days=len(h),
                     log_pension=np.log(mi.loc[m, 'pension_gdp']), log_mcap=np.log(mi.loc[m, 'mcap_gdp']), log_turnover=np.log(mi.loc[m, 'turnover'])))
V = pd.DataFrame(rows); V.to_csv('a10x_mech_vars.csv', index=False)

rng = np.random.default_rng(20261229); out = []
w = 1 / V.se ** 2
for x in ['ac1', 'vr5', 'rv_ann', 'high_rv_share', 'spread_bp', 'log_pension', 'log_mcap', 'log_turnover']:
    ok = V[x].notna(); X = np.column_stack([np.ones(ok.sum()), V.loc[ok, x]]); y = V.loc[ok, 'thr'].values; ww = w[ok].values
    b = np.linalg.lstsq(X * np.sqrt(ww)[:, None], y * np.sqrt(ww), rcond=None)[0]
    perm = []
    for _ in range(9999):
        Xp = np.column_stack([np.ones(ok.sum()), rng.permutation(V.loc[ok, x].values)])
        perm.append(np.linalg.lstsq(Xp * np.sqrt(ww)[:, None], y * np.sqrt(ww), rcond=None)[0][1])
    p = (1 + np.sum(np.abs(perm) >= abs(b[1]))) / 10000
    sdx = V.loc[ok, x].std()
    out.append(dict(variable=x, slope=b[1], slope_per_sd=b[1] * sdx, permutation_p=p, markets=int(ok.sum()),
                    mean_discovery=V.loc[V.group == 'discovery', x].mean(), mean_holdout=V.loc[V.group != 'discovery', x].mean()))
pd.DataFrame(out).to_csv('a10x_meta.csv', index=False)

# B. local projections
lp = []
for lab, mk in (('discovery five', P.DISC), ('primary hold-out five', P.PRIMARY)):
    a = pd.Timestamp(min(S[m].index[0] for m in mk))
    for h in (1, 2, 3, 5, 10):
        for kind in ('single day', 'cumulative'):
            T = {m: S[m].assign(y_next=(S[m].xa.shift(-h) if kind == 'single day' else sum(S[m].xa.shift(-k) for k in range(1, h + 1)))) for m in mk}
            z = P.panel(T, mk, a, P.MAIN_END); f = Bt.ols_cluster(z, dk=True)
            lp.append(dict(sample=lab, horizon=h, kind=kind, thr=f.params['thr'], se=f.bse['thr'], t=f.tvalues['thr'], n=len(z)))
pd.DataFrame(lp).to_csv('a10x_lp.csv', index=False)

# rolling three-year pooled Threshold slope, discovery four (ex Germany) and primary hold-out five
roll = []
for lab, mk in (('US, UK, Canada, Australia', ['US', 'UK', 'CA', 'AU']), ('Primary hold-out five', P.PRIMARY)):
    for end in pd.date_range('2005-12-31', '2026-11-30', freq='6ME'):
        a = end - pd.DateOffset(years=3); T = {m: S[m] for m in mk if S[m].index[0] <= a + pd.DateOffset(months=6)}
        if len(T) < 2: continue
        z = P.panel(T, list(T), a, end); f = Bt.ols_cluster(z)
        roll.append(dict(sample=lab, window_end=end.date(), thr=f.params['thr'], se=f.bse['thr'], markets=len(T)))
pd.DataFrame(roll).to_csv('a10x_rolling.csv', index=False)

# C. power and equivalence (normal approximation with the registered standard errors)
H = pd.read_csv('a10_holdout_primary.csv'); H = H[H['sample'] == 'primary five'].set_index('test')
G = pd.read_csv('a10_holdout_same_close.csv'); g10 = G[(G['sample'] == 'Europe ten') & (G.test == 'D2') & (G.term == 'thr')].iloc[0]
pw = []
for lab, est, se in (('H1 Threshold, primary hold-out', H.coef['H1'], H.se['H1']), ('H2 Calendar, primary hold-out', H.coef['H2'], H.se['H2']),
                     ('D2 Threshold, eight European markets', g10.coef, g10.se)):
    for beta in (0, -0.10, -0.15, -0.20, -0.261, -0.30, -0.40):
        pw.append(dict(test=lab, true_beta=beta, power_5pct_two_sided=stats.norm.cdf(abs(beta) / se - 1.96) + stats.norm.cdf(-abs(beta) / se - 1.96),
                       prob_estimate_at_least_observed=1 - stats.norm.cdf((est - beta) / se)))
    for bound_lab, bound in (('Sept 2026 registered', {'H1': -0.265, 'H2': -0.162}), ('Nov 2026 refresh', {'H1': -0.261, 'H2': -0.144})):
        k = 'H1' if 'H1' in lab or 'D2' in lab else 'H2'
        pw.append(dict(test=lab, true_beta=bound[k], note=f'TOST one-sided p against {bound_lab} bound', tost_p=1 - stats.norm.cdf((est - bound[k]) / se)))
pd.DataFrame(pw).to_csv('a10x_power.csv', index=False)

# D. audit: bond legs, calendars, Italy and New Zealand
au = []
uk = SD['UK']; ig = RAW.get('UKX') if 'UKX' in RAW else None
eunh = RAW['NL']['rb']
for m in ('FR', 'IT', 'ES'):
    j = pd.concat([RAW[m]['c'].rename('p'), eunh.rename('rb')], axis=1, join='inner').dropna(); g = M.signals(j.p.pct_change(), j.rb)
    both = pd.concat([S[m].thr, g.thr.rename('thr_e'), S[m].rb, g.rb.rename('rb_e')], axis=1).dropna()
    au.append(dict(item=f'{m}: own bond ETF against euro-area ETF', corr_signal=both.thr.corr(both.thr_e), corr_bond_return=both.rb.corr(both.rb_e)))
dry = pickle.load(open('a10_dryrun_raw.pkl', 'rb'))['UKX']
gy = SD['UK'][['rb', 'thr']]; j = pd.concat([dry['c'].rename('p'), dry['rb'].rename('rb')], axis=1, join='inner').dropna(); g = M.signals(j.p.pct_change(), j.rb)
both = pd.concat([gy.thr, g.thr.rename('thr_e'), gy.rb, g.rb.rename('rb_e')], axis=1).dropna()
au.append(dict(item='UK: gilt ETF against yield-implied bond return', corr_signal=both.thr.corr(both.thr_e), corr_bond_return=both.rb.corr(both.rb_e)))
for m in P.PRIMARY + [x for x in P.EURO if x in S]:
    eq = RAW[m]['c'].index; bd = RAW[m]['hb'].index; win = (eq >= pd.Timestamp(P.SPEC[m][2])) & (eq <= pd.Timestamp(P.END))
    e = eq[win]; b = bd[(bd >= e[0]) & (bd <= e[-1])]
    au.append(dict(item=f'{m}: calendar', equity_days_without_bond=len(e.difference(b)), bond_days_without_equity=len(b.difference(e)), days=len(e)))
for m in ('IT', 'NZ'):
    d = S[m].loc[:P.MAIN_END]; X = ['thr', 'calw4'] + P.terms(m); base, dd = Bt.fit(d, 'y_next', X)
    qs = []
    for q in sorted(set(dd.index.to_period('Q'))):
        r, _ = Bt.fit(dd[dd.index.to_period('Q') != q], 'y_next', X); qs.append(r.params['thr'])
    h = RAW[m]['he'].reindex(dd.index); c, Hh, Ll = np.log(h.Close), np.log(h.High), np.log(h.Low); eta = (Hh + Ll) / 2
    s2 = (4 * (c - eta) * (c - eta.shift(-1))).abs(); keep = s2 <= s2.quantile(0.95)
    r2, z2 = Bt.fit(dd[keep.values], 'y_next', X)
    au.append(dict(item=f'{m}: leave-one-quarter-out', base=base.params['thr'], min=min(qs), max=max(qs), quarters=len(qs)))
    au.append(dict(item=f'{m}: without the 5% widest-spread days', base=base.params['thr'], estimate=r2.params['thr'], t=r2.tvalues['thr'], n=len(z2)))
pd.DataFrame(au).to_csv('a10x_audit2.csv', index=False)
for f in ('a10x_mech_vars', 'a10x_meta', 'a10x_lp', 'a10x_power', 'a10x_audit2'):
    print('\n==', f); print(pd.read_csv(f + '.csv').round(4).to_string(index=False))
print('\n== rolling (last rows)'); print(pd.read_csv('a10x_rolling.csv').tail(6).round(3).to_string(index=False))
