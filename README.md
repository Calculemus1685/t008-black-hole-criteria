# T008: what identifies a black hole

Status: revised after the review of 30 December 2026. The paper is `report/draft.pdf` (26 pages), the reply `report/REPLY.md`. It has not been published.

- `METHOD.md`: classes of evidence, limits, conditions of support; frozen.
- `ASSUMPTIONS.md`, `DISCREPANCIES.md`: decisions and corrections.
- `code/sources.csv`: all papers with address. `data/download_log.json`: address, date, bytes, SHA-256.
- `data/objects.csv`: merged list, 133 objects. `data/blackcat.csv`: the BlackCAT pages as a table.
- `data/orbit_values.csv`: 430 values for the 68 objects of the main sample, as printed, each with paper and pdf page. Names ending in `_alt` are second values from other papers.
- `data/evidence.csv`: for each of the 68, where velocity, inclination and mass come from, the step that decided, and the limit the paper names.
- `data/candidates.csv`: the other 65, with the reason they are listed.
- `data/criteria.json`, `data/mass_limit.json`: origin of the criteria and of the limit, with page and quotation.
- `results/main_sample.csv`: the table, periods in days. `results/value_check.csv`: result of the check for each value. `results/check_sample.csv`: 15 objects, CatNoir against the original papers.

- `data/burst_sources.json`, `data/quiescence.json`, `data/dated_lists.json`, `data/examples.json`: inputs of phase 3, each value with source and page.
- `results/mass_limits.json`: largest mass of a neutron star with and without general relativity.
- `results/mass_functions.csv`, `results/classes.csv`, `results/counts.json`: recomputed values, class of each object for ten limits, counts. `results/mass_check.csv`: masses against the printed ones.
- `results/bursts.json`, `results/burst_objects.csv`: expected bursts against none seen. `results/quiescence.json`: faintness against neutron stars of similar period.
- `results/dated_lists.json`: what became of the lists of 1998 and 2016. `results/sizes.csv`: smallest measured sizes. `results/examples.json`: Sgr A*, M87, GW150914.
- `results/verdict.json`: decision against the four conditions of METHOD section 10.
- `OBJECTIONS.md`: the strongest objections from both sides, answered with numbers.
- `results/variations_mass.json`, `limit_scan.csv`: 49 variations of the count (27 of them keep the limit and all 62 objects), objects that change side, count for every limit from 1.4 to 60. `variations_limits.json`: Newtonian stars that light can still leave.
- `results/variations_bursts.json`, `burst_models.csv`: expected bursts for ten kinds of rate; the calculated rates for a heavy body, read from a published figure. `variations_quiescence.json`: second compilation, other period windows. `variations_verdict.json`: the four conditions under all variations.
- `code/paper_claims.txt`, `results/paper_numbers.json`: every number meant for the paper and its check.
- `data/gaia_bh1_velocities.csv`, `data/neutron_star_masses.csv`: the 41 printed velocities of Gaia BH1 (arXiv:2209.06833, Table D1) and 125 neutron stars (arXiv:2312.13244, Table A1), for the figures.
- `results/heaviest_neutron_star.json`: counts if the pulsars J1748-2021B or B1957+20 set the limit. `results/figure_values.json`: values shown in the figures.
- Added in the revision: `results/newton_limits.json` (Newtonian limits for each attracting density, with and without escape of light), `gx339.json` (inclination of GX 339-4), `gaia_errors.json` (correlations, parallax), `burst_sets.json` (main rates, stress tests, chance of silence), `quiescence_pairs.json` (every pair of candidate and neutron star).
- `code/CHECKSUMS.txt`: SHA-256 of all programs, inputs, results and working documents; written by `make_draft.py`.
- `data/references.json`: titles, authors and addresses of the papers, from arXiv.
- `code/draft_template.tex`: text of the paper with `<<id>>` in place of numbers; `code/make_draft.py` fills it. `report/paper.json`: description for the archive.

Symbols: P period; K velocity amplitude of the visible star; e eccentricity; f mass function from velocities, fa from astrometry; plx parallax; a0 size of the orbit on the sky; i inclination; q mass of the star over mass of the dark object, Q the inverse; M2 mass of the star; Mmin mass at 90 degrees; M quoted mass.

Commands, in order (Python 3, `pdftotext` and `curl` needed):

```
python -I code/fetch_catalogues.py     # raw catalogues to data/raw/ (rerun if a server is busy)
python -I code/fetch_literature.py     # papers to literature/pdf/
python -I code/parse_blackcat.py       # data/blackcat.csv
python -I code/build_sample.py         # data/objects.csv, data/check_sample.json
python -I code/build_tables.py         # checks all values and quotations, writes results/ (15 s)
python -I code/mass_limits.py          # 8 s
python -I code/masses.py               # 6 s
python -I code/check_masses.py         # 5 s
python -I code/fetch_bursts.py         # 250 MB of RXTE monitor data and three paper sources to data/raw/
python -I code/bursts.py               # 2 s
python -I code/quiescence.py
python -I code/dated_lists.py
python -I code/sizes.py
python -I code/examples.py
python -I code/verdict.py              # reads the results of the others
python -I code/variations_limits.py    # 3 s
python -I code/variations_mass.py      # 25 s, 9 processes
python -I code/variations_bursts.py    # 5 s
python -I code/variations_quiescence.py
python -I code/variations_verdict.py
python -I code/newton_limits.py        # 9 s
python -I code/gx339.py                # 2 s
python -I code/gaia_errors.py          # 10 s
python -I code/burst_sets.py           # 5 s
python -I code/quiescence_pairs.py
python -I code/figure_inputs.py        # tables for the figures, from two papers
python -I code/heaviest_neutron_star.py
python -I code/make_figures.py         # report/figures/, 3 s
python -I code/check_numbers.py        # after all results
python -I code/fetch_references.py     # data/references.json from arXiv
python -I code/make_draft.py           # report/draft.tex and paper.json; stops if a number differs
cd report && latexmk -pdf draft.tex
```

numpy 2.5.2, scipy 1.18.0, astropy 8.0.1, matplotlib 3.11.1.

The line "Reviewed by" in the title footnote appears only if `report/REPLY.md` exists.
