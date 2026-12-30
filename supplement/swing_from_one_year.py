"""The 18.6-year swing of the tide M2 from one year of hourly water levels.

usage: python swing_from_one_year.py FILE.csv [unit]
FILE.csv: two columns, time in UTC (2019-01-01 00:00 or ISO form) and height; other lines are skipped. unit: cm (default), m, mm, ft.
Lags: c = A exp(-iG) with the solar hour angle counted from midnight, not from noon. The lags of K1, O1 and all other lines with an odd number of
cycles a day therefore differ by 180 degrees from those of NOAA and TICON-4. The swing does not depend on it.
Needs numpy only. We use the first 366 days at most. Finite readings must span at least 330 days and occupy at least 80 % of the hourly slots in that span (up to 365 days).
"""
import sys, datetime as dt, numpy as np
from tidelib import forecast, SWING, node
# name: multiples of solar hour angle T (15 deg/h from midnight), s, h, p, p_s; phase (Schureman, node factors left out)
TABLE = {'SA':(0,0,1,0,0,0),'SSA':(0,0,2,0,0,0),'MM':(0,1,0,-1,0,0),'MSF':(0,2,-2,0,0,0),'MF':(0,2,0,0,0,0),'2Q1':(1,-4,1,2,0,90),'SGM':(1,-4,3,0,0,90),'Q1':(1,-3,1,1,0,90),'RHO1':(1,-3,3,-1,0,90),'O1':(1,-2,1,0,0,90),'NO1':(1,-1,1,0,0,-90),'PI1':(1,0,-2,0,1,90),'P1':(1,0,-1,0,0,90),'S1':(1,0,0,0,0,0),'K1':(1,0,1,0,0,-90),'PSI1':(1,0,2,0,-1,-90),'PHI1':(1,0,3,0,0,-90),'J1':(1,1,1,-1,0,-90),'OO1':(1,2,1,0,0,-90),
 'OQ2':(2,-5,2,1,0,0),'EPS2':(2,-5,4,1,0,0),'2N2':(2,-4,2,2,0,0),'MU2':(2,-4,4,0,0,0),'N2':(2,-3,2,1,0,0),'NU2':(2,-3,4,-1,0,0),'H1':(2,-2,1,0,1,180),'M2':(2,-2,2,0,0,0),'H2':(2,-2,3,0,-1,0),'MKS2':(2,-2,4,0,0,0),'LAM2':(2,-1,0,1,0,180),'L2':(2,-1,2,-1,0,180),'T2':(2,0,-1,0,1,0),'S2':(2,0,0,0,0,0),'R2':(2,0,1,0,-1,180),'K2':(2,0,2,0,0,0),'ETA2':(2,1,2,-1,0,0),'2SM2':(2,2,-2,0,0,0),
 'MO3':(3,-4,3,0,0,90),'M3':(3,-3,3,0,0,0),'SO3':(3,-2,1,0,0,90),'MK3':(3,-2,3,0,0,-90),'SK3':(3,0,1,0,0,-90),'MN4':(4,-5,4,1,0,0),'M4':(4,-4,4,0,0,0),'SN4':(4,-3,2,1,0,0),'MS4':(4,-2,2,0,0,0),'MK4':(4,-2,4,0,0,0),'S4':(4,0,0,0,0,0),'2MK5':(5,-4,5,0,0,-90),'2MN6':(6,-7,6,1,0,0),'M6':(6,-6,6,0,0,0),'MSN6':(6,-5,4,1,0,0),'2MS6':(6,-4,4,0,0,0),'2SM6':(6,-2,2,0,0,0),'M8':(8,-8,8,0,0,0)}
NAMES = list(TABLE); K = np.array([TABLE[n] for n in NAMES], float)

def arguments(d):
    """equilibrium arguments in degrees; d = days from 2000-01-01 12:00 UTC"""
    d = np.asarray(d, float); T = d / 36525.; A = np.stack([360. * ((d + .5) % 1.), 218.3164477 + 481267.88123421 * T, 280.46646 + 36000.76983 * T, 83.3532465 + 4069.0137287 * T, 282.93735 + 1.71946 * T], -1)
    return A @ K[:, :5].T + K[:, 5]
def constants(d, z):
    """least squares for one year; returns complex constants c with z = Re sum c exp(iV), and the scatter of the rest"""
    ok = np.isfinite(z); d, z = d[ok], z[ok]; V = np.radians(arguments(d)); X = np.column_stack([np.ones(len(d)), (d - d.mean()) / 365., np.cos(V), np.sin(V)]); b = np.linalg.lstsq(X, z, rcond=None)[0]; m = len(NAMES)
    return dict(zip(NAMES, b[2:2 + m] - 1j * b[2 + m:])), float((z - X @ b).std())
def read(path, factor=1.):
    e0 = dt.datetime(2000, 1, 1, 12); D, Z = [], []
    try: f = open(path, encoding='utf-8', errors='replace')
    except OSError as x: raise SystemExit(f'cannot read {path}: {x.strerror}')
    for line in f:
        p = line.replace(';', ',').split(',')
        try: t = dt.datetime.fromisoformat(p[0].strip().replace('Z', '')); v = float(p[1])
        except (ValueError, IndexError): continue
        D.append((t.replace(tzinfo=None) - e0).total_seconds() / 86400.); Z.append(v * factor)
    if not D: raise SystemExit('no line with time and height found in ' + path)
    o = np.argsort(D); return np.array(D)[o], np.array(Z)[o]
def one_year(d, z):
    """forecast from one year of levels in cm"""
    valid = np.isfinite(d) & np.isfinite(z)
    d, z = d[valid], z[valid]
    if not len(d):
        raise SystemExit('no finite time and height in the first year')
    span = d[-1] - d[0]
    hours = np.unique(np.rint((d - d[0]) * 24)).size
    if span < 330 or hours < .8 * 24 * min(span, 365): raise SystemExit(f'not a year of hourly levels: {span:.0f} days, {hours} hours')
    c, rest = constants(d, z); mid = d.mean(); f = forecast(c, mid); return c, rest, mid, {k: complex(v) if k[0] == 'q' else float(v) for k, v in f.items()}
if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    unit = dict(cm=1., m=100., mm=.1, ft=30.48); u = sys.argv[2] if len(sys.argv) > 2 else 'cm'
    if u not in unit: raise SystemExit('unit must be cm, m, mm or ft')
    d, z = read(sys.argv[1], unit[u]); k = d < d[0] + 366; c, rest, mid, f = one_year(d[k], z[k]); err = np.hypot(f['err'], .04 if f['F'] < .5 else .15); a = lambda n: abs(c[n])
    print(f"year around {(dt.datetime(2000,1,1,12)+dt.timedelta(days=mid)).date()}, scatter of the rest {rest:.1f} cm"); print('  '.join(f'{n} {a(n):.1f}' for n in ('M2', 'N2', 'S2', 'K2', 'L2', 'MU2', 'K1', 'O1')), 'cm')
    print(f"ratio q: from L2 {f['qL'].real:+.3f}{f['qL'].imag:+.3f}i, from MU2 {f['qM'].real:+.3f}{f['qM'].imag:+.3f}i, joined {f['q'].real:+.3f}{f['q'].imag:+.3f}i; daily tide F = {f['F']:.2f}")
    print(f"swing of M2: {f['M2']:.2f} +- {err:.2f} of the equilibrium value, that is +-{100*SWING*f['M2']:.2f} % or +-{SWING*f['M2']*a('M2'):.1f} cm (equilibrium +-3.73 %, {SWING*a('M2'):.1f} cm); next maximum of the equilibrium M2: 2034.4")
    print(f"swing of S2: {f['S2']:+.2f} of the same unit (minus: S2 is smallest when M2 is largest)")
    if a('M2') < 10: print('WARNING: M2 below 10 cm, not tested')
    if f['F'] >= 2: print('WARNING: daily tide dominant (F >= 2): do not use')
    elif f['F'] >= .5:
        print('WARNING: strong daily tide (F >= 0.5): do not use this estimate')
    elif .85 <= f['M2'] <= 1.1:
        print('Near equilibrium: keep the equilibrium value (paper, Sec. VI)')
    if abs(f['q']) > .85: print('WARNING: |q| above 0.85: outside the form')
    if abs(f['qL'] - f['qM']) > max(.15, .3 * abs(f['q'])): print('WARNING: the two readings of q disagree; do not use this estimate')
