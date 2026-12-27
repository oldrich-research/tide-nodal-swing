"""the three figures from the tables of this folder (needs matplotlib and ne_50m_land.geojson, Natural Earth, public domain)"""
import json, sys, numpy as np, matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt; from tidelib import *
plt.rcParams.update({'font.size': 8.5, 'font.family': 'serif', 'mathtext.fontset': 'dejavuserif', 'axes.linewidth': .6, 'pdf.fonttype': 42, 'xtick.direction': 'in', 'ytick.direction': 'in', 'legend.frameon': False}); out = sys.argv[1]; land = json.load(open(sys.argv[2]))
N = json.load(open('numbers.json')); A = json.load(open('gauges_sealed.json')); R = json.load(open('gauges_first_year.json')); blue, red, grey = '#1f5a99', '#b5371c', '#777777'
W = [r for r in R if r['source'] in ('UHSLC', 'NOAA', 'RWS') and r['M2cm'] > 10 and r['err'] < .35 and np.hypot(*r['q1']) < .85 and r['F'] < .5]
fig, ax = plt.subplots(1, 3, figsize=(7.1, 2.6), sharex=True, sharey=True)
for a in ax: a.plot([-.2, 2.2], [-.2, 2.2], color='k', lw=.8); a.axhline(1, color=red, lw=.9, ls='--'); a.set_xlim(.12, 1.3); a.set_ylim(-.3, 2.3); a.set_xlabel('foretold swing of M2')
k = [dict(r, foretold=r['first']) for r in N['printed_list']]; ax[0].plot([r['foretold'] for r in k], [r['printed'] for r in k], 'D', ms=4, color='#3a7d44'); ax[0].text(.15, 1.03, 'equilibrium value', color=red, va='bottom', fontsize=7.5)
for n, dx, dy, ha in (('Hoek van Holland', .03, -.05, 'left'), ('Cuxhaven', -.05, .13, 'center'), ('Wilmington', .03, -.06, 'left'), ('Eastport', .04, -.14, 'left'), ('Boston', -.03, .1, 'right'), ('Newport', .0, .1, 'center')):
    r = next(r for r in k if r['place'] == n); ax[0].text(r['foretold'] + dx, r['printed'] + dy, n, fontsize=6.5, ha=ha, va='center')
for s, c, m, lab in (('NL', blue, 's', 'Netherlands, 21'), ('US', '#d98b00', 'o', 'United States, 37')):
    L = [r for r in A if r['set'] == s]; ax[1].errorbar([r['first'] for r in L], [r['swing'] for r in L], xerr=[r['ferr'] for r in L], yerr=[r['err'] for r in L], fmt=m, ms=2.8, color=c, elinewidth=.45, label=lab)
for f, lab, k in (('w', f"UHSLC archive, {sum(r['source'] == 'UHSLC' for r in W)}", [r for r in W if r['source'] == 'UHSLC']), (blue, f"NOAA and RWS, {sum(r['source'] in ('NOAA', 'RWS') for r in W)}", [r for r in W if r['source'] in ('NOAA', 'RWS')])): ax[2].errorbar([r['first'] for r in k], [r['swing'] for r in k], yerr=[r['err'] for r in k], fmt='o', ms=2.5, mfc=f, mec=blue, mew=.5, color=blue, ecolor='#9db6d0', elinewidth=.4, label=lab)
ax[0].set_ylabel('measured swing of M2')
for a, t in zip(ax, ('(a) printed by others', '(b) forecasts fixed first', '(c) first year of each record')): a.set_title(t, fontsize=8.5, loc='left', pad=3)
for a in ax[1:]: a.legend(loc='upper left', handletextpad=.1, fontsize=7.5, borderaxespad=.4)
r = next(r for r in W if r['name'].startswith('Padang')); ax[2].text(r['first'] + .03, r['swing'], 'Padang', fontsize=6.5, ha='left', va='center')
fig.tight_layout(pad=.4, w_pad=.5); fig.savefig(out + '/fig_foretold.pdf'); plt.close(fig)
# yearly heights
G = {(g['source'], g['gauge']): g for g in load('yearly_constants.csv')}; find = lambda n: next(r for r in R if n.lower() in r['name'].lower())
fig, ax = plt.subplots(3, 1, figsize=(6.9, 3.55))
for a, (n, lab, use) in zip(ax, (('Boston', 'Boston', 'first'), ('delfzijl', 'Delfzijl, Ems estuary', 'first'), ('Beihai', 'Beihai, Gulf of Tonkin, strong daily tide (lines of the whole record)', 'every'))):
    r = find(n); g = G[(r['source'], r['gauge'])]; d, v = g['d'], g['version']; y = np.log(abs(g['c']['M2'])); nd = node(d); t = (d - d.mean()) / 3652.5; V = np.column_stack([(v == k).astype(float) for k in np.unique(v)]); m = np.ptp(d) / 365.25 >= 37; X = np.column_stack([V, *([t, t ** 2] if m else [t]), np.cos(nd), np.sin(nd)]); b, _ = robust(X, y); base = X[:, :-2] @ b[:-2]; yr = 2000 + (d + .5) / 365.25; T = np.linspace(yr.min() - .5, yr.max() + .5, 600); c = -100 * SWING * np.cos(node((T - 2000) * 365.25))
    a.plot(yr, 100 * (y - base), 'o', ms=2.6, color='k'); a.plot(T, c, color=red, lw=1, ls='--', label='equilibrium'); a.plot(T, r[use] * c, color=blue, lw=1.4, label='foretold'); lim = max(6.6, 1.15 * abs(100 * (y - base)).max()); a.set_ylim(-lim, lim); a.set_xlim(T[0], T[-1]); a.set_ylabel('M2 height (%)'); a.set_title(f"{lab}: foretold {r[use]:.2f}, measured {r['swing']:.2f} $\\pm$ {r['err']:.2f}", fontsize=8.5, loc='left', pad=3)
    if use == 'first': a.axvspan(yr[0] - .5, yr[0] + .5, color='#cfe0f1', lw=0)
ax[0].legend(loc='lower right', ncol=2, bbox_to_anchor=(1.005, 1.03), borderaxespad=0, borderpad=.1); ax[2].set_xlabel('year'); fig.tight_layout(pad=.4, h_pad=.6); fig.savefig(out + '/fig_years.pdf'); plt.close(fig)
# map
L = [l.rstrip('\n').split('\t') for l in open('forecasts_2571.tsv', encoding='utf-8') if l[0] != '#'][1:]; x, y, s = np.array([[float(p[2]), float(p[1]), float(p[8])] for p in L]).T; o = np.argsort(-abs(s - 1))[::-1]
fig, ax = plt.subplots(2, 1, figsize=(6.9, 3.6), height_ratios=[1.25, 1], constrained_layout=True)
def shore(a):
    for f in land['features']:
        gm = f['geometry']; polys = [gm['coordinates']] if gm['type'] == 'Polygon' else gm['coordinates']
        for p in polys: q = np.array(p[0]); a.fill(q[:, 0], q[:, 1], fc='#ececec', ec='#aaaaaa', lw=.3, zorder=0)
norm = matplotlib.colors.TwoSlopeNorm(1., .3, 1.7)
for a, lim, ms in ((ax[0], (-180, 180, -58, 74), 7), (ax[1], (-14, 14, 47.5, 59.5), 14)):
    shore(a); h = a.scatter(x[o], y[o], c=np.clip(s[o], .3, 1.7), cmap='RdYlBu', norm=norm, s=ms, lw=.15, edgecolors='k', zorder=2); a.set_xlim(*lim[:2]); a.set_ylim(*lim[2:]); a.set_xticks([]) if a is ax[0] else a.set_xlabel('longitude (degrees)'); a.set_ylabel('latitude (degrees)')
ax[0].text(-174, -51, '(a) world'); ax[1].text(6., 48.4, '(b) north-western Europe'); cb = fig.colorbar(h, ax=ax, fraction=.03, pad=.02, aspect=32, extend='both'); cb.set_label('foretold swing of M2 (1 = 3.73 %)'); fig.savefig(out + '/fig_map.pdf'); plt.close(fig)
