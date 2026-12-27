"""Reading of the complex ratio q from the tidal lines of a year, the swing it foretells, and the measured 18.6-year swing.
Complex constants c = A exp(-iG): height = Re sum c exp(iV), V = equilibrium argument (the 180 degrees of L2 inside V)."""
import csv, numpy as np
SWING = 0.0373                                   # equilibrium 18.6-year swing of M2
SPEED = dict(M2=28.9841042, N2=28.4397295, S2=30.0, K2=30.0821373, L2=29.5284789, MU2=27.9682084)
EQ = dict(M2=.90809, S2=.42248, N2=.17386, K2=.11498, MU2=.02776, L2=.02567)   # tidal potential, relative
LINES = ['M2', 'N2', 'S2', 'K2', 'L2', 'MU2', 'NU2', 'LAM2', 'K1', 'O1', 'M4']

def node(d):    return np.radians(125.0445 - 1934.136261 * np.asarray(d) / 36525.)       # longitude of the Moon's node, d = days from J2000
def perigee(d): return np.radians(83.3532465 + 4069.0137287 * np.asarray(d) / 36525.)
def f_l2(d):
    """own slow modulation of the equilibrium L2 (satellite lines of the potential)"""
    N, p = node(d), perigee(d); e = lambda x: np.exp(1j * x)
    return 1 - .0366 * e(N) + .0047 * e(2 * p + N) - .2505 * e(2 * p) - .1102 * e(2 * p - N) - .0156 * e(2 * p - 2 * N)

def f_k2(d): N = node(d); e = lambda x: np.exp(1j * x); return 1 + .2980 * e(-N) + .0324 * e(-2 * N) - .0128 * e(N)
def f_k1(d): N = node(d); e = lambda x: np.exp(1j * x); return 1 + .1356 * e(-N) - .0029 * e(-2 * N) - .0198 * e(N)
def f_o1(d): N = node(d); e = lambda x: np.exp(1j * x); return 1 + .1885 * e(N) - .0058 * e(2 * N)

def read_q(c, d=None):
    """c: dict of complex constants (arrays allowed). Returns q_L, q_MU, q. With d (days) the equilibrium L2 carries its own modulation."""
    z = {k: c[k] / EQ[k] for k in ('N2', 'S2')}
    line = lambda n: z['N2'] + (z['S2'] - z['N2']) * (SPEED[n] - SPEED['N2']) / (SPEED['S2'] - SPEED['N2'])
    u2 = (c['M2'] / np.abs(c['M2'])) ** 2; fl = 1. if d is None else f_l2(d)
    ql = -(c['L2'] - EQ['L2'] * fl * line('L2')) / (np.conj(c['N2']) * u2)
    qm = (c['MU2'] - EQ['MU2'] * line('MU2')) / (np.conj(c['S2']) * u2)
    a, b = np.abs(c['N2']) ** 2, np.abs(c['S2']) ** 2
    return ql, qm, (a * ql + b * qm) / (a + b)

def forecast(c, d=None):
    """swing of M2 and S2 in units of the textbook 3.73 %, and everything on the way"""
    ql, qm, q = read_q(c, d); D = (1 + q) / (1 - np.abs(q) ** 2); E = np.real(2 * D - 1); minus_Gamma = np.imag(2 * D - 1)      # E - i Gamma = 2 D - 1
    fk, f1, fo = (1., 1., 1.) if d is None else (f_k2(d), f_k1(d), f_o1(d))
    a = {k: np.abs(v) for k, v in c.items()}; a['K1'] = a['K1'] / np.abs(f1); a['O1'] = a['O1'] / np.abs(fo); F = (a['K1'] + a['O1']) / (a['M2'] + a['S2'])
    weak = .27 * (-np.real(q)) * (4 / SWING) * (.115 * (a['K1'] / a['M2']) ** 2 + .187 * (a['O1'] / a['M2']) ** 2)
    g = (c['K2'] - EQ['K2'] / EQ['S2'] * fk * c['S2']) / (c['M2'] * c['K1'] * np.conj(c['O1']))
    strong = np.real(g) * (4 / SWING) * (.115 / 2 * a['K1'] ** 2 + .187 / 2 * a['O1'] ** 2)
    day = np.where(F < .5, weak, strong); back = 2 * (1 - E) - (1 - E) / (1 + E)
    err_admittance = 2 * np.hypot(.0267 * .3 / .908 * a['M2'] / np.hypot(a['N2'], a['S2']), .02) / np.abs(1 - q) ** 2
    err_day = np.where(F < .5, 0., .04 * a['S2'] / (a['M2'] * a['K1'] * a['O1']) * (4 / SWING) * (.115 / 2 * a['K1'] ** 2 + .187 / 2 * a['O1'] ** 2))
    return dict(qL=ql, qM=qm, q=q, E=E, minus_Gamma=minus_Gamma, F=F, day=day, M2=E + day, S2=-back + day, err=np.hypot(err_admittance, err_day))

def robust(X, y, it=30):
    w = np.ones(len(y))
    for _ in range(it):
        s = np.sqrt(w); b = np.linalg.lstsq(X * s[:, None], y * s, rcond=None)[0]; r = y - X @ b; sc = max(1.4826 * np.median(np.abs(r)), 1e-6)
        w = np.minimum(1, 2. * sc / np.maximum(np.abs(r), 1e-12)); w[np.abs(r) > 5 * sc] = 0
    k = w > 0; s2 = (w * r * r).sum() / max(k.sum() - X.shape[1], 1); rr = r[k]; rho = np.clip(np.corrcoef(rr[1:], rr[:-1])[0, 1], 0, .7) if len(rr) > 5 else 0
    return b, np.sqrt(np.diag(np.linalg.pinv((X * w[:, None]).T @ X) * s2 * (1 + rho) / (1 - rho)))

def measured(d, version, c):
    """measured swing of ln|c| (swing: part in step with -cos N; side: with -sin N) and of the phase of c = A exp(-iG) (timing: with -sin N; minus_Gamma: with -cos N, to be compared with minus_Gamma of forecast), units of 3.73 %, from yearly constants; one level per gauge version, a drift (and its bend beyond 37 years)"""
    d = np.asarray(d); N = node(d); t = (d - d.mean()) / 3652.5; span = (d.max() - d.min()) / 365.25
    V = np.column_stack([(version == v).astype(float) for v in np.unique(version)]); X = np.column_stack([V, *([t] if span < 37 else [t, t ** 2]), np.cos(N), np.sin(N)]); m = X.shape[1] - 2
    ph = np.angle(c * np.exp(-1j * np.angle(np.sum(c / np.abs(c))))); a, ea = robust(X, np.log(np.abs(c))); p, ep = robust(X, ph)
    return dict(swing=-a[m] / SWING, err=ea[m] / SWING, side=-a[m + 1] / SWING, timing=-p[m + 1] / SWING, timing_err=ep[m + 1] / SWING, minus_Gamma=-p[m] / SWING, span=span, n=len(d))

def load(path):
    g = {}
    for r in csv.DictReader(open(path, encoding='utf-8')):
        k = (r['source'], r['gauge']); e = g.setdefault(k, dict(source=k[0], gauge=k[1], name=r['name'], lat=float(r['lat']), lon=float(r['lon']), rows=[]))
        e['rows'].append((float(r['days_from_J2000']), r['version'], float(r['coverage']), [complex(float(r[n + '_re']), float(r[n + '_im'])) for n in LINES]))
    for e in g.values():
        R = sorted(e.pop('rows'), key=lambda t: t[0]); e['d'] = np.array([t[0] for t in R]); e['version'] = np.array([t[1] for t in R]); e['cover'] = np.array([t[2] for t in R]); C = np.array([t[3] for t in R]); e['c'] = {n: C[:, i] for i, n in enumerate(LINES)}
    return list(g.values())
