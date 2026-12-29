"""Runs only the registered D2 stage of a10_pipeline.py on the cached hold-out data (a10_holdout_raw.pkl), with the
same code, groups, weights and bootstrap seed as the holdout mode. Used because the appendix twenty-market stage,
which precedes D2 in the holdout mode, is slow. Writes a10_holdout_same_close.csv."""
import pandas as pd, numpy as np
import a10_pipeline as P
SD = P.build_discovery()
US_frame = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, log = P.build_holdout(P.PRIMARY + P.EURO + P.EXT, US_frame)
S = {**SD, **SH}
boot = P.Boot(np.concatenate([S[m].index.values for m in S]))     # same dates and seed as the holdout mode
groups = {'Europe four (own-ETF)': ({'Europe': ['CH', 'IT', 'FR', 'ES']}, None),
          'Europe ten': ({'Europe': P.EUROPE_HOLD}, None),
          'Europe ten, bloc weighted 1/6': ({'Europe': P.EUROPE_HOLD}, {m: 1 / 6 for m in P.EURO})}
G = []
for lab, (gr, w) in groups.items():
    P.same_close(S, gr, boot, G, label=lab, weights=w)
    P.same_close(S, gr, boot, G, label=lab, weights=w, full=True)
    pd.DataFrame(G).to_csv('a10_holdout_same_close.csv', index=False)
print(pd.DataFrame(G).round(4).to_string())
