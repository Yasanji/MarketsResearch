"""Consolidated Amendment 10, disclosure: the Threshold signal split into a common part (the cross-market mean on the
day, over the markets observed that day) and a local part (the market's deviation from it). Seen markets, main window.
Writes merged_common_local.csv. Usage: PYTHONPATH=. python a10_step0d_common_local.py"""
import numpy as np, pandas as pd
import a4_step3_battery as Bt, a4_step2_main as M

S = Bt.build(Bt.raw()); ALL, NONUS = ['US', 'UK', 'DE', 'CA', 'AU'], ['UK', 'DE', 'CA', 'AU']
rows = []

CLOSE = {'AU': 1, 'UK': 2, 'DE': 2, 'CA': 3, 'US': 3}   # close order in UTC; equal numbers close together

def known_at_close(m):
    """Mean of all five markets' Threshold signals as known at market m's close on each of its dates:
    a market closing at or before m enters with that day's value, one closing later with its previous value."""
    idx = S[m].index; cols = {}
    for k in ALL:
        s = S[k]['thr'].dropna()
        if CLOSE[k] > CLOSE[m]: s = s.copy(); s.index = s.index + pd.Timedelta(days=1)   # usable only from the next calendar day
        cols[k] = s.reindex(s.index.union(idx)).ffill(limit=5).reindex(idx)
    return pd.DataFrame(cols).mean(axis=1)

def split(mk, us_controls=False):
    T = {}; us = S['US']['xa']
    for m in mk:
        d = S[m].copy(); d['thr_common'] = known_at_close(m); d['thr'] = d['thr'] - d['thr_common']
        if us_controls:
            nxt = pd.Series(d.index, index=d.index).shift(-1)
            d['us_same'] = us.reindex(nxt.values).values; d['us_prev'] = us.reindex(d.index).values
        T[m] = d
    return T

for lab, mk, usc in (('all five', ALL, False), ('four non-US', NONUS, False), ('four non-US, + US moves', NONUS, True)):
    T = split(mk, usc); extra = ('thr_common',) + (('us_same', 'us_prev') if usc else ())
    z = Bt.stack(T, mk, *M.MAIN, extra=extra, common=('thr', 'calw4', 'thr_common')); r = Bt.ols_cluster(z)
    for k, name in (('thr_common', 'common part'), ('thr', 'local part')):
        p, _, _ = Bt.wild(z, k, B=999)
        rows.append(dict(panel=lab, term=name, coef=r.params[k], t=r.tvalues[k], wild_p=p, n=len(z)))
    sd = T[mk[0]][['thr', 'thr_common']].loc[M.MAIN[0]:M.MAIN[1]].std()
    rows[-1]['sd_local_first_mkt'] = sd['thr']; rows[-2]['sd_common'] = sd['thr_common']
res = pd.DataFrame(rows); res.to_csv('merged_common_local.csv', index=False); print(res.round(4).to_string())
