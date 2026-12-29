"""Amendment 10 final, Section 7: the registered checks, run on the cached hold-out data after the hold-out run.
Samples: primary five (hold-out), all ten (discovery five + primary five), and the euro bloc where a check names it.
Standard errors clustered by date; the C7, C13, C17 family gets its own Romano-Wolf step-down (wild bootstrap by date).
Writes a10_checks.csv. Usage: PYTHONPATH=. python a10_checks.py"""
import pickle, numpy as np, pandas as pd
import a10_pipeline as P, a4_step2_main as M, a4_step3_battery as Bt

SD = P.build_discovery()
USf = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, _ = P.build_holdout(P.PRIMARY + P.EURO + P.EXT, USf)
RAW = pickle.load(open('a10_holdout_raw.pkl', 'rb'))
S = {**SD, **SH}
TEN = P.DISC + P.PRIMARY
SETS = {'primary five': P.PRIMARY, 'all ten': TEN}
rows = []


def first(mk, T): return pd.Timestamp(min(T[m].index[0] for m in mk if m in T))


def rec(check, sample, term, f, k, note=''):
    rows.append(dict(check=check, sample=sample, term=term, coef=f.params[k], se=f.bse[k], t=f.tvalues[k], n=int(f.nobs), note=note))


def fit(T, mk, a, b, common=('thr', 'calw4'), extra_mkt=(), post=False, dk=False):
    z = P.panel(T, mk, a, b, common=common, extra_mkt=extra_mkt, post=post); return Bt.ols_cluster(z, dk=dk), z


# C1: inference and data
for lab, mk in SETS.items():
    f, _ = fit(S, mk, first(mk, S), P.MAIN_END, dk=True)
    for k in ('thr', 'calw4'): rec('C1 Driscoll-Kraay', lab, k, f, k)
    T = {m: S[m][(S[m].index < '2020-02-01') | (S[m].index > '2020-05-31')] for m in mk}
    f, _ = fit(T, mk, first(mk, T), P.MAIN_END)
    for k in ('thr', 'calw4'): rec('C1 excl Feb-May 2020', lab, k, f, k)
    T = {m: S[m].assign(zrv=S[m].zrv.pipe(lambda z: z), thr_z=0.0) for m in mk}
    for m in mk:      # z(RV) in levels
        rv = S[m].re.rolling(22).std(); T[m]['zrv'] = (rv - rv.expanding(252).mean()) / rv.expanding(252).std(); T[m]['thr_z'] = T[m].thr * T[m].zrv
    f, _ = fit(T, mk, first(mk, T), P.END, common=('thr', 'calw4', 'thr_z'), extra_mkt=('zrv',))
    rec('C1 H3 with z(RV) in levels', lab, 'thr x z(RV)', f, 'thr_z')
# distribution-adjusted bond leg (hold-out ETFs only)
T = {}
for m in P.PRIMARY:
    x = RAW[m]; rb = x['hb']['Adj Close'].pct_change(); j = pd.concat([x['c'].rename('p'), rb.rename('rb')], axis=1, join='inner').dropna()
    d = M.signals(j.p.pct_change(), j.rb); d = P.add_state(d)
    l = pd.merge_asof(pd.DataFrame({'d': d.index}), USf.reset_index().rename(columns={USf.index.name or 'index': 'd'}), on='d', direction='backward', allow_exact_matches=False).set_index('d')
    T[m] = d.join(l).loc[P.SPEC[m][2]:P.END]
f, _ = fit(T, P.PRIMARY, first(P.PRIMARY, T), P.MAIN_END)
for k in ('thr', 'calw4'): rec('C1 bond ETF with distributions', 'primary five', k, f, k)
# pension in levels (H5)
mi = pd.read_csv('a10_macro_inputs.csv').set_index('market')
for lab, mk in SETS.items():
    T = {}
    for m in mk:
        d = S[m].copy()
        for v, c in (('pension', 'pension_gdp'), ('mcap', 'mcap_gdp'), ('turnover', 'turnover')):
            d[f'thr_{v}'] = d.thr * (mi.loc[m, c] - np.mean([mi.loc[q, c] for q in mk])) / 100
        T[m] = d
    f, _ = fit(T, mk, first(mk, T), P.MAIN_END, common=('thr', 'calw4', 'thr_pension', 'thr_mcap', 'thr_turnover'))
    rec('C1 H5 with levels (per 100% of GDP)', lab, 'thr x pension', f, 'thr_pension')

# C2: same-day US signal applies only to markets closing at or after the US close: none in the hold-out
rows.append(dict(check='C2 same-day US signal', sample='primary five', term='', note='not applicable: no hold-out market closes at or after the US close'))

# C3: local projections over 1, 5, 10, 20 days (Driscoll-Kraay, overlapping horizons)
for lab, mk in SETS.items():
    for h in (1, 5, 10, 20):
        T = {m: S[m].assign(y_next=sum(S[m].xa.shift(-k) for k in range(1, h + 1))) for m in mk}
        f, _ = fit(T, mk, first(mk, T), P.MAIN_END, dk=True)
        rec(f'C3 local projection {h}d', lab, 'thr', f, 'thr')

# C4: global-move control (US equity-minus-bond, same and previous day), non-US markets
us = S['US']['xa']
for lab, mk in SETS.items():
    mk = [m for m in mk if m != 'US']; T = {}
    for m in mk:
        d = S[m].copy(); nxt = pd.Series(d.index, index=d.index).shift(-1)
        d['us_same'] = us.reindex(nxt.values).values; d['us_prev'] = us.reindex(d.index).values; T[m] = d
    f, _ = fit(T, mk, first(mk, T), P.MAIN_END, extra_mkt=('us_same', 'us_prev'))
    for k in ('thr', 'calw4'): rec('C4 global-move control', lab, k, f, k)

# C6: global signal (mean of the other markets' Threshold signals, as known at the close)
for lab, mk in SETS.items():
    T = {}
    for m in mk:
        d = S[m].copy(); d['thr_glob'] = P.common_part(S, m, [q for q in P.MEANSET if q != m]); T[m] = d
    f, _ = fit(T, mk, first(mk, T), P.MAIN_END, common=('thr', 'calw4', 'thr_glob'))
    rec('C6 global signal', lab, 'thr (local)', f, 'thr'); rec('C6 global signal', lab, 'global signal', f, 'thr_glob')

# C7, C13, C17: family with its own Romano-Wolf
fam = {}
for lab, mk in SETS.items():
    boot = P.Boot(np.concatenate([S[m].index.values for m in mk])); tt, tb, names = [], [], []
    a = first(mk, S)
    nonus = [m for m in mk if m != 'US']
    T = {m: S[m].assign(thr_agree=S[m].thr * (np.sign(S[m].thr) == np.sign(S[m].us_thr)).astype(float)) for m in nonus}
    z = P.panel(T, nonus, a, P.MAIN_END, common=('thr', 'calw4', 'thr_agree')); f = Bt.ols_cluster(z); p, t0, b = boot.run(z, 'thr_agree')
    rec('C7 agreement with US drift', lab, 'thr x agree', f, 'thr_agree', note=f'bootstrap p {p:.3f}'); tt.append(t0); tb.append(b); names.append(len(rows) - 1)
    T = {m: S[m].assign(thr_neg=S[m].thr.where(S[m].thr < 0, 0.0), thr=S[m].thr.where(S[m].thr > 0, 0.0)) for m in mk}
    z = P.panel(T, mk, a, P.MAIN_END, common=('thr', 'calw4', 'thr_neg')); f = Bt.ols_cluster(z)
    rec('C13 direction', lab, 'positive drift', f, 'thr'); rec('C13 direction', lab, 'negative drift', f, 'thr_neg')
    z2 = z.copy(); z2['thr'] = z['thr'] + z['thr_neg']; z2 = z2.rename(columns={'thr_neg': 'diff'})   # a*pos + b*neg = a*(pos+neg) + (b-a)*neg
    f2 = Bt.ols_cluster(z2); p, t0, b = boot.run(z2, 'diff')
    rec('C13 direction', lab, 'negative minus positive', f2, 'diff', note=f'bootstrap p {p:.3f}'); tt.append(t0); tb.append(b); names.append(len(rows) - 1)
    T = {m: S[m].assign(calw4_q=S[m].calw4 * S[m].index.month.isin([3, 6, 9, 12]).astype(float)) for m in mk}
    z = P.panel(T, mk, a, P.MAIN_END, common=('thr', 'calw4', 'calw4_q')); f = Bt.ols_cluster(z); p, t0, b = boot.run(z, 'calw4_q')
    rec('C17 quarter-ends', lab, 'calw4 x quarter-end', f, 'calw4_q', note=f'bootstrap p {p:.3f}'); tt.append(t0); tb.append(b); names.append(len(rows) - 1)
    rw = P.romano_wolf(tt, np.column_stack(tb))
    for i, r in zip(names, rw): rows[i]['note'] += f'; Romano-Wolf p {r:.3f}'

# C8, C9: reversal battery on the H3 regression (full window)
for lab, mk in SETS.items():
    T = {}
    for m in mk:
        d = S[m].copy(); d['thr_z'] = d.thr * d.zrv
        for h in (1, 5, 20):
            r = d.xa.rolling(h).sum(); d[f'r{h}'] = r; d[f'r{h}z'] = r * d.zrv; d[f'n{h}z'] = r.clip(upper=0) * d.zrv
        for h in (20, 60):
            c = d.xa.rolling(h).sum(); d[f'c{h}_2'] = c ** 2; d[f'c{h}_3'] = c ** 3
        T[m] = d
    c8 = tuple(f'{p}{h}{s}' for h in (1, 5, 20) for p, s in (('r', ''), ('r', 'z'), ('n', 'z')))
    f, _ = fit(T, mk, first(mk, T), P.END, common=('thr', 'calw4', 'thr_z'), extra_mkt=('zrv',) + c8)
    rec('C8 reversal battery', lab, 'thr x z(log RV)', f, 'thr_z'); rec('C8 reversal battery', lab, 'thr', f, 'thr')
    f, _ = fit(T, mk, first(mk, T), P.END, common=('thr', 'calw4', 'thr_z'), extra_mkt=('zrv', 'c20_2', 'c20_3', 'c60_2', 'c60_3'))
    rec('C9 polynomial cumulative returns', lab, 'thr x z(log RV)', f, 'thr_z'); rec('C9 polynomial cumulative returns', lab, 'thr', f, 'thr')

# C10, C11, C14: placebos and shape
for lab, mk in SETS.items():
    T = {}
    for m in mk:
        d = S[m].copy()
        eo = M.signals(d.re, d.rb * 0.0); d['thr_eq'] = eo.thr.reindex(d.index)
        for tg, nm in ((0.5, '50'), (0.8, '80')):
            g = M.signals(d.re, d.rb, tg); d[f'thr_{nm}'] = g.thr.reindex(d.index); d[f'calw4_{nm}'] = g.calw4.reindex(d.index)
        s = np.sign(d.thr) * np.sqrt(d.thr.abs()); d['thr_sqrt'] = s * d.thr.std() / s.std(); T[m] = d
    a = first(mk, T)
    U = {m: T[m].assign(thr=T[m].thr_eq) for m in mk}; f, _ = fit(U, mk, a, P.MAIN_END); rec('C10 equity-only placebo, in place', lab, 'placebo thr', f, 'thr')
    f, _ = fit(T, mk, a, P.MAIN_END, common=('thr', 'calw4', 'thr_eq')); rec('C10 equity-only placebo, beside', lab, 'thr', f, 'thr'); rec('C10 equity-only placebo, beside', lab, 'placebo thr', f, 'thr_eq')
    for nm in ('50', '80'):
        f, _ = fit(T, mk, a, P.MAIN_END, common=('thr', 'calw4', f'thr_{nm}', f'calw4_{nm}'))
        rec(f'C11 placebo {nm}/{100 - int(nm)} portfolio', lab, 'thr (60/40)', f, 'thr'); rec(f'C11 placebo {nm}/{100 - int(nm)} portfolio', lab, f'thr ({nm}/{100 - int(nm)})', f, f'thr_{nm}')
    f1, _ = fit(T, mk, a, P.MAIN_END); U = {m: T[m].assign(thr=T[m].thr_sqrt) for m in mk}; f2, _ = fit(U, mk, a, P.MAIN_END)
    rows.append(dict(check='C14 square-root shape', sample=lab, term='R2 linear / square-root', coef=f1.rsquared, se=f2.rsquared, note='coef column: linear R2; se column: square-root R2'))

# C12: foreign-signal placebo (each hold-out market's signal replaced by the next hold-out market's, as known at its close)
nxt = {m: P.PRIMARY[(i + 1) % len(P.PRIMARY)] for i, m in enumerate(P.PRIMARY)}
T = {m: S[m].assign(thr=P.common_part(S, m, [nxt[m]])) for m in P.PRIMARY}
f, _ = fit(T, P.PRIMARY, first(P.PRIMARY, T), P.MAIN_END); rec('C12 foreign-signal placebo', 'primary five', 'foreign thr', f, 'thr', note='CH<-KR, KR<-IT, IT<-FR, FR<-ES, ES<-CH')

# C15: mean-group estimate
for lab, mk in SETS.items():
    b = []
    for m in mk:
        r, _ = Bt.fit(S[m].loc[:P.MAIN_END], 'y_next', ['thr', 'calw4'] + P.terms(m)); b.append(r.params['thr'])
    b = np.array(b); rows.append(dict(check='C15 mean-group', sample=lab, term='thr', coef=b.mean(), se=b.std(ddof=1) / np.sqrt(len(b)), t=b.mean() / (b.std(ddof=1) / np.sqrt(len(b))), n=len(b)))

# C16: Calendar x last week split by sign (the volume control is not run: no local equity ETF with volume from 2013 was fixed in advance)
for lab, mk in SETS.items():
    T = {m: S[m].assign(calw4_neg=S[m].calw4.where(S[m].calw4 < 0, 0.0), calw4=S[m].calw4.where(S[m].calw4 > 0, 0.0)) for m in mk}
    f, _ = fit(T, mk, first(mk, T), P.MAIN_END, common=('thr', 'calw4', 'calw4_neg'))
    rec('C16 Calendar sign split', lab, 'positive', f, 'calw4'); rec('C16 Calendar sign split', lab, 'negative', f, 'calw4_neg')
rows.append(dict(check='C16 volume control', sample='', term='', note='not run: no equity ETF volume series was fixed before the hold-out'))

# C18 (diagnostic): overnight and intraday parts of the next-day equity return, hold-out primary five
T = {}; kept = []
for m in P.PRIMARY:
    he = RAW[m]['he']; o = he['Open'].reindex(S[m].index); c = he['Close'].reindex(S[m].index)
    if (o == c.shift(1)).mean() > 0.05: rows.append(dict(check='C18 diagnostic', sample=m, note='left out: open equals previous close on more than 5% of days')); continue
    d = S[m].copy(); d['on'] = (o / c.shift(1) - 1).shift(-1); d['id'] = (c / o - 1).shift(-1); T[m] = d; kept.append(m)
for part in ('on', 'id'):
    U = {m: T[m].assign(y_next=T[m][part]) for m in kept}
    if kept:
        f, _ = fit(U, kept, first(kept, U), P.END, post=True)
        rec('C18 diagnostic', ' '.join(kept), {'on': 'overnight: thr after March 2023', 'id': 'intraday: thr after March 2023'}[part], f, 'thr_P')

# C19: France, Italy, Spain on the euro-area bond leg
T = {}
eunh = pickle.load(open('a10_holdout_raw.pkl', 'rb'))['NL']['rb']
for m in ('FR', 'IT', 'ES'):
    j = pd.concat([RAW[m]['c'].rename('p'), eunh.rename('rb')], axis=1, join='inner').dropna(); d = M.signals(j.p.pct_change(), j.rb); d = P.add_state(d)
    l = pd.merge_asof(pd.DataFrame({'d': d.index}), USf.reset_index().rename(columns={USf.index.name or 'index': 'd'}), on='d', direction='backward', allow_exact_matches=False).set_index('d')
    T[m] = d.join(l).loc[P.SPEC[m][2]:P.END]
f, _ = fit(T, ['FR', 'IT', 'ES'], first(['FR', 'IT', 'ES'], T), P.MAIN_END)
for k in ('thr', 'calw4'): rec('C19 FR IT ES on euro-area bond leg', 'FR IT ES', k, f, k)
f, _ = fit(S, ['FR', 'IT', 'ES'], first(['FR', 'IT', 'ES'], S), P.MAIN_END)
for k in ('thr', 'calw4'): rec('C19 FR IT ES on own bond ETFs', 'FR IT ES', k, f, k)

out = pd.DataFrame(rows); out.to_csv('a10_checks.csv', index=False)
pd.set_option('display.width', 250); print(out.drop(columns=['se']).round(3).to_string(index=False))
