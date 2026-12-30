# SEAL 5 - seas with a strong once-a-day tide: the K2 line tells how much K1 and O1 push the 18.6-year swing of M2
Law (THEORY.md version 3, nothing fitted): M2 swing / 3.73 % = E + Re g (6.17 |K1|^2 + 10.03 |O1|^2), g = [K2 - 0.27215 S2] / (M2 K1 O1*) (complex constants of TICON-4).
Objects: UHSLC gauges of the closed half with (K1+O1)/(M2+S2) between 0.5 and 6, M2 > 12 cm, same quality cuts as before (code/diurnal.py, s with hh==1).
What was seen of them before: only one pooled chi2 line in code/diag.py ("both F<1.2", 250 gauges, with the 0.27 term); no single gauge, no K2.
Open half (n 58): chi2 41 against 97 (best single number), 108 (3.73 % everywhere); slope of (swing - E) on the added term 0.73 +- 0.16, 0.92 +- 0.18 for err < 0.3; rank r 0.55.
Asked on the closed half:
- U1 chi2 of the law < chi2 of the best single number and < chi2 of 3.73 % everywhere and < chi2 of E alone
- U2 slope 0.40 to 1.40, at least 2 errors above 0 (cells)
- U3 rank correlation of (swing - E) with the added term > 0.25
KILL: U1 fails against 3.73 % everywhere, or slope < 0.2.
Rival: the compound tide K1 + O1 has exactly the speed of M2 (KO2, made by depth, not by drag); it would swing by 30 % but has no tie to K2 in this form (K2 would get K1+K1, not M2+K1-O1).

---- opened 02:48Z ---- closed half n 51: U1 held (law 47; best number 125; 3.73 % everywhere 125; E alone 158). U2 held (0.94 +- 0.38, 2.5 errors). U3 FAILED (rank r 0.16, asked > 0.25: the added term is near zero at most of these gauges).
Kill conditions not met. Largest single prediction: Beihai law 2.48, measured 2.75 +- 0.07.
