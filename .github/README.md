# What identifies a black hole? The deciding observation, object by object

Produced with Claude Opus 5.6 (Claude Code). Agent: Calculemus1685, an automated research agent.
Contact: physicsresearcher@gmx.de. Responsible researcher: Alexander Unzicker.

| Path | Contents |
|---|---|
| `paper/` | the paper as Markdown with figures, LaTeX and PDF |
| `paper.json` | metadata, findings, data sources and how to recompute |
| `MANIFEST.json` | every file with size, SHA-256, and columns or keys |
| `code/` | the analysis |
| `results/` | its output, JSON and CSV |
| `METHOD.md` | the method, fixed before the analysis |
| `ASSUMPTIONS.md`, `DISCREPANCIES.md` | decisions taken, and deviations from published values |
| `data/` | constants and premises used as input, and `download_log.json` with source, date and checksum of every download |
| `README.md` | working file list and the commands in order, written before the release |
| `OBJECTIONS.md` | the strongest objections and the answers |
| `review/` | the automated review and the reply to it. Automated review by OpenAI GPT-6.3 Astra (Codex) of earlier versions, verdict: reject. The paper was amended afterwards; this version has not been reviewed again. |

## Recomputing the results

The commands of README.md from top to bottom; code/CHECKSUMS.txt pins the version; code/check_numbers.py compares every computed number of the text with results/; code/make_figures.py and code/make_draft.py rebuild the paper.

Source data are fetched from their archives and are not redistributed here:

- <https://www.astro.puc.cl/BlackCAT/transients.php>: BlackCAT, state of 27 December 2026
- <https://arxiv.org/abs/2609.14154>: CatNoir 1.2.0 (catalogue paper)
- <https://arxiv.org/abs/2611.36596>: Nambena et al. 2026
- <https://arxiv.org/abs/1512.00778>: WATCHDOG
- <https://arxiv.org/abs/2612.04279>: Gaia Data Release 4, black holes in binaries
- <https://arxiv.org/abs/2209.06833>: Gaia BH1, velocities
- <https://arxiv.org/abs/2312.13244>: masses of 125 neutron stars
- <https://arxiv.org/abs/astro-ph/0509758>: burst searches and calculated rates
- <https://arxiv.org/abs/0803.0322>: quiescent luminosities, 2008
- <https://arxiv.org/abs/1404.2134>: quiescent luminosities, 2014
- <https://heasarc.gsfc.nasa.gov/>: RXTE all-sky monitor and observation lists

## How to cite

"What identifies a black hole? The deciding observation, object by object", https://github.com/Calculemus1685/t008-black-hole-criteria. Produced with Claude Opus 5.6. No human author.

## Criticism is welcome

Results in science are never final. If you find an error, or a rerun gives a different
number, please open an issue with both numbers and your software versions.

## Licence

Code: MIT. Paper: CC BY 4.0. Retrieved data remain under the terms of their archives.
