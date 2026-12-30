"""Amendment 10, step 0: the five seen markets on two bond-return bases (with and without carry),
and the break test after March 2023 with every coefficient free. Writes merged_reconcile.csv.
Usage: PYTHONPATH=. python a10_step0_reconcile.py"""
import numpy as np, pandas as pd
import a4_step3_battery as Bt, a4_step2_main as M

R = Bt.raw(); S_common = Bt.build(R); _bond = Bt.bond
def bond_carry(yld, dates, zero=False):
    rb = _bond(yld, dates, zero); a = yld.reindex(yld.index.union(dates)).ffill(limit=5).reindex(dates)
    return rb + a.shift(1) * pd.Series(dates, index=dates).diff().dt.days / 365.0
Bt.bond = bond_carry; S_carry = Bt.build(R); Bt.bond = _bond
ALL, NEW = ['US', 'UK', 'DE', 'CA', 'AU'], ['CA', 'AU']; rows = []
for lab, S in (('common (price, no carry)', S_common), ('carry in bond return', S_carry)):
    for m in ALL:
        r, d = Bt.fit(S[m].loc[M.MAIN[0]:M.MAIN[1]], 'y_next', Bt.cols(m))
        for k in ('thr', 'calw4'): rows.append(dict(basis=lab, test=m, signal=k, coef=r.params[k], t=r.tvalues[k], n=len(d)))
    for g, mk in (('pooled CA+AU', NEW), ('pooled all five', ALL), ('pooled four (ex DE)', ['US', 'UK', 'CA', 'AU'])):
        r = Bt.ols_cluster(Bt.stack(S, mk, *M.MAIN))
        for k in ('thr', 'calw4'): rows.append(dict(basis=lab, test=g, signal=k, coef=r.params[k], t=r.tvalues[k]))
pd.DataFrame(rows).to_csv('merged_reconcile.csv', index=False)

def free_break(S, mk):
    parts = []
    for m in mk:
        c = Bt.cols(m); d = S[m].loc[M.MAIN[0]:M.END].dropna(subset=c + ['y_next']); p = (d.index >= M.POST).astype(float)
        z = pd.DataFrame(index=d.index); z['y'] = d.y_next
        for k in ('thr', 'calw4'): z[k] = d[k]; z[f'{k}_post'] = d[k] * p
        for k in [k for k in c if k not in ('thr', 'calw4')] + ['const']:
            v = d[k] if k != 'const' else 1.0; z[f'{k}_{m}'] = v; z[f'{k}_{m}_post'] = v * p
        z['mkt'] = m; parts.append(z)
    return Bt.ols_cluster(pd.concat(parts).fillna(0.0))
for g, mk in (('pooled CA+AU', NEW), ('pooled all five', ALL), ('pooled four (ex DE)', ['US', 'UK', 'CA', 'AU'])):
    r = free_break(S_common, mk); print(g, {k: (round(r.params[k], 3), round(r.tvalues[k], 2)) for k in ('thr', 'thr_post', 'calw4', 'calw4_post')})
