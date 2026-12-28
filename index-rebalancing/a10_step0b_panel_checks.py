"""Clarification 10.2, disclosure: date fixed effects and the US global-move control on the seen markets.
Writes merged_dateFE.csv and merged_usnorm.csv. Usage: PYTHONPATH=. python a10_step0b_panel_checks.py"""
import numpy as np, pandas as pd
import a4_step3_battery as Bt, a4_step2_main as M

S = Bt.build(Bt.raw())

out = []
for g, mk in (('all five', ['US', 'UK', 'DE', 'CA', 'AU']), ('four ex DE', ['US', 'UK', 'CA', 'AU'])):
    z = Bt.stack(S, mk, *M.MAIN); r0 = Bt.ols_cluster(z)
    cnt = z.groupby(level=0).size(); z2 = z[z.index.isin(cnt[cnt >= 2].index)]
    X = [c for c in z2.columns if c not in ('y', 'mkt')]
    zd = z2[['y'] + X].astype(float) - z2[['y'] + X].astype(float).groupby(level=0).transform('mean')
    zd = zd.loc[:, zd.abs().sum() > 1e-12]; zd['mkt'] = z2['mkt']
    r1 = Bt.ols_cluster(zd)
    sig = pd.concat({m: S[m].loc[M.MAIN[0]:M.MAIN[1], 'thr'] for m in mk}, axis=1).dropna()
    common = 1 - sig.sub(sig.mean(1), axis=0).var().mean() / sig.var().mean()
    for k in ('thr', 'calw4'):
        out.append(dict(panel=g, signal=k, pooled_coef=r0.params[k], pooled_t=r0.tvalues[k], dateFE_coef=r1.params[k],
                        dateFE_t=r1.tvalues[k], n_dateFE=len(zd), share_thr_var_common=common if k == 'thr' else np.nan))
pd.DataFrame(out).to_csv('merged_dateFE.csv', index=False)

us = S['US']['xa']; mk = ['UK', 'DE', 'CA', 'AU']; T = {}
for m in mk:
    d = S[m].copy(); nxt = pd.Series(d.index, index=d.index).shift(-1)
    d['us_same'] = us.reindex(nxt.values).values; d['us_prev'] = us.reindex(d.index).values; T[m] = d
out = []
for lab, extra in (('baseline', ()), ('+ US same day', ('us_same',)), ('+ US same and previous day', ('us_same', 'us_prev'))):
    z = Bt.stack(T, mk, *M.MAIN, extra=extra); r = Bt.ols_cluster(z)
    out.append(dict(spec=lab, thr=r.params['thr'], t_thr=r.tvalues['thr'], calw4=r.params['calw4'], t_cal=r.tvalues['calw4'], n=len(z), r2=r.rsquared))
pd.DataFrame(out).to_csv('merged_usnorm.csv', index=False)
print(open('merged_dateFE.csv').read(), open('merged_usnorm.csv').read())
