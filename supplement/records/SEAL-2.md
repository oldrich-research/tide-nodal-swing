# SEAL 2 - new gauges, written before any of their hourly records was analysed or plotted
**Objects:** gauges that played no part in the 18.6-year test so far. US = NOAA CO-OPS gauges more than 5 km from every UHSLC gauge (76, chosen by record length >= 22 yr);
NL = Rijkswaterstaat gauges (21, chosen by place and record 1972-2024). Records come from two agencies not used before for the swing. q comes from TICON-4 (Munich), as before.
**Law, version 3** (nothing fitted): swing of the height of M2 over 18.6 yr, in units of 3.73 %,
  P = E + 0.27 Y2,  E = Re(2D-1), D = (1+q)/(1-|q|^2),  Y2 = -Re q (4/0.0373) (0.115 (K1/M2)^2 + 0.187 (O1/M2)^2).
Y2: drag from the once-a-day tides, whose own 18.6-year swings (11.5 % and 18.7 %) run against M2. 0.27 = (15.04... mean day-tide speed / 28.98)^2, streams of a standing wave.
Y2 was added after SEAL 1 was opened, on both halves of UHSLC. Baseline there: observed 1.03 +- 0.01 at E = 1; free fit 1.03 + 0.72(E-1).
**Predictions:** seals/predictions-2.tsv, column predicted_swing, for used = 1 (M2 > 10 cm, |q| < 0.85, F < 0.5, |q_L - q_MU| < max(0.15, 0.3|q|)).
**Analysis:** code/nodal.py swings() unchanged on yearly constants from code/uh1.py (same constituents). Needs >= 12 years, span >= 18 yr, error of swing < 0.35. Weights 1/(err^2 + 0.06^2 + err_E^2).
**Asked**
- S1 slope of observed swing on P (weighted, errors by 10-degree cell or by basin): 0.65 to 1.30
- S2 chi2 of the law < chi2 of "1 everywhere" AND < chi2 of the best single number of this very set
- S3 mean of observed minus predicted within +-0.10
- S4 the Dutch gauges as a group: median swing 0.33 to 0.60 (law 0.44; the free fit of SEAL 1 would say about 0.60; textbook 1.00)
- S5 rank correlation observed-predicted over all used gauges > 0.6
- S6 timing swing of gauges with P < 0.6: median 0.85 to 1.15 (drag leaves timing alone)
KILL: S2 fails, or S1 slope < 0.5, or S4 median > 0.75.
**Rival stated beforehand:** (a) a tuned basin without drag: 1.00 everywhere; (b) a side line that is only weaker, without mirror line: height AND timing swing both 1/(1-q), that is 0.7 for the Dutch gauges in both.

---- opened 2026-12-27 03:20Z with 21 Dutch gauges and the 47 US gauges that had arrived (download stopped early; order = record length, not result). 43 pass the sealed cuts ----
S1 held (1.04 +- 0.08). S2 held (law 41, textbook 818, best single number 234). S3 held (+0.032). S4 held (0.50, law 0.45). S5 held (0.91; US alone 0.84).
S6 FAILED narrowly: median timing swing 0.847, limit 0.85 (US 0.97, Dutch 0.84): the height law holds, "timing untouched" does not hold well in Dutch waters.

---- complete set, 03:46Z: all 76 US gauges downloaded, same script and predictions ---- 58 pass the cuts (21 NL, 37 US, 9 cells). S1 1.05 +- 0.13; S2 law 67, textbook 1,030, best number 364; S3 +0.005; S5 0.90 (US 0.90). S6 median timing 0.851, limit 0.85: at the first opening it failed by 0.003, with all gauges it passes by 0.001 - undecided.
