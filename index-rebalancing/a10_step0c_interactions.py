"""Clarification 10.3, disclosure: three interaction checks on the seen markets (main window, common basis).
I1 direction: Threshold split into positive and negative drift (all five markets).
I2 agreement: Threshold x 1[local and lagged US Threshold share a sign] (UK, DE, CA, AU).
I3 quarter-end: Calendar x last week x 1[March, June, September, December] (all five).
Writes merged_interactions.csv. Usage: PYTHONPATH=. python a10_step0c_interactions.py"""
import numpy as np, pandas as pd
import a4_step3_battery as Bt, a4_step2_main as M

S = Bt.build(Bt.raw()); ALL, NONUS = ['US', 'UK', 'DE', 'CA', 'AU'], ['UK', 'DE', 'CA', 'AU']
rng = np.random.default_rng(20261228); rows = []

def run(T, mk, extra, common, test, keys):
    z = Bt.stack(T, mk, *M.MAIN, extra=extra, common=common); r = Bt.ols_cluster(z)
    for k in keys:
        p, t0, _ = Bt.wild(z, k, B=999, w=None)
        rows.append(dict(test=test, term=k, coef=r.params[k], t=r.tvalues[k], wild_p=p, n=len(z)))
    return r, z

# I1 direction: 'thr' carries the positive part, 'thr_neg' the negative part
T = {}
for m in ALL:
    d = S[m].copy(); d['thr_neg'] = d.thr.where(d.thr < 0, 0.0); d['thr'] = d.thr.where(d.thr > 0, 0.0); T[m] = d
r, z = run(T, ALL, ('thr_neg',), ('thr', 'calw4', 'thr_neg'), 'I1 direction', ('thr', 'thr_neg'))
X = [c for c in z.columns if c not in ('y', 'mkt')]; V = r.cov_params(); i, j = 'thr', 'thr_neg'
diff = r.params[j] - r.params[i]; se = np.sqrt(V.loc[i, i] + V.loc[j, j] - 2 * V.loc[i, j])
from scipy import stats
rows.append(dict(test='I1 direction', term='neg minus pos', coef=diff, t=diff / se, wild_p=2 * stats.norm.sf(abs(diff / se)), n=len(z)))  # normal p, clustered by date

# I2 agreement with the lagged US Threshold
T = {}
for m in NONUS:
    d = S[m].copy(); d['thr_agree'] = d.thr * (np.sign(d.thr) == np.sign(d.us_thr)).astype(float); T[m] = d
run(T, NONUS, ('thr_agree',), ('thr', 'calw4', 'thr_agree'), 'I2 agreement', ('thr', 'thr_agree'))

# I3 quarter-end months
T = {}
for m in ALL:
    d = S[m].copy(); d['calw4_q'] = d.calw4 * d.index.month.isin([3, 6, 9, 12]).astype(float); T[m] = d
run(T, ALL, ('calw4_q',), ('thr', 'calw4', 'calw4_q'), 'I3 quarter-end', ('calw4', 'calw4_q'))

res = pd.DataFrame(rows)
# Holm over the three interaction terms (exploratory: Romano-Wolf is registered for the new markets)
k = res.term.isin(['neg minus pos', 'thr_agree', 'calw4_q'])
ps = res.loc[k, 'wild_p'].sort_values(); m_ = len(ps); adj = np.maximum.accumulate([(m_ - n) * p for n, p in enumerate(ps)])
res.loc[ps.index, 'holm_p'] = np.minimum(adj, 1)
res.to_csv('merged_interactions.csv', index=False); print(res.round(4).to_string())
