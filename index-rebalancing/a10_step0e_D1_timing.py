"""Amendment 10 final, sixth revision, disclosure: D1 timing placebo and date fixed effects within same-close groups,
discovery markets, main window. Writes merged_D1_timing.csv. Usage: PYTHONPATH=. python a10_step0e_D1_timing.py
The third specification adds signals from markets that close after the local close: it uses information unknown at the
close and is reported only to show it was discarded."""
import pandas as pd
import a4_step3_battery as Bt, a4_step2_main as M

S = Bt.build(Bt.raw()); ALL = ['US', 'UK', 'DE', 'CA', 'AU']; CLOSE = {'AU': 1, 'UK': 2, 'DE': 2, 'CA': 3, 'US': 3}

def mean_known(m, shift_later=True, all_prev=False):
    idx = S[m].index; cols = {}
    for k in ALL:
        s = S[k]['thr'].dropna().copy()
        if all_prev or (shift_later and CLOSE[k] > CLOSE[m]): s.index = s.index + pd.Timedelta(days=1)
        cols[k] = s.reindex(s.index.union(idx)).ffill(limit=5).reindex(idx)
    return pd.DataFrame(cols).mean(axis=1)

rows = []; T = {}
for m in ALL:
    d = S[m].copy(); c = mean_known(m)
    d['thr_common'] = c; d['common_lag'] = mean_known(m, all_prev=True); d['common_after'] = mean_known(m, shift_later=False)
    d['thr'] = d['thr'] - c; T[m] = d
for lab, extra in (('D1', ('thr_common',)), ('D1 + lagged common', ('thr_common', 'common_lag')),
                   ('D1 + lagged and after-close common (discarded: uses information after the close)', ('thr_common', 'common_lag', 'common_after'))):
    z = Bt.stack(T, ALL, *M.MAIN, extra=extra, common=('thr', 'calw4') + extra); r = Bt.ols_cluster(z)
    rows.append(dict(spec=lab, local=r.params['thr'], t_local=r.tvalues['thr'], common=r.params['thr_common'], t_common=r.tvalues['thr_common']))
for g, mk in {'Europe (UK, DE)': ['UK', 'DE'], 'Americas (US, CA)': ['US', 'CA']}.items():
    z = Bt.stack(S, mk, *M.MAIN); cnt = z.groupby(level=0).size(); z = z[z.index.isin(cnt[cnt >= 2].index)]
    X = [c for c in z.columns if c not in ('y', 'mkt')]
    zd = z[['y'] + X].astype(float) - z[['y'] + X].astype(float).groupby(level=0).transform('mean')
    zd = zd.loc[:, zd.abs().sum() > 1e-12]; zd['mkt'] = z['mkt']; r = Bt.ols_cluster(zd)
    rows.append(dict(spec=f'D2 within {g}', local=r.params['thr'], t_local=r.tvalues['thr']))
pd.DataFrame(rows).to_csv('merged_D1_timing.csv', index=False); print(pd.DataFrame(rows).round(3).to_string())
