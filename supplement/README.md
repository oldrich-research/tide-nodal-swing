# Supplement to "One year of water levels foretells the 18.6-year swing of a harbour's tide"

Recompute the tests: `pip install -r requirements.txt`, then in this folder `python recompute.py` (about 15 s); it writes `numbers.json` with the statistic behind each number of the tests, and two lists of gauges.
Then `python tables.py` writes the tables of the supplement, `python figures.py OUTDIR ne_50m_land.geojson` the three figures (matplotlib, coastline Natural Earth).
**Not recomputed here:** (1) the harmonic analysis of the hourly levels: `yearly_constants.csv` holds its results; (2) the channels: `channels.csv` and `artificial_harbours.csv` hold their results, the solvers are not included; (3) the second analysis with its own programs: the German means 1.47 and 1.52 per cent, Keadby 0.55 and 0.37(19), Minsterworth 2.8 and -0.1(18) and 16 per cent in ten years, the sums 54 / 551 / 311 and the rank 0.01 of the timing for 39 American gauges, the sums 8.5 and 1.6 for England; our own reading of the German and English gauges is recomputed; (4) in Table III the counts of the first openings (149, 147, 166, 117, 122, 141, 0.47, 0.84, 1.52, 0.847, 0.16, 0.21, 0.32, 0.31, 123, 72, 71) and the count of the 29 entries that had already contributed to its second row; (5) the numbers for all 244 gauges in Sec. IV and Sec. S5.

Author: Oldřich Dvořák, research@oldrich.me. Python 3.10 or newer. Tested with Python 3.13, NumPy 2 and SciPy 1.

## For users
`python swing_from_one_year.py FILE.csv cm` reads a year of hourly levels (two columns: UTC time, height; units cm, m, mm or ft) and prints the complex ratio q, the foretold swing of M2 with its error, and warnings. Keep `tidelib.py` beside it.

    python swing_from_one_year.py examples/eastport_2022.csv m
    python swing_from_one_year.py examples/new_haven_2010.csv m
    python swing_from_one_year.py examples/vlissingen_1996.csv cm

The worked example of Sec. S2 is the first of these: it gives 0.65 +- 0.07.

## Files
| file | content | source |
|---|---|---|
| yearly_constants.csv | complex constants (cm) of eleven lines per gauge and year; convention in Sec. S2 | computed by us from hourly levels of UHSLC, NOAA CO-OPS, Rijkswaterstaat, PEGELONLINE (WSV), Environment Agency |
| sealed_forecast_1.tsv | forecasts for 97 gauges, fixed 27 December 2026, 02:36 UTC (our own clock), sha256 e855cb1d0b0cbc43e92e15bdc505007aacd9b4a51c76b79b4db68319ef370cd9 | lines of TICON-4, doi 10.17882/109129, CC BY 4.0 |
| sealed_forecast_2.tsv | the same gauges with the form for strong daily tides, fixed 02:50 UTC, sha256 c3df964fa04f8e75a26c2b462d136209a2147a9139e5a7e5dab0c31679b6b246 | the same |
| forecasts_2571.tsv | forecast for each of 2571 entries of TICON-4 that meet the cuts; 2189 distinct places. Only its comment line was reworded later | the same |
| forecasts_2571_flagged.tsv | the same with q_L, q_MU, the complex lines and flags: possible river (guessed from the names of gauge and agency, not a classification of the site), strong daily tide and near 1 (both from the rounded F and forecast). The q column is Re q. The forecasts for strong daily tides were made with the rounded factors 6.17 and 10.03 in Eq. (S4), so the last digit can differ from the program. Entries whose two readings of q disagree are not in the list | the same |
| channels.csv, artificial_harbours.csv | results for 400 channels solved to first order and 384 stepped through two years | computed by us |
| printed_swings.csv | 18 swings of M2 | Pineau-Guillou, Lazure, Woeppelmann 2021, Table 1, doi 10.5194/os-17-17-2021 |
| amin_1987.csv | nodal terms of M2 at eight ports | Amin 1987, Int. Hydrogr. Rev. 64(2), Table 2(a) |
| baseline_rule.md | rule for "one year here or many years elsewhere", fixed 04:17 UTC, before the result by distance; sha256 a069f1ff072ec012a9cfe7d13653d159efea2b2eff110aecee9e36ef02b2f63b. Sec. S5 says where the program differs from it | |
| gauges_first_year.json, gauges_sealed.json, numbers.json, supplement_tables.tex | written by the programs | |
| ne_50m_land.geojson | coastline | Natural Earth, public domain |

## Names that can mislead
- `predicted_swing`, `law_M2`, `law_S2` in the fixed files are the forecasts in units of 3.73 per cent, under the names of the day.
- `minus_Gamma_foretold` and `minus_Gamma_measured` in `gauges_first_year.json` are both MINUS the Gamma of Eq. (1): Im(2D - 1), and the part of the nodal change of the phase of c = A exp(-iG) in step with -cos N. Neither is the daily term T; that is `first` minus `E1`.
- `first`: forecast from the first year with T; `every`: from the medians of all yearly lines; `first2`, `every2`: with the second-order term. `swing`: measured, in step with -cos N; `side`: with -sin N. `waters` in `numbers.json` counts chains of gauges less than 150 km apart.
- In `numbers.json`, `p95` is a 95th percentile, `max` a maximum; `miss` is a median.

## Gauges left out for their owners' terms
Rule: gauges whose owners' terms, as we read them, required special permission, restricted use or redistribution, or required us to send a copy or notice are left out. We read the archive's description file of each of the 672 records we had used, `https://uhslc.soest.hawaii.edu/rqds/metadata_yaml/<number><version>meta.yaml` (for example 220Ameta.yaml), section Comments, and the pages of the owners it names, on 27 December 2026. 62 gauges are left out, 38 of them from the first-year test. With permission a reader can put them back: add their yearly constants to `yearly_constants.csv` and run `recompute.py`; no rule of a test changes.

| owner | condition | where it stands | in the first-year test | in the test of strong daily tides | only in the table before |
|---|---|---|---|---|---|
| Bureau of Meteorology, Australia | the user is deemed to have accepted its copyright notice: where no other terms are stated, personal use or use inside one's organisation; not to be supplied to others, no commercial use, any other use by permission. Its tide pages state no other terms. Four Antarctic gauges also ask for copies of papers | files of the versions supplied by the National Tidal Centre; www.bom.gov.au/copyright | Tarawa 002, Nauru 004, Majuro 005, Suva 018, Rarotonga 023, Funafuti 025, Broome 166, Darwin 168, Rosslyn Bay 330, Brisbane 331, Bundaberg 332, Fort Denison 333, Townsville 334, Port Kembla 342, Cape Ferguson 343, Burnie 344, Lord Howe 399, Apia 401, Lautoka 402, Jackson 403 | Pohnpei 001, Port Vila 046, Thevenard 128, Portland 129, Christmas 170, Cocos 171, Esperance 176, Spring Bay 335, Booby Island 336, Hobart 339 | Honiara 009, Port Stanvac 100, Casey 130, Hillarys 132, Groote Eylandt 145, Davis 173, Mawson 177, Lombrum 400, Alofi 598, Macquarie Island 680 |
| South African Navy Hydrographic Office | asks everyone to request permission to use or reproduce the data | files of 181, 184, 220, 221 and the download page https://uhslc.soest.hawaii.edu/data/ for South Africa; all twelve files name the office as source | Durban 181, Port Elizabeth 184, Mossel Bay 185, Knysna 186, East London 187, Richard's Bay 188, Walvis Bay 220, Simon's Town 221, Port Nolloth 701, Luderitz 702, Saldanha Bay 703, Granger Bay 704 | none | none |
| port department of Western Australia; for Fremantle also Fremantle Ports | research and education only, no commercial benefit, not altered or passed on without approval, a copy of the publication; Fremantle Ports: not incorporated in another document without written authority | files 165A, 167A, 169A, 175A | Wyndham 165, Port Hedland 169 | Carnarvon 167 | Fremantle 175 |
| British Oceanographic Data Centre | levels not to be passed on; the centre to be informed of publications | files 293A, 294A, 295A | Lerwick 293, Newlyn 294, Stornoway 295 | none | none |
| Tonga Defence Services Hydrographic Unit | scientific use only, any other use, specifically commercial use, forbidden | file 038A | Nuku'alofa 038 | none | none |
| Danish Meteorological Institute | non-commercial use | files 837A, 838A | none | none | Gedser 837, Hornbaek 838 |

Kept: the files of 17 Japanese gauges carry an old notice that asked for a notice before re-use; the page it cites, www.jma.go.jp/jma/en/copyright.html, today allows re-use with credit (Public Data License 1.0).

What the choice does. First-year test with all 244 gauges: 279 for the forecast, 1439 for the equilibrium value, 1126 for the best number, slope 0.95, rank 0.63; with the 206 kept: 251, 1400, 1048, 0.95, 0.68. One local year against the nearest long record: median misses 0.075 and 0.089, closer at 121 of 217 gauges; now 0.076 and 0.083, closer at 93 of 184. In the first test of all (Table III, first row) the form without T missed its mark with 82 gauges (149 against 147); without 16 of them that were left out later it would have met it (117 against 122). We count it as missed. The two rows for strong daily tides held 5 and 7 such gauges; without them they read 0.21 and 0.31(15), missed as before.
The forecasts from TICON-4 keep the entries for these places, because TICON-4 is published under CC BY 4.0.

## Credits and rights
UHSLC: Caldwell, P. C., M. A. Merrifield, P. R. Thompson (2015), Sea level measured by tide gauges from global oceans - the Joint Archive for Sea Level holdings (NCEI Accession 0019568), Version 5.5, NOAA National Centers for Environmental Information, Dataset, doi:10.7289/V5V40S7W. Its depositary says that some of the data are under CC BY 4.0 and some under CC0. No hourly level of the archive is passed on here, only constants derived by us. Tidal constants for Norfolk Island 062B, Wewak 063, Port Moresby 064, Manus 065, Madang 066, Lae 067, Kavieng 068, Alotau 069 are supplied by the National Tidal Facility, The Flinders University of South Australia, Copyright reserved. The series 062A of Norfolk Island is from the CSIRO Division of Oceanography. The yearly constants given here for these gauges are our derivations; the conditions of the Facility also disclaim warranty and liability (see the UHSLC metadata). St. Peter & Paul Rocks 201, Natal 202, Fernando de Noronha 203, Praia 222, Dakar 223, Sao Tome 225: sea level inferred from a sub-surface pressure gauge, which measures the weight of water and air above it. Japanese levels: Japan Meteorological Agency, Public Data License 1.0. Andenes 800, Rorvik 803, Tregde 804, Vardo 805, Ny-Alesund 823: Norwegian Hydrographic Service, CC BY 4.0. NOAA National Ocean Service, CO-OPS: hourly heights; the levels of Eastport and New Haven in `examples/` are from there. Those of Vlissingen are from Rijkswaterstaat. Rijkswaterstaat: water levels. WSV: PEGELONLINE, licence DL-DE Zero 2.0. Contains Environment Agency information (c) Environment Agency and database right, licensed under the Open Government Licence v3.0. TICON-4: Hart-Davis, Dettmering, Seitz (2025), SEANOE, doi:10.17882/109129, based on GESLA-4; see also Piccioni and others (2019), doi:10.1002/gdj3.72. For material credited above under CC BY 4.0, including TICON-4, and the values transcribed from Pineau-Guillou and others (2021), the licence is https://creativecommons.org/licenses/by/4.0/. We selected and rounded tidal constants, derived new constants from hourly records and calculated forecasts. No endorsement by the providers is implied. Environment Agency licence: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/.
