# How strongly will a harbour’s tide swing over 18.6 years?

Where two similar tides come each day, one year of hourly water levels often tells how strongly the main lunar tide will swing, above all where the swing is weak. We tried it at 206 tide gauges.

**One year of water levels foretells the 18.6-year swing of a harbour’s tide**
Oldřich Dvořák, 2026-12-27. Preprint, not peer-reviewed. DOI [10.5281/zenodo.25684811](https://doi.org/10.5281/zenodo.25684811)

The same in plain words, with the numbers and their limits: [English](https://research.oldrich.me/measurements/tide/) · [Czech](https://research.oldrich.me/cs/mereni/priliv/)

## In plain words

Over 18.6 years the tilt of the Moon’s orbit to the Earth’s equator changes, and in the same rhythm the main tide raised by the Moon, called M2, slowly grows stronger and weaker. The usual calculation gives this swing one size everywhere, 3.7 per cent up and down. At many places that fits, at others it does not: in this rhythm Hoek van Holland shows a fifth of it, Haikou in China three times as much. Can a harbour’s swing be known without decades of waiting?

Often yes, where two similar tides come each day: one year of hourly water levels is enough. The tide also swells and shrinks every fortnight and every month, and we assume that a harbour answers these short beats as it answers the slow one. We made the forecast from the first usable year of 206 records and checked it against the later years. The weighted squared misses add up to 251 with our forecast, to 1,400 with the usual value; smaller is better. The gain comes from harbours with a weak swing; where the forecast lies near the usual value, that value is the better guess.

At a harbour with a strong tide and half the usual swing, the usual calculation makes the main lunar tide a few centimetres too strong for years, then too weak. That is little beside a storm surge, but as much as the sea rises in three to nine years at 5 millimetres a year. This is not a forecast of high water.

## The numbers

Use the forecast only where two similar tides come each day and the foretold swing is below 0.85 of the usual one. Section VI of the paper names the other limits, for example rivers whose flow or bed changes, or places where the fortnightly and the monthly beat give different answers. The method uses the small mirror lines that a harbour adds beside the main lunar tide M2. No coefficient of the slow swing is fitted to a harbour.

| | |
|---|---|
| Gauges, first year against later years | 206, in 113 chains of neighbours |
| Weighted sum of squared misses: our reading · usual value · best single number | 251 · 1,400 · 1,048 |
| The same with one mean per chain of neighbours | 112 · 227 · 195 |
| Second analysis with other programs and weights, 39 American gauges, 37 of them also among the 206 | 54 · 551 · 311 |
| Typical miss where the foretold swing is below 0.85 of the usual one | 0.08 of the usual swing |
| Forecasts from the whole records in the collection TICON-4 | 2,571 entries at 2,189 places, most of them outside the recommended range; ten of them are named for a future test |

![Measured against foretold swing of the main lunar tide, in units of the usual value. The solid line marks equality, the dashed line the usual value. In panel (a), with forecasts from one year, Hoek van Holland is foretold at 0.40 and measured at 0.21; Newport is foretold at 0.96 and measured at 1.10.](figure.png)

Measured swing against foretold swing, both in units of the usual value (dashed). On the solid line the forecast is exact. Left: forecasts from one year against 16 swings printed by other authors. Middle: forecasts from the whole records in TICON-4, fixed before we measured the swings at these 58 gauges. Right: first year against later years at 206 gauges. Bars: one standard error.

## What this does not show

- In a typical chain of neighbouring gauges the forecast is not better: it misses by 0.075 of the usual swing, the usual value by 0.065.
- The forecast covers only the part of the swing of M2 that keeps step with the usual cycle. It foretells neither the timing of the tide nor the year in which M2 is strongest at that harbour, and it is not for navigation.
- Where one tide a day dominates the method is not reliable enough to recommend. A test in English estuaries failed. Table III of the paper lists seven points fixed beforehand that failed or stayed undecided, among them the first form of our formula.
- A long record from another gauge can do as well. We compared the two in hindsight: in only one of the 184 pairs had the long record ended by the first local year. The median error was 0.076 of the usual swing for the local year and 0.083 for the nearest long record more than 3 km away; the local year gave the better value at only 93 gauges. In a split by distance made afterwards the long record did better at 3 to 20 km (27 gauges, 19 of them Dutch). No general rule follows from that.
- For 97 gauges the forecasts, made from the whole records in TICON-4, were fixed before we measured their swings; the dates are our own record. 29 of these had already served in another comparison, so they were not all new to us; 58 of the 97 met the rules of the test.
- The cause is not shown. The idea of estimating the swing from a short record is M. Amin’s, from 1987.

## Recompute the numbers

```sh
cd supplement
pip install -r requirements.txt
python recompute.py
python swing_from_one_year.py examples/eastport_2022.csv m
```

Not recomputed there: the harmonic analysis of the raw hourly levels, the model channels, the second analysis and the first openings of the tests in Table III. The README of the supplement names the rest.

## Files

| path | content |
|---|---|
| `paper.pdf` | the paper, 8 pages, in English |
| `figure.png` | Fig. 1 of the paper |
| `supplement/` | Yearly constants, fixed forecasts, programs, table of 2,571 forecasts; its README says what each file is |
| `source/` | LaTeX source |
| `CITATION.cff` | machine-readable citation of the paper and its data |
| `LICENSE` | licences, see below |

The archived version is the Zenodo record; the files of the [release](https://github.com/oldrich-research/tide-nodal-swing/releases/tag/v1) are the same byte for byte.

## How to cite

```bibtex
@misc{dvorak2026tidenodalswing,
  author    = {Dvořák, Oldřich},
  title     = {One year of water levels foretells the 18.6-year swing of a harbour’s tide},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25684811},
  url       = {https://doi.org/10.5281/zenodo.25684811}
}
```

## Licence

Paper, programs and results: [CC BY 4.0](LICENSE). Data of other owners stay under their terms, listed in the README of the supplement.

## Use of AI, contact

Large language models were used in deriving and checking the results, in the computations and in drafting the text; the author directed the work and takes full responsibility for its content (statement in the paper). Corrections and questions: research@oldrich.me
