"""Exploratory (after the hold-out): audit of the single-market outliers Italy and New Zealand, as asked in review.
For each: the largest daily index and bond-leg moves, the estimate without the 1% largest |next-day| returns, without
each calendar year in turn, and with the bond-leg large-move days removed. Writes a10x_audit_outliers.csv."""
import numpy as np, pandas as pd
import a10_pipeline as P, a4_step3_battery as Bt

SD = P.build_discovery()
USf = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, _ = P.build_holdout(['IT', 'NZ'], USf)
rows = []
for m in ('IT', 'NZ'):
    d = SH[m].loc[:P.MAIN_END]; X = ['thr', 'calw4'] + P.terms(m)
    base, dd = Bt.fit(d, 'y_next', X)
    rows.append(dict(market=m, spec='as reported', thr=base.params['thr'], t=base.tvalues['thr'], n=len(dd)))
    big_e = d.re.abs().sort_values(ascending=False).head(5); big_b = d.rb.abs().sort_values(ascending=False).head(5)
    rows.append(dict(market=m, spec='largest equity moves', note='; '.join(f'{i.date()} {d.re[i]:+.3f}' for i in big_e.index)))
    rows.append(dict(market=m, spec='largest bond-leg moves', note='; '.join(f'{i.date()} {d.rb[i]:+.3f}' for i in big_b.index)))
    cut = dd.y_next.abs().quantile(0.99); r, z = Bt.fit(dd[dd.y_next.abs() <= cut], 'y_next', X)
    rows.append(dict(market=m, spec='without the 1% largest next-day returns', thr=r.params['thr'], t=r.tvalues['thr'], n=len(z)))
    r, z = Bt.fit(dd[dd.rb.abs() <= 0.02], 'y_next', X)
    rows.append(dict(market=m, spec='without bond-leg days beyond 2%', thr=r.params['thr'], t=r.tvalues['thr'], n=len(z)))
    for y in sorted(set(dd.index.year)):
        r, z = Bt.fit(dd[dd.index.year != y], 'y_next', X)
        rows.append(dict(market=m, spec=f'without {y}', thr=r.params['thr'], t=r.tvalues['thr'], n=len(z)))
out = pd.DataFrame(rows); out.to_csv('a10x_audit_outliers.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 120); print(out.round(3).to_string(index=False))
