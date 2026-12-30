"""Numbers of Tables S12 and S13 that can be computed from the tables of this folder: what other choices of ours give.
Usage: python first_choices.py  -> first_choices.json (about half a minute; files of this folder only)"""
import csv, json, os, shutil, subprocess, sys, tempfile, numpy as np
from tidelib import load, forecast, measured, read_q, SWING, EQ
HERE = os.path.dirname(os.path.abspath(__file__)); O = {}; at = lambda f: os.path.join(HERE, f)
def rows(f):
    with open(at(f), encoding='utf-8', newline='') as h: return list(csv.DictReader(h, delimiter='\t' if f.endswith('.tsv') else ','))
def three(L, p='x', e='ex'):
    x, y = np.array([r[p] for r in L]), np.array([r['swing'] for r in L]); w = 1 / (np.array([r['err'] for r in L])**2 + .06**2 + np.array([r[e] for r in L])**2); m = (w * y).sum() / w.sum()
    return dict(gauges=len(L), forecast=float((w * (y - x)**2).sum()), equilibrium=float((w * (y - 1)**2).sum()), best=float((w * (y - m)**2).sum()))
def line(x, y, w): A = np.c_[np.ones(len(x)), x]; return float(np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * y))[1])
def first_pass(c, d):
    """our first reading of a single year: the factor of the year for L2 only, none for K1, O1 and K2"""
    ql, qm, q = [complex(v) for v in read_q(c, d)]; a = {k: abs(v) for k, v in c.items()}; E = float(np.real(2 * (1 + q) / (1 - abs(q)**2) - 1)); F = (a['K1'] + a['O1']) / (a['M2'] + a['S2']); X = 2 / SWING * (.115 * a['K1']**2 + .187 * a['O1']**2)
    e = 2 * np.hypot(.0267 * .3 / .908 * a['M2'] / np.hypot(a['N2'], a['S2']), .02) / abs(1 - q)**2
    if F < .5: return E - .27 * q.real * 2 * X / a['M2']**2, float(e), F
    g = (c['K2'] - EQ['K2'] / EQ['S2'] * c['S2']) / (c['M2'] * c['K1'] * np.conj(c['O1'])); return E + float(g.real) * X, float(np.hypot(e, .04 * a['S2'] / (a['M2'] * a['K1'] * a['O1']) * X)), F
# ---- 1. first year against later years: the choices tried there
R = []
for g in load(at('yearly_constants.csv')):
    n = len(g['d']); i = np.arange(1, n)
    if g['source'] not in ('UHSLC', 'NOAA', 'RWS') or n < 13: continue
    i = i[np.array([np.sum(g['version'][i] == v) for v in g['version'][i]]) >= 3]
    if len(i) < 12 or np.ptp(g['d'][i]) < 18 * 365.25: continue
    m = measured(g['d'][i], g['version'][i], g['c']['M2'][i]); c = {k: v[0] for k, v in g['c'].items()}; f = forecast(c, g['d'][0]); p = first_pass(c, g['d'][0]); q = abs(complex(f['q']))
    c = {k: complex(np.median(v.real), np.median(v.imag)) for k, v in g['c'].items()}; w0, w4 = forecast(c), forecast(dict(c, K2=c['K2'] + .04 * c['S2']))      # lines of all years; the second with 0.04 S2 added to the surplus x of K2
    if np.median(abs(g['c']['M2'])) > 10 and m['err'] < .35 and q < .85: R.append(dict(w0=float(w0['M2']), w4=float(w4['M2']), ew=float(w0['err']), tonkin=any(n in g['name'] for n in ('Beihai', 'Dongfang', 'Haikou')), swing=m['swing'], err=m['err'], x=float(f['M2']), ex=float(f['err']), F=float(f['F']), x1=float(p[0]), ex1=p[1], F1=float(p[2]), agree=abs(complex(f['qL']) - complex(f['qM'])) <= max(.15, .3 * q)))
O['first year, F < 0.5'] = three([r for r in R if r['F'] < .5]); O['the same, only where the two readings of q agree'] = three([r for r in R if r['F'] < .5 and r['agree']])
O['first year, F < 0.5, first pass (factor of the year for L2 only)'] = three([r for r in R if r['F1'] < .5], 'x1', 'ex1')
O['first year, F from 0.5 to 6'] = three([r for r in R if .5 <= r['F'] < 6]); O['the same, first pass'] = three([r for r in R if .5 <= r['F1'] < 6], 'x1', 'ex1')
D = [r for r in R if .5 <= r['F'] < 6 and not r['tonkin']]; O['F from 0.5 to 6, lines of all years, without the Gulf of Tonkin'] = three(D, 'w0', 'ew'); O['the same, 0.04 S2 added to x'] = three(D, 'w4', 'ew')
# ---- 2. the 97 fixed forecasts: slope as the rule asked for it (free intercept), and the rules on N2 and S2 that were not scored on 27 December
P1, P2 = {r['id']: r for r in rows('sealed_forecast_1.tsv')}, {r['id']: r for r in rows('sealed_forecast_2.tsv')}
def fixed(files, tag):
    with tempfile.TemporaryDirectory() as d:
        L = [r for f in files for r in rows(f) if r['source'] in ('NOAA', 'RWS') and r.get('part') != 'before 1950']; h = [k for k in L[0] if k != 'part']
        with open(d + '/t.csv', 'w', encoding='utf-8', newline='') as f: w = csv.DictWriter(f, h, extrasaction='ignore'); w.writeheader(); w.writerows(L)
        G = load(d + '/t.csv')
    M, N, S, N_, W = [], [], [], [], []
    for g in G:
        r, s = P1.get(g['gauge']), P2.get(g['gauge']); one = np.zeros(len(g['d']))
        if r is None or len(one) < 12 or np.ptp(g['d']) < 18 * 365.25: continue
        m, mn, ms = [measured(g['d'], one, g['c'][k]) for k in ('M2', 'N2', 'S2')]
        if s['used'] == '1' and float(s['F']) >= .5 and m['err'] < .35: W.append((float(s['add']), m['swing'] - float(s['E']), 1 / (m['err']**2 + .0036 + float(s['err_add'])**2), g['gauge'] not in ('8726607', '9442396')))      # the two gauges that came in after the first opening
        if r['used'] != '1': continue
        E, law = float(r['E']), float(s['law_S2'])
        if m['err'] < .35: M.append((float(r['predicted_swing']), m['swing'], 1 / (m['err']**2 + .0036 + float(r['err_E'])**2)))
        if mn['err'] < .6 and np.median(abs(g['c']['N2'])) > 5: N.append((1 + law, mn['swing'], 1 / (mn['err']**2 + .0225)))
        if ms['err'] < .6 and np.median(abs(g['c']['S2'])) > 5: N_.append((1 + law, mn['swing'], 1 / (mn['err']**2 + .0225)))
        if ms['err'] < .6 and np.median(abs(g['c']['S2'])) > 5 and E < .85: S.append((law, ms['swing'], 1 / (ms['err']**2 + .0225)))
    M, N, S, N_, W = [np.array(v, float) for v in (M, N, S, N_, W)]; f = W[:, 3] == 1; O[tag] = dict(gauges=len(M), slope_free_intercept=line(*M.T), N2_gauges=len(N), N2_slope=line(*N.T), N2_gauges_limits_on_S2=len(N_), N2_slope_limits_on_S2=line(*N_.T), strong_daily_tide_gauges=len(W), slope_of_swing_minus_E_on_daily_term=line(*W[:, :3].T), the_same_at_the_gauges_of_the_first_opening=line(*W[f, :3].T), S2_gauges_E_below_085=len(S), S2_mean=float((S[:, 2] * S[:, 1]).sum() / S[:, 2].sum()), S2_mean_error=float(S[:, 2].sum()**-.5), S2_foretold=float((S[:, 2] * S[:, 0]).sum() / S[:, 2].sum()))
fixed(['yearly_constants.csv'], 'fixed forecasts, data as first read'); fixed(['yearly_constants.csv', 'added_station_years.csv'], 'fixed forecasts, all missing data')
# the limit on the two readings of q was widened from 0.15 to max(0.15, 0.3|q|) before the forecasts were fixed: scores with the old limit
FL = [l.rstrip('\n').split('\t') for l in open(at('forecasts_2571_flagged.tsv'), encoding='utf-8') if l[0] != '#']; FL = {r[0]: dict(zip(FL[0], r)) for r in FL[1:]}; cq = lambda s: complex(s.replace('i', 'j')); gap = lambda n: abs(cq(FL[n]['q_L']) - cq(FL[n]['q_MU'])); J = json.load(open(at('complete_data.json'), encoding='utf-8'))['fixed_forecasts']
O['fixed forecasts, marked for use'] = dict(all=sum(r['used'] == '1' for r in P1.values()), with_limit_015=sum(r['used'] == '1' and gap(r['ticon_name']) < .15 for r in P1.values()))
for k, tag in (('as_printed', 'data as first read'), ('all_missing_data', 'all missing data')): O[f'fixed forecasts, limit 0.15, {tag}'] = three([r for r in J[k] if gap(r['name']) < .15], 'first', 'ferr')
# ---- 3. yearly windows laid out anew over the whole records (52 gauges), otherwise all missing data
def scores(L):
    h = [k for k in L[0] if k != 'part']
    with tempfile.TemporaryDirectory() as d:
        for f in ('recompute.py', 'tidelib.py', 'sealed_forecast_1.tsv', 'sealed_forecast_2.tsv', 'forecasts_2571.tsv', 'printed_swings.csv', 'amin_1987.csv', 'artificial_harbours.csv', 'channels.csv'): shutil.copy(at(f), d)
        with open(d + '/yearly_constants.csv', 'w', encoding='utf-8', newline='') as f: w = csv.DictWriter(f, h, lineterminator='\n', extrasaction='ignore'); w.writeheader(); w.writerows(L)
        p = subprocess.run([sys.executable, '-B', 'recompute.py'], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        if p.returncode: raise SystemExit('recompute.py failed:\n' + p.stderr[-1500:])
        N = json.load(open(d + '/numbers.json'))
    b, l, t = next(r for r in N['baseline'] if r['d'] == 3 and r['set'] == 'all'), N['baseline_letter'], lambda r: dict(gauges=r['n'], forecast=r['chi'], equilibrium=r['chitext'], best=r['chibest']); s = lambda r: {k: r[k] for k in ('n', 'miss_year', 'miss_near', 'rms_year', 'rms_near', 'year_closer')}
    return dict(first_year=t(N['world_first']), fixed_forecasts=t(N['sealed']), nearest_long_record=s(b), the_same_by_the_letter_of_the_rule=s(l))
U = rows('unbroken_windows.csv'); anew = {(r['source'], r['gauge']) for r in U}; O['windows laid out anew'] = dict(gauges_with_new_windows=len(anew), **scores([r for r in rows('yearly_constants.csv') + [r for r in rows('added_station_years.csv') if r['part'] != 'before 1950'] if (r['source'], r['gauge']) not in anew] + U))
with open(at('first_choices.json'), 'w', encoding='utf-8') as f: json.dump(O, f, indent=1)
for k, v in O.items(): print(k, json.dumps({a: round(b, 4) if isinstance(b, float) else b for a, b in v.items()} if k != 'windows laid out anew' else v))
