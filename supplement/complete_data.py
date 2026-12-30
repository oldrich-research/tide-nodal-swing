"""What the station-years missed at first change. Adds the rows of added_station_years.csv to yearly_constants.csv in a temporary folder, runs the unchanged recompute.py there for each set of rows, and writes
complete_data.json (every statistic of numbers.json for each set, and the fixed forecasts gauge by gauge) and complete_data_tables.tex (tables of Sec. S7).
Usage: python complete_data.py   (about two minutes; files of this folder only). yearly_constants.csv and the fixed forecasts are only read."""
import csv, json, os, shutil, subprocess, sys, tempfile, numpy as np
from tidelib import LINES, SPEED, EQ, SWING
HERE = os.path.dirname(os.path.abspath(__file__)); NEED = ['recompute.py', 'tidelib.py', 'sealed_forecast_1.tsv', 'sealed_forecast_2.tsv', 'forecasts_2571.tsv', 'printed_swings.csv', 'amin_1987.csv', 'artificial_harbours.csv', 'channels.csv']
ALL = ['dutch', 'lost gauge', 'early years']
SETS = [('as printed', [], 0), ('Dutch years', ['dutch'], 0), ('the nine NOAA gauges', ['lost gauge'], 0), ('these and early NOAA years', ['lost gauge', 'early years'], 0), ('all missing data', ALL, 0), ('and NOAA before 1950', ALL + ['before 1950'], 0), ('and filter, clocks corrected', ALL + ['before 1950'], 2), ('as printed, filter corrected', [], 1)]
SPEED = dict(SPEED, NU2=28.5125831, LAM2=29.4556253, K1=15.0410686, O1=13.9430356, M4=57.9682084)      # degrees an hour
def passed(name, line):
    """part of a line that the filter lets through: triangle of nine 15-minute readings, or 1-2-1 over three"""
    w = {'nine': [1, 2, 3, 4, 5, 4, 3, 2, 1], 'three': [1, 2, 1], '': [1]}[name]; k = np.arange(len(w)) - len(w) // 2; return float(np.dot(w, np.cos(np.radians(SPEED[line] * .25 * k))) / sum(w))
def run(parts, fix):
    with open(os.path.join(HERE, 'yearly_constants.csv'), encoding='utf-8', newline='') as f: R = list(csv.reader(f))
    with open(os.path.join(HERE, 'added_station_years.csv'), encoding='utf-8', newline='') as f: A = list(csv.reader(f))
    if A[0][1:] != R[0]: raise SystemExit('added_station_years.csv: columns differ from yearly_constants.csv')
    head = R[0]; R = R[1:] + [r[1:] for r in A[1:] if r[0] in parts]
    if fix:
        with open(os.path.join(HERE, 'uhslc_corrections.csv'), encoding='utf-8', newline='') as f: C = list(csv.DictReader(f))
        for r in R:
            y = 2000 + (float(r[6]) + .5) / 365.25
            for c in C:
                if r[0] != 'UHSLC' or (r[1], r[2].lower()) != (c['gauge'], c['version']) or not float(c['from_year']) <= y < float(c['to_year']) or (fix == 1 and not c['filter']): continue
                for n in LINES: i = head.index(n + '_re'); z = complex(float(r[i]), float(r[i+1])) / passed(c['filter'], n) * np.exp(1j * np.radians(SPEED[n] * float(c['hours_ahead']))); r[i], r[i+1] = f'{z.real:.4f}', f'{z.imag:.4f}'
    with tempfile.TemporaryDirectory() as d:
        for f in NEED: shutil.copy(os.path.join(HERE, f), d)
        with open(os.path.join(d, 'yearly_constants.csv'), 'w', encoding='utf-8', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(R)
        p = subprocess.run([sys.executable, '-B', 'recompute.py'], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        if p.returncode: raise SystemExit('recompute.py failed:\n' + p.stderr[-1500:])
        return json.load(open(os.path.join(d, 'numbers.json'))), json.load(open(os.path.join(d, 'gauges_sealed.json'))), json.load(open(os.path.join(d, 'gauges_first_year.json')))
def second_order(name):
    """second-order term of Sec. S1 for a fixed forecast, from the TICON-4 lines it was made with"""
    r = FLAG[name]; q = [complex(r[k].replace('i', 'j')) for k in ('q_L', 'q_MU')]; a, b = float(r['N2_cm']) ** 2, float(r['S2_cm']) ** 2; q = (a * q[0] + b * q[1]) / (a + b); E = abs(1 + q) ** 2 / (1 - abs(q) ** 2); D = ((1 + q) / (1 - abs(q) ** 2)).real
    return .5 * (1 - E ** 2) * (float(r['S2_cm']) / float(r['M2_cm']) / D) ** 2 * (1 + (1 + .286 / SWING) * (EQ['K2'] / EQ['S2']) ** 2)
def lean(L):
    d = np.array([r['swing'] - r['first'] for r in L]); w = 1 / np.array([r['err'] ** 2 + r['ferr'] ** 2 + .0036 for r in L]); t = d - [r['second'] for r in L]; f = lambda v: float((w * v).sum() / w.sum())
    return dict(n=len(L), mean=float(d.mean()), median=float(np.median(d)), above=int((d > 0).sum()), weighted=f(d), weighted_err=float(w.sum() ** -.5), chi=float((w * d ** 2).sum()), mean_with_second_order=float(t.mean()), weighted_with_second_order=f(t), chi_with_second_order=float((w * t ** 2).sum()))
if __name__ == '__main__':
    L = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'forecasts_2571_flagged.tsv'), encoding='utf-8') if l[0] != '#']; FLAG = {r[0]: dict(zip(L[0], r)) for r in L[1:]}; OUT = {}; FIX = {}; FIRST = {}
    for lab, parts, fix in SETS:
        N, S, W = run(parts, fix); OUT[lab] = dict(added=parts, corrected=['', 'filter', 'filter and clocks'][fix], numbers=N); FIX[lab] = [dict(r, second=second_order(r['name'])) for r in S]; FIRST[lab] = {r['gauge']: r for r in W if r['source'] == 'NOAA'}; a, b = N['world_first'], N['sealed']; print(f"{lab:30s} first year: {a['n']} gauges, {a['waters']} chains, {a['chi']:.0f} {a['chitext']:.0f} {a['chibest']:.0f}, slope {a['slope']:.2f} ({a['lo']:.2f}-{a['hi']:.2f}), rank {a['rank']:.2f} | fixed: {b['n']}, {b['waters']}, {b['chi']:.0f} {b['chitext']:.0f} {b['chibest']:.0f}, {b['slope']:.2f}, {b['rank']:.2f}", flush=True)
    P, Q = 'as printed', 'all missing data'; old = {r['id'] for r in FIX[P]}; new = [r for r in FIX[Q] if r['id'] not in old]; us = [r for r in FIX[P] if r['set'] == 'US']
    LEAN = dict(first_read=lean(FIX[P]), first_read_USA=lean(us), first_read_Netherlands=lean([r for r in FIX[P] if r['set'] == 'NL']), read_later=lean(new), first_read_USA_37_years_or_more=lean([r for r in us if r['span'] >= 37]), first_read_USA_shorter=lean([r for r in us if r['span'] < 37]), with_all_missing_data=lean(FIX[Q]))
    json.dump(dict(sets=OUT, fixed_forecasts=dict(as_printed=FIX[P], all_missing_data=FIX[Q]), measured_minus_foretold=LEAN), open(os.path.join(HERE, 'complete_data.json'), 'w'), indent=1, default=float)
    for k, v in LEAN.items(): print(f'{k:34s}', {a: round(b, 3) for a, b in v.items()})
    A, B = OUT[P]['numbers'], OUT[Q]['numbers']; o = []; T = lambda name, rows: o.append('\\newcommand{\\' + name + '}{' + ''.join(' & '.join(r) + '\\\\\n' for r in rows) + '}')
    LAB = dict(zip([s[0] for s in SETS], ['As printed', 'All Dutch years', 'The nine NOAA gauges', '\\quad and early years at eight others', 'All missing data', '\\quad and NOAA years before 1950', '\\quad and filter, clocks corrected', 'As printed, filter corrected']))
    for name, k in (('TabMissFirst', 'world_first'), ('TabMissFixed', 'sealed')): T(name, [[LAB[s], str(d['numbers'][k]['n']), str(d['numbers'][k]['waters']), *(f"{d['numbers'][k][q]:.0f}" for q in ('chi', 'chitext', 'chibest')), f"{d['numbers'][k]['slope']:.2f} ({d['numbers'][k]['lo']:.2f}--{d['numbers'][k]['hi']:.2f})", f"{d['numbers'][k]['rank']:.2f}"] for s, d in OUT.items()])
    with open(os.path.join(HERE, 'added_station_years.csv'), encoding='utf-8', newline='') as f: Y = [r for r in csv.DictReader(f) if r['part'] in ALL]
    with open(os.path.join(HERE, 'yearly_constants.csv'), encoding='utf-8', newline='') as f: Y += [r for r in csv.DictReader(f) if r['source'] == 'NOAA']
    with open(os.path.join(HERE, 'sealed_forecast_1.tsv'), encoding='utf-8') as f: S1 = {r['id']: r for r in csv.DictReader(f, delimiter='\t')}
    lost = sorted({r['gauge'] for r in Y if r.get('part') == 'lost gauge'}); rows = []; done = {r['id']: r for r in new}; e = lambda v, s: f'{v:.2f}({100 * s:.0f})'
    for i in lost + sorted(set(done) - set(lost)):
        y = [2000 + (float(r['days_from_J2000']) + .5) / 365.25 for r in Y if r['source'] == 'NOAA' and r['gauge'] == i]; n = i, S1[i]; r, w = done.get(i), FIRST[Q].get(i); name = ' '.join(q if q[0].isdigit() else q.capitalize() for q in S1[i]['ticon_name'].split('-')[0].split('_'))
        why = '$^a$' if S1[i]['used'] != '1' else '$^b$' if max(y) - min(y) < 18 else ''
        rows.append([name, f'{int(min(y))}--{int(max(y))}', str(len(y)), e(float(S1[i]['predicted_swing']), float(S1[i]['err_E'])), e(r['swing'], r['err']) if r else why, f"{r['swing'] - r['first']:+.2f}" if r else '', f"{r['second']:.3f}" if r else '', e(w['first'], w['ferr']) if w else '', e(w['swing'], w['err']) if w else ''])
    T('TabMissGauges', [[c.replace('+', '$+$') for c in r] for r in rows]); b3 = lambda N, d, s: next(r for r in N['baseline'] if r['d'] == d and r['set'] == s); by = lambda N, lo: next(r for r in N['baseline_by_distance'] if r['lo'] == lo and r['set'] == 'all'); three = lambda r: f"{r['chi']:.0f}, {r['chitext']:.0f}, {r['chibest']:.0f}"
    q = lambda f: [f(A), f(B)]; near = lambda r: f"{r['miss_year']:.3f}, {r['miss_near']:.3f} ({r['n']}; {r['year_closer']})"
    T('TabMissOther', [[a, *q(f)] for a, f in (
        ('First year, foretold below 0.85: gauges; the three sums', lambda N: f"{N['world_low_first']['n']}; {three(N['world_low_first'])}"),
        ('First year, with the second-order term', lambda N: f"{N['world_first2']['chi']:.0f}"), ('First year, without $T$', lambda N: f"{N['world_E']['chi']:.0f}"), ('First year, without the extra 0.06', lambda N: f"{N['world_raw']['chi']:.0f}"),
        ('One mean per chain: chains; the three sums; slope', lambda N: f"{N['world_votes']['waters']}; {three(N['world_votes'])}; {N['world_votes']['slope']:.2f}"),
        ('NOAA and Rijkswaterstaat alone; with the second-order term', lambda N: f"{N['world_new_first']['chi']:.0f}; {N['world_new_first2']['chi']:.0f}"),
        ('Fixed forecasts without $T$', lambda N: f"{N['sealed_E']['chi']:.0f}"), ('Fixed forecasts with the second-order term', lambda N: f"{lean(FIX[P if N is A else Q])['chi_with_second_order']:.0f}"),
        ('Median swing of the 21 Dutch gauges (0.45 foretold)', lambda N: f"{N['NL']['measured']:.2f}"), ('Swing of the timing on the Dutch coast, median', lambda N: f"{N['NL']['timing']:.2f}"),
        ('Table III, third row: slope for $\\Sn$ (gauges)', lambda N: f"{N['sealed_S2']['line']:.2f} ({N['sealed_S2']['n']})"), ('Table III, fourth row: timing, below 0.6 foretold', lambda N: f"{N['timing_sealed']['all']:.3f}"),
        ('Rank correlation of $\\Gamma$, foretold below 0.85 (gauges)', lambda N: f"{N['side']['timing']:.2f} ({N['side']['n']})"), ('Swing of $\\Sn$ where $E<0.85$: measured, foretold (gauges)', lambda N: f"${N['S2_low']['measured']:.2f}$, ${N['S2_low']['foretold']:.2f}$ ({N['S2_low']['n']})"),
        ('Median miss, local year and nearest long record (pairs; year closer)', lambda N: near(b3(N, 3, 'all'))), ('\\quad foretold below 0.85', lambda N: near(b3(N, 3, 'low'))), ('\\quad long record 3--20 km away', lambda N: near(by(N, 3))), ('\\quad 20--50 km', lambda N: near(by(N, 20))), ('\\quad 50--100 km', lambda N: near(by(N, 50))), ('\\quad 100--300 km', lambda N: near(by(N, 100))), ('\\quad beyond 300 km', lambda N: near(by(N, 300))),
        ('\\quad all, rule read by the letter', lambda N: near(N['baseline_letter'])), ('\\quad all, root mean squares', lambda N: f"{b3(N, 3, 'all')['rms_year']:.2f}, {b3(N, 3, 'all')['rms_near']:.2f}"),
        ("Forecast of a near neighbour, own forecast: $\\chisq$ (gauges)", lambda N: f"{N['neighbours']['chi']:.0f}, {N['neighbours_own']['chi']:.0f} ({N['neighbours']['n']})"),
        ('Foretold 0.85 to 1.1: median miss of equilibrium, forecast (gauges)', lambda N: f"{N['middle']['misstext']:.3f}, {N['middle']['miss']:.3f} ({N['middle']['n']})"), ('Gauges where $q_L$ and $q_\\mu$ disagree', lambda N: str(N['readings_disagree'])),
        ('Strong daily tides, medians of all years: forecast, equilibrium (gauges)', lambda N: f"{N['strong_all']['chi']:.0f}, {N['strong_all']['chitext']:.0f} ({N['strong_all']['n']})"))])
    open(os.path.join(HERE, 'complete_data_tables.tex'), 'w').write('\n'.join(o) + '\n'); print(open(os.path.join(HERE, 'complete_data_tables.tex')).read())
