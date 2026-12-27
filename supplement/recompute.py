"""the tests, tables and figures of the paper from the tables of this folder; what is not recomputed is listed in README.md. Usage: python recompute.py  -> numbers.json"""
import csv, json, sys, numpy as np
from tidelib import *
from scipy.stats import spearmanr
OUT = {}; FLOOR = .06
def put(k, v, f=None): OUT[k] = v if f is None else format(v, f)
km = lambda a, b: 12742 * np.arcsin(np.sqrt(np.sin(np.radians(a['lat'] - b['lat']) / 2) ** 2 + np.cos(np.radians(a['lat'])) * np.cos(np.radians(b['lat'])) * np.sin(np.radians(a['lon'] - b['lon']) / 2) ** 2))
def waters(L, d=150):
    lab = list(range(len(L)))
    for i in range(len(L)):
        for j in range(i):
            if lab[i] != lab[j] and km(L[i], L[j]) < d: k, l = lab[i], lab[j]; lab = [l if v == k else v for v in lab]
    return np.array(lab)
def second(E, q, s2):
    s = s2 / np.clip(np.real((1 + q) / (1 - abs(q) ** 2)), .3, 2.); r = EQ['K2'] / EQ['S2']; return (1 - E ** 2) / 2 * s ** 2 * (1 + (1 + .286 / SWING) * r ** 2)
def stat(L, p='first', o='swing', e='err', pe='ferr', base=1., floor=FLOOR, nb=4000):
    x, y = np.array([r[p] for r in L]), np.array([r[o] for r in L]); w = 1 / (np.array([r[e] for r in L]) ** 2 + floor ** 2 + np.array([r[pe] for r in L]) ** 2); m = (w * y).sum() / w.sum(); lb = waters(L); u = np.unique(lb); ix = [np.where(lb == k)[0] for k in u]
    z = lambda i: (w[i] * (x[i] - base) * (y[i] - base)).sum() / (w[i] * (x[i] - base) ** 2).sum(); rng = np.random.default_rng(1); al = np.arange(len(x)); bs = [z(np.concatenate([ix[k] for k in rng.integers(0, len(u), len(u))])) for _ in range(nb)] if nb else [0, 0]
    A = np.c_[np.ones(len(x)), x]; line = np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * y))
    return dict(n=len(x), waters=len(u), slope=z(al), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), line=line[1], rank=spearmanr(x, y)[0], chi=(w * (y - x) ** 2).sum(), chitext=(w * (y - base) ** 2).sum(), chibest=(w * (y - m) ** 2).sum(), best=m, miss=np.median(abs(y - x)), misstext=np.median(abs(y - base)), bias=np.average(y - x, weights=w))
def votes(L, p, pe):
    lb = waters(L); X = []
    for k in np.unique(lb):
        g = [L[i] for i in np.where(lb == k)[0]]; w = np.array([1 / (r['err'] ** 2 + FLOOR ** 2 + r[pe] ** 2) for r in g]); X.append((np.average([r[p] for r in g], weights=w), np.average([r['swing'] for r in g], weights=w), 1 / w.sum()))
    x, y, v = np.array(X).T; w = 1 / (v + FLOOR ** 2); m = (w * y).sum() / w.sum(); z = lambda i: (w[i] * (x[i] - 1) * (y[i] - 1)).sum() / (w[i] * (x[i] - 1) ** 2).sum(); al = np.arange(len(x)); rng = np.random.default_rng(3); bs = [z(rng.integers(0, len(x), len(x))) for _ in range(4000)]; lo = [z(np.delete(al, i)) for i in al]
    return dict(waters=len(x), slope=z(al), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), outmin=min(lo), outmax=max(lo), rank=spearmanr(x, y)[0], chi=(w * (y - x) ** 2).sum(), chitext=(w * (y - 1) ** 2).sum(), chibest=(w * (y - m) ** 2).sum(), miss=np.median(abs(y - x)), misstext=np.median(abs(y - 1)))
sub = lambda c, i: {k: v[i] for k, v in c.items()}; med = lambda c: {k: np.median(v.real) + 1j * np.median(v.imag) for k, v in c.items()}
G = load('yearly_constants.csv'); key = {(g['source'], g['gauge']): g for g in G}

# ---- A. forecasts for 97 gauges from TICON-4 lines, fixed before their swings were measured (29 of the entries had contributed to the comparison of the two small lines, Table III)
S1 = {(r['set'], r['id']): r for r in csv.DictReader(open('sealed_forecast_1.tsv'), delimiter='\t')}; S2_ = {(r['set'], r['id']): r for r in csv.DictReader(open('sealed_forecast_2.tsv'), delimiter='\t')}
A, B, C = [], [], []
for (s, i), r in S1.items():
    g = key.get(({'US': 'NOAA', 'NL': 'RWS'}[s], i))
    if g is None or len(g['d']) < 12: continue
    one = np.zeros(len(g['d'])); m = measured(g['d'], one, g['c']['M2']); mS = measured(g['d'], one, g['c']['S2']); q = S2_[(s, i)]; b = dict(name=r['ticon_name'], id=i, set=s, lat=g['lat'], lon=g['lon'], swing=m['swing'], err=m['err'], timing=m['timing'], swingS=mS['swing'], errS=mS['err'], n=m['n'], span=m['span'])
    if m['span'] < 18: continue
    if r['used'] == '1' and m['err'] < .35: A.append(dict(b, first=float(r['predicted_swing']), ferr=float(r['err_E'])))
    if q['used'] == '1' and float(q['F']) >= .5 and m['err'] < .35: B.append(dict(b, first=float(q['law_M2']), ferr=float(q['err_add'])))
    if q['used'] == '1' and float(q['F']) < .5 and mS['err'] < .6 and np.median(abs(g['c']['S2'])) > 5: C.append(dict(b, first=float(q['law_S2']), ferr=0.))
put('sealed', stat(A)); put('sealed_raw', stat(A, floor=0., nb=0)); put('sealed_US', stat([r for r in A if r['set'] == 'US'], nb=0)); put('sealed_strong', stat(B)); put('sealed_S2', stat(C, o='swingS', e='errS', base=0., floor=.15))
nl = [r for r in A if r['set'] == 'NL']; put('NL', dict(n=len(nl), foretold=np.median([r['first'] for r in nl]), measured=np.median([r['swing'] for r in nl]), S2foretold=np.median([r['first'] for r in C if r['set'] == 'NL']), S2measured=np.median([r['swingS'] for r in C if r['set'] == 'NL']), timing=np.median([r['timing'] for r in nl])))
low = [r for r in A if r['first'] < .6]; put('timing_sealed', dict(n=len(low), all=np.median([r['timing'] for r in low]), US=np.median([r['timing'] for r in low if r['set'] == 'US'])))

# ---- B. world set: q from the FIRST year of a record, swing from the later years only
R, RX = [], []
for g in G:
    n = len(g['d']); i = np.arange(1, n)
    if n < 13: continue
    i = i[np.array([np.sum(g['version'][i] == v) for v in g['version'][i]]) >= 3]
    if len(i) < 12 or np.ptp(g['d'][i]) < 18 * 365.25: continue
    m, mS = [measured(g['d'][i], g['version'][i], g['c'][k][i]) for k in ('M2', 'S2')]; mK = measured(g['d'][i], g['version'][i], g['c']['K2'][i]); c1, ca = sub(g['c'], 0), med(g['c']); f1, fa = forecast(c1, g['d'][0]), forecast(ca); f0 = forecast(c1); qy = read_q(g['c'], g['d'])[2]
    (R if g['source'] in ('UHSLC', 'NOAA', 'RWS') else RX).append(dict(source=g['source'], gauge=g['gauge'], name=g['name'], lat=g['lat'], lon=g['lon'], M2cm=float(np.median(abs(g['c']['M2']))), S2cm=float(np.median(abs(g['c']['S2']))), K2cm=float(np.median(abs(g['c']['K2']))), G=float(np.degrees(-np.angle(ca['M2']))), n=len(i), span=m['span'], swing=m['swing'], err=m['err'], timing=m['timing'], minus_Gamma_measured=m['minus_Gamma'], minus_Gamma_foretold=float(f1['minus_Gamma']), begin=float(g['d'][0]), end=float(g['d'][i[-1]]), cover=float(g['cover'][0]), side=m['side'], qL=complex(f1['qL']), qM=complex(f1['qM']), swingS=mS['swing'], errS=mS['err'], K2swing=-SWING * mK['swing'], K2err=SWING * mK['err'],
        first=float(f1['M2']), ferr=float(f1['err']), plain=float(f0['M2']), every=float(fa['M2']), aerr=float(fa['err']), F=float(f1['F']), Fa=float(fa['F']), E1=float(f1['E']), Ea=float(fa['E']), q1=complex(f1['q']), qa=complex(fa['q']), firstS=float(f1['S2']), everyS=float(fa['S2']), dayA=float(fa['day']), first2=float(f1['M2'] + second(f1['E'], f1['q'], abs(c1['S2'] / c1['M2']))), every2=float(fa['M2'] + second(fa['E'], fa['q'], abs(ca['S2'] / ca['M2']))), spread=float(1.4826 * np.median(abs(qy.real - np.median(qy.real))))))
use = [r for r in R if r['M2cm'] > 10 and r['err'] < .35 and abs(r['q1']) < .85]; W = [r for r in use if r['F'] < .5]; D = [r for r in use if .5 <= r['F'] < 6 and r['M2cm'] > 10]
put('candidates', len(R)); put('usable', len(use))
for k, L in (('world', W), ('world_new', [r for r in W if r['source'] != 'UHSLC']), ('world_old', [r for r in W if r['source'] == 'UHSLC']), ('world_low', [r for r in W if r['first'] < .85]), ('strong', D), ('strong_F2', [r for r in D if r['F'] < 2])):
    put(k + '_first', stat(L)); put(k + '_all', stat(L, 'every', pe='aerr')); put(k + '_first2', stat(L, 'first2', nb=0)); put(k + '_all2', stat(L, 'every2', pe='aerr', nb=0)); put(k + '_raw', stat(L, floor=0., nb=0)); put(k + '_votes', votes(L, 'first', 'ferr')); put(k + '_votes2', votes(L, 'first2', 'ferr'))
put('world_E', stat([dict(r, first=r['E1']) for r in W], nb=0)); put('world_plain', stat(W, 'plain', nb=0)); put('strong_Eonly', stat([dict(r, first=r['Ea']) for r in D], nb=0)); put('one_year_spread_q', float(np.median([r['spread'] for r in W])))
put('timing_world', dict(n=sum(r['first'] < .85 for r in W), timing=float(np.median([r['timing'] for r in W if r['first'] < .85])), swing=float(np.median([r['swing'] for r in W if r['first'] < .85]))))
ang = np.degrees(np.angle([-r['qa'] for r in W if abs(r['qa']) > .1])); put('angle', dict(n=len(ang), median=float(np.median(ang)), lo=float(np.percentile(ang, 16)), hi=float(np.percentile(ang, 84)), negative=float(np.mean(abs(ang) < 90))))
bins = []
for a, b in ((-1, .5), (.5, .7), (.7, .85), (.85, .95), (.95, 1.05), (1.05, 3)):
    s = [r for r in W if a <= r['first'] < b]; w = np.array([1 / (r['err'] ** 2 + FLOOR ** 2) for r in s]); bins.append((a, b, len(s), np.average([r['first'] for r in s], weights=w), np.average([r['first2'] for r in s], weights=w), np.average([r['swing'] for r in s], weights=w), w.sum() ** -.5))
put('bins', bins)
SS = [r for r in W if r['S2cm'] > 5 and r['errS'] < .6]; put('S2_world', stat([dict(r, ferr=0.) for r in SS], 'firstS', 'swingS', 'errS', base=0., floor=.15)); lowS = [r for r in SS if r['E1'] < .85]; wS = np.array([1 / (r['errS'] ** 2 + .15 ** 2) for r in lowS]); put('S2_low', dict(n=len(lowS), measured=float(np.average([r['swingS'] for r in lowS], weights=wS)), err=float(wS.sum() ** -.5), foretold=float(np.average([r['firstS'] for r in lowS], weights=wS)), foretold_without_T=float(np.average([r['firstS'] - (r['first'] - r['E1']) for r in lowS], weights=wS))))
KK = [r for r in D if r['dayA'] > .3 and r['K2cm'] > 1.5 and r['K2err'] < .08 and r['Fa'] < 6]; wK = np.array([1 / (r['K2err'] ** 2 + .02 ** 2) for r in KK]); put('K2_strong', dict(n=len(KK), below=int(sum(r['K2swing'] < .286 for r in KK)), measured=float(np.average([r['K2swing'] for r in KK], weights=wK))))
# neighbours: q read at one gauge, swing measured at another of the same water (3-60 km, M2 height within 15 %, timing within 10 degrees)
N = []
for r in W:
    c = [(km(r, s), s) for s in use if s is not r and 3 < km(r, s) < 60 and abs(np.log(s['M2cm'] / r['M2cm'])) < .15 and abs((s['G'] - r['G'] + 180) % 360 - 180) < 10]
    if c: s = min(c, key=lambda t: t[0])[1]; N.append(dict(r, first=s['first'], ferr=s['ferr'], own=r['first'], other=s['name']))
put('neighbours', stat(N)); put('neighbours_own', stat([dict(r, first=r['own']) for r in N], nb=0))
# spread among neighbours close in place but not in water
def one(name, src=None): return next(r for r in R if name.lower() in r['name'].lower() and (src is None or r['source'] == src))
put('named', {k: {q: one(n, s)[q] for q in ('swing', 'err', 'first', 'ferr', 'every', 'M2cm', 'S2cm', 'swingS', 'errS', 'firstS', 'everyS', 'n', 'span', 'F', 'aerr')} for k, (n, s) in dict(wilmington=('Wilmington', None), wrightsville=('wrightsville', None), boston=('Boston', None), portland=('Portland, United States', None), eastport=('Eastport', None), vlissingen=('vlissingen', None), delfzijl=('delfzijl', None), harlingen=('harlgn', None), cuxhaven=('Cuxhaven', None), xiamen=('Xiamen', None), philadelphia=('philadelphia-8545240', None), kings=('kings_point', None), anchorage=('anchorage', 'NOAA'), newhaven=('new_haven', None), beihai=('Beihai', None), dongfang=('Dongfang', None), haikou=('Haikou', None), honolulu=('Honolulu', None), barharbor=('bar_harbor', None)).items()})

# second analysis: eight German and eight English gauges chosen and forecast by other programs, read again here
cut = lambda r: r['M2cm'] > 10 and r['err'] < .35 and abs(r['q1']) < .85 and r['F'] < .5
DEU = [r for r in RX if r['source'] == 'WSV']; ENG = [r for r in RX if r['source'] == 'EA']; put('german', dict(stat([r for r in DEU if cut(r)], nb=0), foretold=float(np.mean([r['first'] for r in DEU])), measured=float(np.mean([r['swing'] for r in DEU])))); put('english', [dict(name=r['name'], n=r['n'], span=r['span'], first=r['first'], ferr=r['ferr'], swing=r['swing'], err=r['err'], F=r['F'], q=abs(r['q1']), agree=bool(abs(r['qL'] - r['qM']) <= max(.15, .3 * abs(r['q1'])))) for r in ENG]); put('german_list', [dict(name=r['name'], first=r['first'], swing=r['swing'], err=r['err']) for r in DEU])
eng = [r for r in ENG if cut(r)]; put('english_used', dict(n=len(eng), names=[r['name'] for r in eng], miss=float(np.median([abs(r['first'] - r['swing']) for r in eng])), misstext=float(np.median([abs(1 - r['swing']) for r in eng]))))
# printed swings of other authors, and Amin's estimates at eight British ports, against the forecasts from TICON-4 lines
FT = [l.rstrip('\n').split('\t') for l in open('forecasts_2571.tsv', encoding='utf-8') if l[0] != '#'][1:]
def table(prefix): c = [p for p in FT if p[0].startswith(prefix)]; return max(c, key=lambda p: float(p[3])) if c else None
pr = []
for r in csv.DictReader(open('printed_swings.csv')):
    t = table(r['ticon_prefix']); pr.append(dict(place=r['place'], printed=float(r['printed_percent']) / 3.73, foretold=float(t[8]) if t else np.nan, F=float(t[5]) if t else np.nan, gauge=t[0] if t else ''))
put('printed', pr); k = [r for r in pr if np.isfinite(r['foretold']) and r['F'] < .5]; x, y = np.array([[r['foretold'], r['printed']] for r in k]).T; put('printed_stat', dict(n=len(k), rank=spearmanr(x, y)[0], miss=float(np.median(abs(x - y))), misstext=float(np.median(abs(1 - y))), rms=float(np.sqrt(np.mean((x - y) ** 2))), rmstext=float(np.sqrt(np.mean((1 - y) ** 2))), rmsbest=float(y.std()), bias=float(np.mean(y - x))))
am = []
for r in csv.DictReader(open('amin_1987.csv')):
    v = {q: float(r[q]) for q in ('M2_mm', 'G', 'minus_mm', 'minus_G', 'plus_mm', 'plus_G')}; c = lambda a, b: a / v['M2_mm'] * np.cos(np.radians(b - v['G'])); t = table(r['ticon_prefix']); am.append(dict(place=r['place'], amin=(c(v['minus_mm'], v['minus_G']) - c(v['plus_mm'], v['plus_G'])) / SWING, foretold=float(t[8]) if t else np.nan))
put('amin', am); d = np.array([r['foretold'] - r['amin'] for r in am]); put('amin_stat', dict(n=int(np.isfinite(d).sum()), mean=float(np.nanmean(d)), rms=float(np.sqrt(np.nanmean(d ** 2)))))
# a neighbour with a long record as a rival forecast
nbr = []
for r in W:
    c = [(km(r, s), s) for s in use if s is not r and s['F'] < .5 and 3 < km(r, s) < 300]
    if c: s = min(c, key=lambda t: t[0])[1]; nbr.append(dict(r, near=s['swing'], nerr=s['err']))
put('neighbour_swing', stat(nbr, 'near', pe='nerr', nb=0)); put('neighbour_swing_own', stat(nbr, nb=0)); nl_ = [r for r in nbr if r['first'] < .85]; put('neighbour_swing_low', dict(n=len(nl_), near=float(np.median([abs(r['near'] - r['swing']) for r in nl_])), own=float(np.median([abs(r['first'] - r['swing']) for r in nl_]))))
# one year on the spot against a long record elsewhere (rule frozen in BASELINE-RULE.md)
DON = [r for r in R if r['F'] < .5 and r['M2cm'] > 10 and r['span'] >= 36 and r['err'] < .15 and abs(r['q1']) < .85]; base = []
for d0 in (3, 20, 50, 100, 300):
    L = []
    for r in W:
        c = [(km(r, s), s) for s in DON if s is not r]; c = [t for t in c if d0 < t[0] < 1500]
        if c: k_, s = min(c, key=lambda t: t[0]); L.append(dict(r, near=s['swing'], nerr=s['err'], dist=k_, donor_end=s['end']))
    if d0 == 3: nearest = L; early = sum(r['donor_end'] <= r['begin'] for r in L)
    for lab, M in (('all', L), ('low', [r for r in L if r['first'] < .85])):
        e1, e2 = [np.array([abs(r[p] - r['swing']) for r in M]) for p in ('first', 'near')]; w1, w2 = [1 / (np.array([r['err'] for r in M]) ** 2 + FLOOR ** 2 + np.array([r[p] for r in M]) ** 2) for p in ('ferr', 'nerr')]; lb = waters(M); wv = lambda e: float(np.sqrt(np.mean([np.mean(e[lb == u] ** 2) for u in np.unique(lb)])))
        base.append(dict(d=d0, set=lab, n=len(M), waters=len(np.unique(lb)), dist=float(np.median([r['dist'] for r in M])), miss_year=float(np.median(e1)), miss_near=float(np.median(e2)), rms_year=float(np.sqrt(np.mean(e1 ** 2))), rms_near=float(np.sqrt(np.mean(e2 ** 2))), chi_year=float((w1 * e1 ** 2).sum()), chi_near=float((w2 * e2 ** 2).sum()), vote_year=wv(e1), vote_near=wv(e2), miss_text=float(np.median([abs(1 - r['swing']) for r in M])), rms_text=float(np.sqrt(np.mean([(1 - r['swing']) ** 2 for r in M]))), year_closer=int((e1 < e2).sum()), chain_median_year=float(np.median([np.median(e1[lb == u]) for u in np.unique(lb)])), chain_median_near=float(np.median([np.median(e2[lb == u]) for u in np.unique(lb)])), chain_chi_year=float(votes(M, 'first', 'ferr')['chi']), chain_chi_near=float(votes(M, 'near', 'nerr')['chi'])))
put('baseline', base); put('donors', len(DON))
# the same pairs (d = 3 km) by the distance of the nearest long record; added after the result of the rule was known
by = []
for lo, hi in ((3, 20), (20, 50), (50, 100), (100, 300), (300, 1500)):
    for lab, M in (('all', [r for r in nearest if lo < r['dist'] <= hi]), ('low', [r for r in nearest if lo < r['dist'] <= hi and r['first'] < .85])):
        e1, e2 = [np.array([abs(r[p] - r['swing']) for r in M]) for p in ('first', 'near')]
        by.append(dict(lo=lo, hi=hi, set=lab, n=len(M), waters=len(np.unique(waters(M))), miss_year=float(np.median(e1)), miss_near=float(np.median(e2)), rms_year=float(np.sqrt(np.mean(e1 ** 2))), rms_near=float(np.sqrt(np.mean(e2 ** 2))), year_closer=int((e1 < e2).sum())))
put('baseline_by_distance', by)
# the rule read by the letter: 37 years from the first yearly centre of the donor to the last; the program above asks for 36 years between the first and last of the LATER yearly centres
LET = [r for r in R if r['F'] < .5 and r['M2cm'] > 10 and (r['end'] - r['begin']) / 365.25 >= 37 and r['err'] < .15 and abs(r['q1']) < .85]; L = []
for r in W:
    c = [(km(r, s), s) for s in LET if s is not r]; c = [t for t in c if 3 < t[0] < 1500]
    if c: L.append((abs(r['first'] - r['swing']), abs(min(c, key=lambda t: t[0])[1]['swing'] - r['swing'])))
v = np.array(L); put('baseline_letter', dict(donors=len(LET), n=len(v), miss_year=float(np.median(v[:, 0])), miss_near=float(np.median(v[:, 1])), rms_year=float(np.sqrt((v[:, 0] ** 2).mean())), rms_near=float(np.sqrt((v[:, 1] ** 2).mean())), year_closer=int((v[:, 0] < v[:, 1]).sum()), donors_complete_before=early, donors_below_37_later_years=sum(r['n'] < 37 for r in DON)))
ton = [r for r in D if any(n in r['name'] for n in ('Beihai', 'Dongfang', 'Haikou'))]; rest = [r for r in D if r not in ton]; put('strong_no_tonkin', dict(stat(rest, 'every', pe='aerr', nb=0), tonkin=len(ton)))
put('strong_noerr', dict(all=stat([dict(r, aerr=0.) for r in D], 'every', pe='aerr', nb=0), without=stat([dict(r, aerr=0.) for r in rest], 'every', pe='aerr', nb=0)))
put('strong_F2up_first', stat([r for r in D if r['F'] >= 2], nb=0)); mid = [r for r in W if .85 <= r['first'] <= 1.1]; put('middle', dict(n=len(mid), miss=float(np.median([abs(r['first'] - r['swing']) for r in mid])), misstext=float(np.median([abs(1 - r['swing']) for r in mid]))))
put('readings_disagree', sum(abs(r['qL'] - r['qM']) > max(.15, .3 * abs(r['q1'])) for r in W)); put('largest_miss', [dict(name=r['name'], first=r['first'], ferr=r['ferr'], swing=r['swing'], err=r['err']) for r in sorted(W, key=lambda r: -abs(r['first'] - r['swing']))[:3]]); put('largest_miss_fixed', [dict(name=r['name'], first=r['first'], ferr=r['ferr'], swing=r['swing'], err=r['err']) for r in sorted(A, key=lambda r: -abs(r['first'] - r['swing']))[:1]])
put('first_cover_min', min(r['cover'] for r in W))
# printed swings against the lines of the whole records analysed here, with and without the second-order term
nm = {'Cuxhaven': 'Cuxhaven', 'Delfzijl': 'delfzijl-', 'Hoek van Holland': 'hoekv', 'Newlyn': 'Newlyn', 'Brest': 'Brest', 'Halifax': 'Halifax', 'Eastport': 'Eastport', 'Portland': 'Portland, United', 'Boston': 'Boston', 'Newport': 'Newport, United', 'New London': 'New London', 'New York': 'New York', 'Atlantic City': 'Atlantic City', 'Lewes': 'Lewes', 'Wilmington': 'Wilmington', 'Charleston': 'Charleston, United', 'Fort Pulaski': 'Fort Pulaski'}; pp = []
for r in pr:
    if r['place'] not in nm: continue
    c = [q for q in R if nm[r['place']].lower() in q['name'].lower() and q['F'] < .5]
    if c: q = max(c, key=lambda t: t['n']); pp.append((r['place'], r['printed'], q['first'], q['every'], q['every2'], q['swing'], q['S2cm'] / q['M2cm']))
put('printed_list', [dict(place=p[0], printed=p[1], first=p[2], every=p[3], measured=p[5]) for p in pp]); v = np.array([p[1:] for p in pp]); put('printed_own', dict(n=len(pp), rmstext=float(np.sqrt(np.mean((1 - v[:, 0]) ** 2))), rmsbest=float(v[:, 0].std()), **{k: dict(rank=spearmanr(v[:, j], v[:, 0])[0], miss=float(np.median(abs(v[:, j] - v[:, 0]))), rms=float(np.sqrt(np.mean((v[:, j] - v[:, 0]) ** 2))), bias=float(np.mean(v[:, 0] - v[:, j]))) for k, j in (('first', 1), ('every', 2), ('every2', 3), ('measured', 4))}, places=[p[0] for p in pp]))
put('sealed_E', stat([dict(r, first=float(S1[(r['set'], r['id'])]['E'])) for r in A], nb=0)); put('side', dict(n=len([r for r in W if r['first'] < .85]), timing=float(spearmanr([r['minus_Gamma_foretold'] for r in W if r['first'] < .85], [r['minus_Gamma_measured'] for r in W if r['first'] < .85])[0]), timing_all=float(spearmanr([r['minus_Gamma_foretold'] for r in W], [r['minus_Gamma_measured'] for r in W])[0])))
def dilution(L, p, pe, extra): x = np.array([r[p] for r in L]); w = 1 / (np.array([r['err'] for r in L]) ** 2 + FLOOR ** 2 + np.array([r[pe] for r in L]) ** 2); return 1 - (w * (np.array([r[pe] for r in L]) ** 2 + extra ** 2)).sum() / (w * (x - 1) ** 2).sum()
put('dilution', dict(world=dilution(W, 'first', 'ferr', .026), old=dilution([r for r in W if r['source'] == 'UHSLC'], 'first', 'ferr', .026)))

# ---- C. artificial harbours and channels with a known answer
H = list(csv.DictReader(open('artificial_harbours.csv'))); f = lambda r, k: float(r[k])
for mode in ('linear', 'full'):
    for lab, lo, hi in (('weak', 0, .5), ('f2', .5, 2), ('f9', 2, 99)):
        L = [r for r in H if r['depth'] == mode and lo <= f(r, 'F') < hi and np.hypot(f(r, 'q_re'), f(r, 'q_im')) < .85 and f(r, 'M2_cm') > 10 and np.isfinite(f(r, 'true_M2'))]; t = np.array([f(r, 'true_M2') for r in L]); p = np.array([(f(r, 'forecast_M2_node0') + f(r, 'forecast_M2_node180')) / 2 for r in L]); p2 = p + np.array([second(f(r, 'E'), complex(f(r, 'q_re'), f(r, 'q_im')), f(r, 'S2_over_M2')) for r in L]); mad = lambda v: 1.4826 * np.median(abs(v - np.median(v)))
        put(f'art_{mode}_{lab}', dict(n=len(L), lo=np.percentile(t, 5), hi=np.percentile(t, 95), bias=np.median(p - t), scatter=mad(p - t), bias2=np.median(p2 - t), scatter2=mad(p2 - t), rank=spearmanr(p, t)[0], worst=np.percentile(abs(p - t), 95), worst2=np.percentile(abs(p2 - t), 95), S2true=np.median([f(r, 'true_S2') for r in L]), S2fore=np.median([(f(r, 'forecast_S2_node0') + f(r, 'forecast_S2_node180')) / 2 for r in L])))
K = np.genfromtxt('channels.csv', delimiter=',', names=True); q = np.hypot(K['q_re'], K['q_im']); k = q < .85; d = (K['closed_form_E'] - K['true_E'])[k]; put('channels', dict(channels=400, places=int(k.sum()), median=np.median(d), p95=np.percentile(abs(d), 95), max=np.sort(abs(d))[-3:][::-1].tolist(), first95=np.percentile(abs((K['first_order_E'] - K['true_E'])[k]), 95), firstmax=float(abs((K['first_order_E'] - K['true_E'])[k]).max()), worst_M2_cm=(100 * K['M2_m'][k][np.argsort(-abs(d))[:2]]).tolist(), Emin=K['true_E'][k].min(), Emax=K['true_E'][k].max()))
u = k & (K['true_E'] > 1.05); put('channels_above', dict(n=int(u.sum()), p95=float(np.percentile(abs((K['closed_form_E'] - K['true_E'])[u]), 95)), max=float(abs((K['closed_form_E'] - K['true_E'])[u]).max())))

# ---- D. centimetres at the next largest M2 (node at 180 degrees)
d180 = (125.0445 - 180) / 1934.136261 * 36525; T18 = 360 / 1934.136261 * 36525; nxt = d180 + T18 * np.arange(4); put('next_max', [2000 + (x + .5) / 365.25 for x in nxt]); put('next_min', [2000 + (x + .5 - T18 / 2) / 365.25 for x in nxt]); put('period', T18 / 365.25)
cm = []
for lab, (n, src) in {'Boston': ('Boston', None), 'Kings Point (New York)': ('kings_point', None), 'Philadelphia': ('philadelphia-8545240', None), 'Xiamen': ('Xiamen', None), 'Vlissingen': ('vlissingen', None), 'Delfzijl': ('delfzijl', None), 'Cuxhaven': ('Cuxhaven', None)}.items():
    r = one(n, src); h = lambda m, x: SWING * (r['M2cm'] * (1 - m)); sp = lambda m, x: SWING * (r['M2cm'] * (1 - m) - r['S2cm'] * x)
    cm.append(dict(place=lab, lat=r['lat'], lon=r['lon'], M2=r['M2cm'], S2=r['S2cm'], textbook=SWING * r['M2cm'], foretold=r['first'], ferr=r['ferr'], measured=r['swing'], merr=r['err'], foretoldcm=SWING * r['M2cm'] * r['first'], mean=h(r['first'], 0), spring=sp(r['first'], r['firstS']), meanm=h(r['swing'], 0), springm=sp(r['swing'], r['swingS']), n=r['n'], span=r['span'], foretoldS=r['firstS'], measuredS=r['swingS']))
put('centimetres', cm)
FC = [l.rstrip('\n').split('\t') for l in open('forecasts_2571.tsv', encoding='utf-8') if l[0] != '#'][1:]; v = np.array([[float(x) for x in p[1:]] for p in FC]); put('table_forecasts', dict(n=len(v), places=len({(p[1], p[2]) for p in FC}), outside_map=int(((v[:, 0] < -58) | (v[:, 0] > 74)).sum()), below85=int((v[:, 7] < .85).sum()), below60=int((v[:, 7] < .6).sum()), above130=int((v[:, 7] > 1.3).sum()), maxerr=float(v[:, 10].max()), where=FC[int(np.argmax(v[:, 10]))][0]))
json.dump([{k: (x if not isinstance(x, complex) else [x.real, x.imag]) for k, x in r.items()} for r in R + RX], open('gauges_first_year.json', 'w'), indent=0, default=float); json.dump(A, open('gauges_sealed.json', 'w'), indent=0, default=float)
json.dump(OUT, open('numbers.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    for k, v in OUT.items(): print(k, {a: (round(float(b), 3) if isinstance(b, (float, np.floating)) else b) for a, b in v.items()} if isinstance(v, dict) and k != 'named' else (v if k != 'named' else {a: {x: round(float(y), 2) for x, y in b.items()} for a, b in v.items()}))
