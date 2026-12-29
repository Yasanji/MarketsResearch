"""Amendment 10 final: the registered pipeline (AMENDMENT10_FINAL.md, Sections 3 to 6 and 5a).

Builds the discovery panel (to 30 November 2026) and the hold-out panels, and runs H1 to H5, D1, D1b and D2 exactly as
locked in Section 5a. Checks (Section 7) are added in a10_checks.py.

  python a10_pipeline.py discovery   # test run on the five discovery markets (no hold-out data touched)
  python a10_pipeline.py holdout     # the single hold-out run (downloads hold-out equity data)

Signals, controls and the US-signal lag reuse a4_step2_main.signals and a4_step3_battery.build unchanged."""
import io, os, sys, json, pickle, requests, numpy as np, pandas as pd, yfinance as yf
from scipy import stats
import a4_step2_main as M, a4_step3_battery as Bt

END, MAIN_END, POST = '2026-11-30', '2023-03-17', '2023-03-20'
SEED, B = 20261228, 1999
MKT_TERMS = ['cal', 'week4', 'mom', 'ret']          # market-specific controls besides the US signals
US_TERMS = ['us_thr', 'us_calw4']
DISC = ['US', 'UK', 'DE', 'CA', 'AU']
PRIMARY = ['CH', 'KR', 'IT', 'FR', 'ES']
EURO = ['NL', 'BE', 'AT', 'FI', 'IE', 'PT']
EXT = ['JP', 'SG', 'SE', 'NZ']
MEANSET = DISC + PRIMARY                             # D1 common part: the ten markets named in Section 6
CLOSE = dict(NZ=0, AU=1, KR=2, JP=2, SG=2.5, CH=3, IT=3, FR=3, ES=3, NL=3, BE=3, AT=3, FI=3, IE=3, PT=3, UK=3, DE=3, SE=3, CA=4, US=4)
EUROPE_HOLD = ['CH', 'IT', 'FR', 'ES'] + EURO
GROUPS_DISC = {'Europe': ['UK', 'DE'], 'Americas': ['US', 'CA']}

# Section 3, 3a, 3b, 3c: tickers fixed before any hold-out equity data
EUNH = 'EUNH.DE'
SPEC = {'CH': (['^SSMI'], 'CSBGC0.SW', '2009-01-05'), 'KR': (['^KS11'], '148070.KS', '2012-10-22'),
        'ES': (['^IBEX'], 'IS0P.DE', '2013-05-08'), 'FR': (['^FCHI'], 'IFRB.AS', '2013-08-13'),
        'IT': (['FTSEMIB.MI'], 'IITB.MI', '2013-09-05'),
        'NL': (['^AEX'], EUNH, '2010-04-19'), 'BE': (['^BFX'], EUNH, '2010-04-19'), 'AT': (['^ATX'], EUNH, '2010-04-19'),
        'FI': (['^OMXH25', '^OMXHPI'], EUNH, '2010-04-19'), 'IE': (['^ISEQ'], EUNH, '2010-04-19'),
        'PT': (['PSI20.LS', '^PSI20'], EUNH, '2010-04-19'),
        'JP': (['^N225', '1306.T'], '2510.T', '2018-12-07'), 'SG': (['^STI'], 'A35.SI', '2009-01-02'),
        'SE': (['^OMX'], 'XACT-OBLIGATION.ST', '2017-02-09'), 'NZ': (['^NZ50'], 'NGB.NZ', '2021-07-14')}
H = {'User-Agent': 'Mozilla/5.0'}; get = lambda u: requests.get(u, headers=H, timeout=90)


# ---------------------------------------------------------------- data
def australia():   # copied from a4_step1_yields.py (that module runs its screen on import)
    cur = pd.read_csv(io.StringIO(get('https://www.rba.gov.au/statistics/tables/csv/f2-data.csv').content.decode('utf-8-sig')), skiprows=11, header=None, names=range(10))
    cur = pd.Series(pd.to_numeric(cur[4], errors='coerce').values, index=pd.to_datetime(cur[0], format='%d-%b-%Y', errors='coerce'))
    h = pd.read_excel(io.BytesIO(get('https://www.rba.gov.au/statistics/tables/xls-hist/f02dhist.xls').content), sheet_name='Data', header=None, skiprows=11)
    hist = pd.Series(pd.to_numeric(h[4], errors='coerce').values, index=pd.to_datetime(h[0], errors='coerce'))
    s = pd.concat([hist, cur]).dropna().sort_index(); s = s[~s.index.duplicated(keep='last')]
    return s / 100 if s.max() > 1 else s


def discovery_raw(cache='a10_discovery_raw.pkl'):
    if os.path.exists(cache): return pickle.load(open(cache, 'rb'))
    px = yf.download(['^GSPC', '^FTSE', '^GDAXIP', '^GDAXI', '^GSPTSE', '^AXJO', '^990100-USD-STRD', 'CADUSD=X', 'AUDUSD=X', 'GBPUSD=X', 'EURUSD=X'],
                     start='1997-01-01', end='2026-12-02', progress=False, auto_adjust=True)['Close']
    y = dict(US=M.ust(), UK=M.gilt(), DE=M.ecb(), CA=M.boc(), AU=australia())
    r = dict(px=px, y=y); pickle.dump(r, open(cache, 'wb')); return r


def add_state(d):
    """z(log RV): log of the standard deviation of the local equity return over the previous 22 trading days,
    standardised by its own expanding mean and standard deviation (at least 252 days)."""
    lr = np.log(d.re.rolling(22).std())
    d['zrv'] = (lr - lr.expanding(252).mean()) / lr.expanding(252).std()
    return d


def build_discovery():
    S = Bt.build(discovery_raw())
    for m in S: S[m] = add_state(S[m]).loc[:END]
    return S


def bond_leg(ticker, log):
    h = yf.Ticker(ticker).history(start='2008-01-01', end='2026-12-02', auto_adjust=False, actions=True)
    h.index = h.index.tz_localize(None).normalize(); h = h[h.index <= END]
    c = h['Close'].dropna(); r = c.pct_change()
    for dt in r.index[r.abs() > 0.05]:                      # Section 3b rule 8
        div = h['Dividends'].get(dt, 0.0) if 'Dividends' in h else 0.0
        if div > 0: r.loc[dt] = (c.loc[dt] + div) / c.shift(1).loc[dt] - 1; log.append(f'{ticker} {dt.date()}: distribution {div} added back')
        else: log.append(f'{ticker} {dt.date()}: move {r.loc[dt]:+.3f} unexplained, kept')
    return r, h


def equity_leg(tickers, bond_days, start, log):
    for t in tickers:
        h = yf.Ticker(t).history(start='2008-01-01', end='2026-12-02', auto_adjust=False)
        if len(h) == 0: log.append(f'{t}: no data, trying fallback'); continue
        h.index = h.index.tz_localize(None).normalize(); h = h[h.index <= END]
        c = h['Close'].dropna(); win = c[c.index >= pd.Timestamp(start) - pd.DateOffset(years=1)]
        gaps = np.busday_count(win.index[:-1].values.astype('datetime64[D]'), win.index[1:].values.astype('datetime64[D]')) - 1
        ref = bond_days[(bond_days >= win.index[0]) & (bond_days <= win.index[-1])]
        miss = 1 - len(win.index.intersection(ref)) / max(len(ref), 1)     # holidays proxied by the bond leg's calendar
        ok = gaps.max() <= 10 and miss <= 0.01
        log.append(f'{t}: first {win.index[0].date()}, longest gap {gaps.max()} weekdays, missing against bond calendar {miss:.2%}, {"passes" if ok else "FAILS"}')
        if ok: return c, h, t
    return None, None, None


def build_holdout(markets, US_frame, cache='a10_holdout_raw.pkl'):
    log = []; raw = pickle.load(open(cache, 'rb')) if os.path.exists(cache) else {}
    S = {}
    for m in markets:
        eq_t, bd_t, start = SPEC[m]
        if m not in raw:
            rb, hb = bond_leg(bd_t, log); c, he, used = equity_leg(eq_t, hb.index, start, log)
            raw[m] = dict(rb=rb, hb=hb, c=c, he=he, used=used); pickle.dump(raw, open(cache, 'wb'))
        x = raw[m]
        if x['c'] is None: log.append(f'{m}: dropped, equity rule failed'); continue
        j = pd.concat([x['c'].rename('p'), x['rb'].rename('rb')], axis=1, join='inner').dropna()
        d = M.signals(j.p.pct_change(), j.rb)
        d['re_next'] = d.re.shift(-1); d['rb_next'] = d.rb.shift(-1)
        d = add_state(d)
        l = pd.merge_asof(pd.DataFrame({'d': d.index}), US_frame.reset_index().rename(columns={US_frame.index.name or 'index': 'd'}),
                          on='d', direction='backward', allow_exact_matches=False).set_index('d')
        S[m] = d.join(l).loc[start:END]; S[m].attrs['equity'] = x['used']
    return S, log


# ---------------------------------------------------------------- panels and inference
def terms(m):
    return MKT_TERMS + ([] if m == 'US' else US_TERMS)


def panel(S, mk, a, b, common=('thr', 'calw4'), extra_mkt=(), post=False):
    parts = []
    for m in mk:
        if m not in S: continue
        mt = terms(m) + list(extra_mkt); d = S[m].loc[a:b].dropna(subset=list(common) + mt + ['y_next'])
        z = pd.DataFrame(index=d.index); z['y'] = d.y_next
        for k in common: z[k] = d[k]
        for k in mt + ['const']: z[f'{k}_{m}'] = d[k] if k != 'const' else 1.0
        if post:
            p = (d.index >= POST).astype(float)
            for c in list(z.columns[1:]): z[f'{c}_P'] = z[c] * p
        z['mkt'] = m; parts.append(z)
    return pd.concat(parts).fillna(0.0)


def within_date(z):
    cnt = z.groupby(level=0).size(); z = z[z.index.isin(cnt[cnt >= 2].index)]
    X = [c for c in z.columns if c != 'mkt']; v = z[X].astype(float)
    zd = v - v.groupby(level=0).transform('mean'); zd = zd.loc[:, zd.abs().sum() > 1e-12]
    keep = [c for c in zd.columns if c != 'y']; Xv = zd[keep].values; sel = []
    for j in range(len(keep)):                    # drop columns that the date demeaning made linearly dependent
        cand = sel + [j]
        if np.linalg.matrix_rank(Xv[:, cand]) == len(cand): sel.append(j)
    zd = zd[['y'] + [keep[j] for j in sel]]; zd['mkt'] = z['mkt']
    return zd


def weighted(z, w):
    """Row weights (sensitivity: euro-area-leg markets 1/6 each), applied as sqrt(w) to y and every regressor."""
    s = np.sqrt(z['mkt'].map(lambda m: w.get(m, 1.0)).values)[:, None]
    X = [c for c in z.columns if c != 'mkt']; out = z[X] * s; out['mkt'] = z['mkt']; return out


class Boot:
    """One Rademacher weight per calendar date, shared by every market and every test (Section 5a)."""
    def __init__(self, dates):
        self.dates = pd.DatetimeIndex(sorted(set(dates)))
        self.W = np.random.default_rng(SEED).choice([-1.0, 1.0], size=(B, len(self.dates)))
        self.pos = pd.Series(np.arange(len(self.dates)), index=self.dates)

    def run(self, z, k):
        u = pd.unique(z.index); w = self.W[:, self.pos.loc[u].values]
        p, t0, tb = Bt.wild(z, k, B=B, w=w); return p, t0, tb


def romano_wolf(t0, tb):
    t0 = np.abs(np.asarray(t0)); tb = np.abs(np.asarray(tb)); order = np.argsort(-t0); p = np.empty(len(t0)); prev = 0
    for i, j in enumerate(order):
        rest = order[i:]; mx = tb[:, rest].max(axis=1); pj = (1 + np.sum(mx >= t0[j])) / (len(mx) + 1)
        prev = max(prev, pj); p[j] = prev
    return p


def holm(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); out = np.empty(m); prev = 0
    for i, j in enumerate(o): prev = max(prev, min(1, (m - i) * p[j])); out[j] = prev
    return out


def common_part(S, m, meanset):
    idx = S[m].index; cols = {}
    for k in meanset:
        if k not in S: continue
        s = S[k]['thr'].dropna().copy()
        if CLOSE[k] > CLOSE[m]: s.index = s.index + pd.Timedelta(days=1)
        cols[k] = s.reindex(s.index.union(idx)).ffill(limit=5).reindex(idx)
    return pd.DataFrame(cols).mean(axis=1)


def lagged_common(S, m, meanset):
    idx = S[m].index; cols = {}
    for k in meanset:
        if k not in S: continue
        s = S[k]['thr'].dropna().copy(); s.index = s.index + pd.Timedelta(days=1)
        cols[k] = s.reindex(s.index.union(idx)).ffill(limit=5).reindex(idx)
    return pd.DataFrame(cols).mean(axis=1)


# ---------------------------------------------------------------- the registered tests
def primary(S, mk, boot, L=None, rows=None, label=''):
    rows = [] if rows is None else rows; first = pd.Timestamp(min(S[m].index[0] for m in mk if m in S))
    r = {}
    z1 = panel(S, mk, first, MAIN_END)
    for h, k in (('H1', 'thr'), ('H2', 'calw4')):
        f = Bt.ols_cluster(z1); p, t0, tb = boot.run(z1, k); r[h] = (f.params[k], f.bse[k], f.tvalues[k], p, t0, tb, len(z1))
    T = {m: S[m].assign(thr_z=S[m].thr * S[m].zrv) for m in mk if m in S}
    z3 = panel(T, mk, first, END, common=('thr', 'calw4', 'thr_z'), extra_mkt=('zrv',))
    f = Bt.ols_cluster(z3); p, t0, tb = boot.run(z3, 'thr_z'); r['H3'] = (f.params['thr_z'], f.bse['thr_z'], f.tvalues['thr_z'], p, t0, tb, len(z3))
    z4 = panel(S, mk, first, END, post=True)
    f = Bt.ols_cluster(z4); p, t0, tb = boot.run(z4, 'thr_P'); r['H4'] = (f.params['thr_P'], f.bse['thr_P'], f.tvalues['thr_P'], p, t0, tb, len(z4))
    if L is not None:
        T = {}
        for m in mk:
            if m not in S: continue
            d = S[m].copy()
            for v in ('pension', 'mcap', 'turnover'): d[f'thr_{v}'] = d.thr * (np.log(L[v][m]) - np.mean([np.log(L[v][q]) for q in mk if q in S]))
            T[m] = d
        z5 = panel(T, mk, first, MAIN_END, common=('thr', 'calw4', 'thr_pension', 'thr_mcap', 'thr_turnover'))
        f = Bt.ols_cluster(z5); p, t0, tb = boot.run(z5, 'thr_pension'); r['H5'] = (f.params['thr_pension'], f.bse['thr_pension'], f.tvalues['thr_pension'], p, t0, tb, len(z5))
    hs = [h for h in ('H1', 'H2', 'H3', 'H4') if h in r]
    rw = romano_wolf([r[h][4] for h in hs], np.column_stack([r[h][5] for h in hs]))
    allh = [h for h in ('H1', 'H2', 'H3', 'H4', 'H5') if h in r]; hp = holm([r[h][3] for h in allh])
    for i, h in enumerate(allh):
        coef, se, t, p = r[h][:4]
        rows.append(dict(sample=label, test=h, coef=coef, se=se, t=t, ci90_lo=coef - 1.645 * se, ci90_hi=coef + 1.645 * se,
                         wild_p=p, romano_wolf_p=rw[hs.index(h)] if h in hs else np.nan, holm_p=hp[i], n=r[h][6]))
    return rows


def decomposition(S, mk, boot, meanset, rows, label=''):
    first = pd.Timestamp(min(S[m].index[0] for m in mk if m in S)); T = {}
    for m in mk:
        if m not in S: continue
        d = S[m].copy(); c = common_part(S, m, meanset); d['thr_common'] = c; d['thr'] = d.thr - c
        d['common_lag'] = lagged_common(S, m, meanset); T[m] = d
    for lab, extra in (('D1', ('thr_common',)), ('D1b', ('thr_common', 'common_lag'))):
        z = panel(T, mk, first, MAIN_END, common=('thr', 'calw4') + extra); f = Bt.ols_cluster(z)
        for k, nm in (('thr', 'local part'), ('thr_common', 'common part')):
            p, _, _ = boot.run(z, k)
            rows.append(dict(sample=label, test=lab, term=nm, coef=f.params[k], se=f.bse[k], t=f.tvalues[k], wild_p=p, n=len(z)))
    return rows


def same_close(S, groups, boot, rows, label='', weights=None, full=False):
    for g, mk in groups.items():
        mk = [m for m in mk if m in S]
        if len(mk) < 2: continue
        first = pd.Timestamp(min(S[m].index[0] for m in mk)); z = within_date(panel(S, mk, first, END if full else MAIN_END))
        if weights: z = weighted(z, weights)
        f = Bt.ols_cluster(z)
        for k in ('thr', 'calw4'):
            p, _, _ = boot.run(z, k)
            rows.append(dict(sample=label, test='D2' + (' full window' if full else ''), group=g, markets=' '.join(mk), term=k,
                             coef=f.params[k], se=f.bse[k], t=f.tvalues[k], wild_p=p, n=len(z)))
    return rows


def run(S, sets, groups, meanset, L=None, tag='discovery'):
    boot = Boot(np.concatenate([S[m].index.values for m in S]))
    P, D, G = [], [], []
    def save(nm, rows):
        pd.DataFrame(rows).to_csv(f'a10_{tag}_{nm}.csv', index=False)
        print(f'\n== {tag}: {nm}\n' + pd.DataFrame(rows).round(4).to_string(), flush=True)
    for lab, mk in sets.items():
        primary(S, mk, boot, L=L, rows=P, label=lab); save('primary', P)
        decomposition(S, mk, boot, meanset, D, label=lab); save('decomposition', D)
    for lab, (gr, w) in groups.items():
        same_close(S, gr, boot, G, label=lab, weights=w)
        same_close(S, gr, boot, G, label=lab, weights=w, full=True); save('same_close', G)


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'discovery'
    SD = build_discovery()
    mi = pd.read_csv('a10_macro_inputs.csv').set_index('market')
    L = dict(pension=mi.pension_gdp.to_dict(), mcap=mi.mcap_gdp.to_dict(), turnover=mi.turnover.to_dict())
    if which == 'discovery':
        run(SD, {'discovery five': DISC}, {'discovery pairs': (GROUPS_DISC, None)}, meanset=DISC, L=L, tag='discovery')
    elif which == 'dryrun':     # exercises the hold-out data path on a seen market only (UK, gilt ETF IGLT.L)
        SPEC['UKX'] = (['^FTSE'], 'IGLT.L', '2009-01-02'); CLOSE['UKX'] = 3
        US_frame = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
        SH, log = build_holdout(['UKX'], US_frame, cache='a10_dryrun_raw.pkl'); print('\n'.join(log))
        S2 = {**SD, **SH}; L2 = {k: {**v, 'UKX': v['UK']} for k, v in L.items()}
        run(S2, {'dry run: UKX with US, CA': ['UKX', 'US', 'CA']}, {'dry run': ({'Europe': ['UKX', 'DE']}, {'UKX': 1 / 6})},
            meanset=['UKX', 'US', 'CA', 'DE', 'AU'], L=L2, tag='dryrun')
    elif which == 'holdout':      # the single hold-out run
        US_frame = SD['US'][['thr', 'calw4']].rename(columns={'thr': 'us_thr', 'calw4': 'us_calw4'})
        SH, log = build_holdout(PRIMARY + EURO + EXT, US_frame)
        open('a10_holdout_log.txt', 'w').write('\n'.join(log)); print('\n'.join(log))
        S = {**SD, **SH}
        sets = {'primary five': PRIMARY, 'euro bloc': EURO, 'primary five + euro bloc': PRIMARY + EURO,
                'appendix: extended block': EXT, 'appendix: all twenty': DISC + PRIMARY + EURO + EXT}
        groups = {'Europe four (own-ETF)': ({'Europe': ['CH', 'IT', 'FR', 'ES']}, None),
                  'Europe ten': ({'Europe': EUROPE_HOLD}, None),
                  'Europe ten, bloc weighted 1/6': ({'Europe': EUROPE_HOLD}, {m: 1 / 6 for m in EURO})}
        run(S, sets, groups, meanset=MEANSET, L=L, tag='holdout')
