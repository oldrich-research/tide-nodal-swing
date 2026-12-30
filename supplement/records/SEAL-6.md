# SEAL 6 - what the same drag must do to S2 and K2 where the once-a-day tide is strong (F >= 0.5, both halves of UHSLC)
Not looked at so far: S2 and K2 swings of any gauge with F >= 0.5 (code/s2.py computed S2 for all gauges but printed only F < 0.5).
Law, nothing fitted, "add" = Re g (6.17|K1|^2 + 10.03|O1|^2) as in SEAL 5, P_S = -[2(1-E) - (1-E)/(1+E)]:
- **S2 swing / 3.73 % = P_S + add**: backwards where M2 rules, but IN STEP with M2 where K1 and O1 rule (Beihai about +1.4, Dongfang about +1.0).
- **K2**: its own swing is 28.6 %. It is braked by K1 and O1 too, and part of it is the mirror line x = g M2 K1 O1*, which swings by 11.5 + 18.7 - 3.73 x (M2 swing) %.
  K2 swing (fraction of K2, in step with K1 and O1) = Re{ [ k (0.286 - 0.0373 (P_S + add)) + x (0.302 - 0.0373 P_M) ] / (k + x) }, k = 0.27215 S2, P_M = E + add.
Selection: as SEAL 5 (M2 > 12 cm, F 0.5-6), S2 > 4 cm, error of S2 swing < 0.8; K2 > 1.5 cm, error of K2 swing < 0.08. Weights 1/(err^2 + 0.15^2 + err_add^2) for S2.
Asked
- V1 S2: chi2 of the law < chi2 of "no swing" and < best single number; slope 0.4 to 1.6 and 2.5 errors above 0
- V2 S2 swings of the gauges with add > 0.3: weighted mean positive by 2.5 errors
- V3 K2: among gauges with |add| > 0.3 the K2 swing is below 0.286 where add > 0 (at least 3 of 4 gauges); rank correlation of (observed - 0.286) with (law - 0.286) over all > 0.2
KILL: V1 slope < 0.2.

---- opened 02:50Z ----
V1 FAILED: slope 0.32 +- 0.14 (asked 0.4-1.6 and 2.5 errors), chi2 law 123, no swing 72, best number 71 (Haikou law +3.50, measured +0.50, alone makes most of it). Not killed (slope > 0.2).
V2 HELD: gauges with add > 0.3 swing in step with M2: +0.32 +- 0.10 (law +0.66), n 13. Tonkin: +0.50, +0.98, +0.47.
V3 HELD: 11 of 13 below 0.286; rank r 0.48 (p 8e-7, n 98); mean 0.240, law 0.248. At the three Tonkin gauges the measured K2 swing (0.18, 0.14, 0.17) is below the law (0.14, 0.22, 0.24) at two.
