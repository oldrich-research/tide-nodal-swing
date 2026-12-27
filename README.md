# How will a harbour’s tide change over the next 18.6 years?

One year of hourly water levels often tells it, above all where the swing is weak. We tried it at 206 tide gauges.

**One year of water levels foretells the 18.6-year swing of a harbour’s tide**
Oldřich Dvořák, 2026-12-27. Preprint, not peer-reviewed. DOI [10.5281/zenodo.25684811](https://doi.org/10.5281/zenodo.25684811)

The same in plain words, with the numbers and their limits: [English](https://research.oldrich.me/measurements/tide/) · [Czech](https://research.oldrich.me/cs/mereni/priliv/)

## In plain words

The tilt of the Moon’s orbit changes over 18.6 years, and the tide follows: for years high water reaches a little higher, then lower. The usual calculation gives this swing one size everywhere, 3.7 per cent of the main tide. Tide gauges disagree: Hoek van Holland shows a fifth of it, Haikou in China three times as much. Can a harbour’s swing be known without decades of waiting?

Often yes, from one year of hourly water levels. The tide also swells and shrinks every fortnight and every month; a harbour’s answer to these short beats shows its answer to the slow one. We read the first year of 206 records and checked the later years. The squared misses add up to 251 with our reading, to 1,400 with the usual value. The gain comes from harbours with a weak swing; where the forecast lies near the usual value, that value is the better guess.

At a harbour with half the usual swing, tide tables run a few centimetres too high for years, then too low. Little beside a storm surge, but as much as the sea rises in three to nine years.

## The numbers

The reading is for places with two similar tides a day. It uses the small mirror lines that a harbour adds beside the main lunar tide M2. No coefficient of the slow swing is fitted to a harbour.

| | |
|---|---|
| Gauges, first year against later years | 206, in 113 chains of neighbours |
| Weighted sum of squared misses: our reading · usual value · best single number | 251 · 1,400 · 1,048 |
| The same with one mean per chain of neighbours | 112 · 227 · 195 |
| Second analysis with other programs, 39 American gauges | 54 · 551 · 311 |
| Typical miss where the foretold swing is below 0.85 of the usual one | 0.08 of the usual swing |
| Forecasts printed in the supplement | 2,571 entries, ten of them named as a test |

± is one standard error unless said otherwise.

![Measured swing of the tide against the swing foretold from one year. The points lie along the line of equality, from Hoek van Holland near 0.2 to Newport near 1.1; a dashed line at 1 marks the usual value.](figure.png)

Measured swing against foretold swing, both in units of the usual value (dashed). On the solid line the forecast is exact. Left: 16 swings printed by other authors. Middle: forecasts fixed before their swings were measured. Right: first year against later years.

## What this does not show

- In a typical chain of neighbouring gauges the forecast is not better: it misses by 0.075 of the usual swing, the usual value by 0.065.
- The forecast foretells the size of the swing of M2. It does not foretell the timing of the tide or the year of its maximum, and it is not for navigation.
- Where one tide a day dominates the method is not reliable enough to recommend. A test in English estuaries failed.
- A long record in the same water can do as well: over 184 gauges the median error was 0.076 for the first local year and 0.083 for the nearest long record, and the local year was closer at only 93. At distances of 3 to 20 km the long record did better.
- For 97 gauges the forecasts were fixed before their swings were measured. 29 of these had already served in another comparison, so they were not all new to us.
- The cause is not shown. The idea of estimating the swing from a short record is M. Amin’s, from 1987.

## Recompute the numbers

```sh
cd supplement
pip install -r requirements.txt
python recompute.py
python swing_from_one_year.py examples/eastport_2022.csv m
```

Not recomputed there: the harmonic analysis of the raw hourly levels, the model channels and the second analysis.

## Files

| path | content |
|---|---|
| `paper.pdf` | the paper, 8 pages, in English |
| `figure.png` | Fig. 1 of the paper |
| `supplement/` | Yearly constants, fixed forecasts, programs, table of 2,571 forecasts; its README says what each file is |
| `source/` | LaTeX source |
| `CITATION.cff` | citation for programs |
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

Large language models were used in the computations and in drafting the text; the author directed the work and takes full responsibility for its content (statement in the paper). Corrections and questions: research@oldrich.me
