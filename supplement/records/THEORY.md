# What quadratic friction forces (written before any 18.6-year swing was looked at)

**Set-up.** The tidal stream at a gauge is one big line (M2) with small ones beside it:
u = Re[ U0 (1 + e(t)) exp(i w t) ], e small, complex, slowly varying (sum of the small lines, each e_b exp(i d_b t)).
Bottom drag is k |u| u. Its part at the tide's own frequency is (8/3pi) k |U| U with U = U0 (1 + e).
To first order |U| U = |U0| U0 [ 1 + (3/2) e + (1/2) e* ].

So every small line
- (a) feels 3/2 times the drag of the big one, that is 1/2 more;
- (b) makes a mirror line on the other side of M2, at 2 w - w_b, with 1/2 of the drag, conjugated.

The 1/2 in (a) and the 1/2 in (b) are the same number. In the water level the drag is turned into one complex number q per gauge
(basin response times drag; the frequencies are so close that q is taken as one number):

1. mirror of N2 lies at L2:      L2 surplus  = q conj(N2) u^2
2. mirror of S2 lies at MU2:     MU2 surplus = q conj(S2) u^2        (u = M2/|M2|)
3. mirror of NU2 lies at LAMBDA2: likewise
4. the small lines themselves shrink against M2 by the factor (1 + q)
5. the 18.6-year side line of M2 (size -0.0373 of M2, equilibrium tide) is also a small line. With its mirror:
   M2(t)/mean = 1 - 0.0373 [ (1+q) exp(iN) + q (1+q*) exp(-iN) ],  N = longitude of the Moon's node. Hence
   - swing of the height of M2:  3.73 % x (1 + 2 Re q + |q|^2) = 3.73 % x |1+q|^2
   - swing of the timing of M2:  2.14 deg x (1 - |q|^2), that is unchanged to first order
   - swing of timing in step with the height: 2 Im q x 2.14 deg, about zero if q is real

Nothing is fitted: q is read from lines 1 and 2 (periods of half a day, separable within a year), and used for a swing of 18.6 years.
"Surplus" = observed line minus the equilibrium tide times the straight-line admittance through N2 and S2.

**Rival reason.** The mirror lines can also come from the changing water depth and from advection (quadratic terms acting twice, through M4).
Those terms are out of phase with drag: they give an imaginary q. Friction gives a real negative q.
A second rival, tuning of the basin (resonance), is linear: it cannot change a side line 0.0022 deg/h away from M2 at all, so it predicts a swing of 3.73 % everywhere.

**Where the two readings of q must differ a little.** L2 lies above M2 (29.53 deg/h), MU2 below (27.97). Their mean frequency, 28.75, is close to M2 (28.98): take q = (q_L + q_MU)/2.

# Version 2, 2026-12-27 (after point 4 was tried on the OPEN half of TICON-4, before any 18.6-year swing was looked at)
Version 1 mixed two things: q is read against the OBSERVED small line, which has itself been shrunk. Exact version, for any drag that
depends only on the strength of the stream (F = g(|U|) U; the square law is one case) and for any number of small steps along the way:

let e = a + i f be the relative height and timing wobble of the envelope. Then da/dx = -G a, df/dx = -K a (G, K real, x = way travelled or time).
After the whole way: a -> E a, f -> f - (Gamma) a, with 0 < E < 1.
A side line exp(i d t) of size 1 becomes a direct line D = (1 + E - i Gamma)/2 and a mirror line D - 1. Observed ratio q = (D - 1)/D*. Hence

- D = (1 + q)/(1 - |q|^2)            small lines N2, S2 against M2 shrink by D      (real q: 1/(1-q))
- E = Re(2D - 1)                     18.6-year swing of the height of M2 = 3.73 % x E   (real q: (1+q)/(1-q))
- timing swing (out of step with height) stays 2.14 deg x 1; timing in step with height = 2.14 deg x Im(2D - 1)

Same to first order as version 1 (1 + 2 Re q). No constant is fitted. Limits: M2 must dominate; q near -1 or beyond (tiny river tides) is outside.

# Version 3 addition, 2026-12-27 02:52Z: strong once-a-day tides (written before it was tried)
With drag expanded to third order (u|u| ~ a u + b u^3) M2 is braked by K1 and O1 at the rate g (|K1|^2 + |O1|^2), and the three together make a line at
M2 + K1 - O1, which is exactly the speed of K2 (30.0821 deg/h): K2 surplus = g M2 K1 O1* (the 180 deg of the arguments of K1, O1 turns the sign; so Re g > 0 for drag).
K1 and O1 swing by 11.5 % and 18.7 % with the node, against M2. Hence M2 swing / 3.73 % = E + Re g (6.17 |K1|^2 + 10.03 |O1|^2). The stream factor 0.27 drops out.
K2 surplus = K2 - (0.11498/0.42248) S2. Weak point: the part of S2 made by the air (about 10-15 %) is not in K2, so g is only usable where |K1 O1|/|M2|^2 is large (F > 0.5).
