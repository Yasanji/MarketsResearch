"""Runs only the appendix twenty-market pool of the holdout mode (descriptive; it timed out in the main run), with the
same code, data and seed. Writes a10_holdout_pool_primary.csv and a10_holdout_pool_decomposition.csv."""
import numpy as np, pandas as pd
import a10_pipeline as P
SD = P.build_discovery(); mi = pd.read_csv('a10_macro_inputs.csv').set_index('market')
L = dict(pension=mi.pension_gdp.to_dict(), mcap=mi.mcap_gdp.to_dict(), turnover=mi.turnover.to_dict())
USf = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
SH, _ = P.build_holdout(P.PRIMARY + P.EURO + P.EXT, USf); S = {**SD, **SH}
boot = P.Boot(np.concatenate([S[m].index.values for m in S]))
mk = [m for m in P.DISC + P.PRIMARY + P.EURO + P.EXT if m in S]; Pr, D = [], []
P.primary(S, mk, boot, L=L, rows=Pr, label='appendix: all markets with data'); pd.DataFrame(Pr).to_csv('a10_holdout_pool_primary.csv', index=False)
P.decomposition(S, mk, boot, P.MEANSET, D, label='appendix: all markets with data'); pd.DataFrame(D).to_csv('a10_holdout_pool_decomposition.csv', index=False)
print(pd.DataFrame(Pr).round(4).to_string()); print(pd.DataFrame(D).round(4).to_string())
