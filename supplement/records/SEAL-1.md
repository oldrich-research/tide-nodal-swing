# SEAL 1 - closed half, written before any gauge of the closed half was looked at in either test
Closed half = gauges in 10-degree cells with half()=1 (hash with salt, code/common.py). Until now only half 0 was printed or fitted.
Law (THEORY.md version 2, no fitted constant): q per gauge from the surplus of L2 over N2 and of MU2 over S2 (TICON-4), joined by weight |N2|^2,|S2|^2;
E = Re(2D-1), D = (1+q)/(1-|q|^2).

## A. 18.6-year swing of the height of M2 (UHSLC hourly records, code/uh1.py, code/nodal.py unchanged)
Selection as fixed on the open half: joined gauge < 5 km, TICON record >= 3 yr, M2 > 10 cm, error of swing < 0.35, |q| < 0.85, |q_L - q_MU| < 0.15,
once-a-day tide weak: (K1+O1)/(M2+S2) < 0.5. Weights 1/(err^2 + 0.06^2). Open half gave: swing/3.73% = 1.04 + 0.86(+-0.10)(E-1), n 91.
- A1 slope of swing on (E-1): between 0.5 and 1.35, and at least 3 errors (cells resampled) above 0
- A2 value at E = 1: 0.98 to 1.10
- A3 chi2 of the law E (nothing fitted) is lower than chi2 of "3.73 % everywhere" and of the best single number
- A4 gauges with E < 0.85: weighted mean swing 0.70 to 0.95, and at least 0.08 below the gauges with E 0.95-1.05
- A5 timing swing (Ps) of the gauges with E < 0.85: median 0.88 to 1.12 (drag leaves timing alone; a side line that is merely weak would give about 0.8)
KILL: slope below 0.4 or less than 2 errors above 0, or A3 fails.

## B. Small lines among themselves (TICON-4, closed half; code/tide5.py run() with h==1, and the L2-MU2 slope of code/tide3.py)
- B1 neighbours 3-100 km, M2 > 20 cm: mixed shrinkage of N2 and S2 against D: median slope over cells 0.65 to 1.15 (open 0.87 +- 0.03), rank r > 0.7
- B2 q_L = k q_MU for |q| > 0.05, M2 > 50 cm: Re k 0.70 to 1.10 (open 0.88), |Im k| < 0.20 (open 0.07), correlation of real parts > 0.8
- B3 in the median q is real and negative: share of gauges with Re q < 0 among |q| > 0.1 at least 85 %
KILL: B1 slope below 0.4 or r < 0.4.

---- appended after opening, 02:33Z (sealed text above unchanged; sha of the sealed text in SEAL-1.sha256) ----
A1 held (0.59 +- 0.17 by cells, n 82). A2 held (1.01). A3 FAILED in one of its two halves: chi2 law 149 < "3.73 % everywhere" 166, but not < best single number 147.
A4 held (low 0.842, middle 0.983, difference 0.141 +- 0.026). A5 held (1.003). By the sealed KILL clause (A3) the law in the exact form "swing = 3.73 % x E, nothing fitted" FELL on the closed half.
B1 held (0.88 +- 0.04, r 0.89). B2 failed in part: Re k 0.700 (limit 0.70), Im -0.047, correlation 0.47 (asked > 0.8; rank correlation 0.84). B3 held (97 %).
