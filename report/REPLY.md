# Reply to the review of 30 December 2026 (T008-r1)

No headline count has changed: 49 of 62 objects are heavier than the weighed neutron stars, 42 of them by the mass function alone, 26 of 39 without the new Gaia objects, 15 with evidence for a missing surface, 78 of 127 entries without a secure mass. Four statements around these counts were wrong or too strong and are corrected: that the candidates of 2008 are fainter than *every* neutron star of similar period, that GRS 1915+105 should have burst with *every* rate, that Newton's theory gives counts from 0 to 46 (it is 0 to 50), and that the Gaia team rejected 71 candidates (it is 72).
The reviewer is right on all four necessary corrections and on the three minor points. The formal verdict stays "mixed", but one of its conditions is now met only through a compilation that we added after the first results, and the paper says so.

Section and table numbers refer to the revised paper (26 pages). A dagger in the paper marks every test made after the first results; all new tests carry it.

## 1. A neutron star with only an upper limit: right, corrected

**Checked** (`code/quiescence_pairs.py`, `results/quiescence_pairs.json`). We listed every pair of a candidate and a neutron star with periods within a factor of 2.

| compilation | candidates compared | pairs | decided by a measured neutron star | candidates with an open pair |
|---|---|---|---|---|
| 2008 | 10 | 41 | 33 | 8 |
| 2014 | 11 | 55 | 55 | 0 |

All eight open pairs belong to one neutron star at 7.1 hours, for which the figure of 2008 shows only a limit (log luminosity 32.3). Its true value could lie below the candidates, as the reviewer says. Only 4U 1543-475 and XTE J1550-564 had no open pair. All decided pairs, 33 and 55, go the same way: the candidate is fainter.

The claim survives through two other sources. The compilation of 2014 shows a measured value at this period and has no open pair. By its period the star is MXB 1659-29, which was detected in each of seven observations (Cackett et al. 2008, read for this revision). Its lowest printed flux gives about 8e31 erg/s at 10 kpc; the brightest of the eight candidates has 3e31. At 6.5 kpc, below the printed estimates of its distance, the two would be equal.

**Changed.**
- Plain words, abstract, Section 6.2: "fainter than every neutron star of similar orbital period *whose luminosity has been measured*". Open comparisons are counted and named.
- Figure 4: the star with only a limit is marked; Swift J1357.2-0933 and MAXI J1659-152 have bars for distance, the first also for its period. All 55 comparisons hold at the largest distances and for 2.5 to 3.1 hours.
- Table 6: the ten-object condition is met only through the compilation of 2014 (11 objects, none open, 8 with a secure mass). The one of 2008 alone gives 2 without an open comparison.
- Section 6.3: 15 objects have evidence in the main count, 18 with the second compilation, and these 18 keep it if all open comparisons are dropped. With 2008 alone and without open comparisons 9 remain.
- Table 7 now shows which compilation covers which object, so that the 15 can be counted.

## 2. "Every rate" and the meaning of silence: right, corrected

**Checked** (`code/burst_sets.py`, `results/burst_sets.json`). With a tenth of the first rate 2.6 bursts are expected from GRS 1915+105, so no object reaches 3 in every row. The sentence was wrong. It is true for the seven main rates, where the lowest value for this object is 3.6.

The second point is right as well. If one neutron star in 13 is silent for unknown reasons and the others scatter as observed, 3 expected bursts leave a chance of 0.32 for silence, not 0.05. Even the largest number expected of any object (61) leaves 0.10. No single object is significant in this picture. The group is: the chance that all 12 are silent is 2e-8 to 5e-4 for the main rates and at most 0.012 in the stress tests.

**Changed.**
- Table 4 separates seven main rates (17 to 123 expected) from five stress tests (8 to 61). The abstract gives both ranges.
- Section 6.1: the group result depends on the objects differing independently of each other, and this condition now stands in the main sentence. "For single objects it is not" significant is part of it. The scatter law (log-normal, each of 13 neutron stars counted once) is stated.
- Section 6.3: the variation with 14 objects refers to "every main rate".
- New Appendix B with Table 8: for each of the 12 candidates the searched time, the time in the range where bursts are expected, the mass and the expected number for the seven main rates; and how daily brightness was assigned to observations. We assume that every burst during an observation is detected. If only a share is, all numbers fall by that share.

## 3. GX 339-4 and the Gaia errors: right, corrected; no count changes

**Checked** (`code/gx339.py`, `results/gx339.json`). We confirm the reviewer's numbers: at 37 degrees and q = 0.18 the dark mass is 12.2 and the star 2.2, twice the 1.1 solar masses on which that end of the range is based. The central values allow 49 to 76 degrees and at most 6.1 solar masses.

We then drew velocity, mass ratio and angle together and kept only draws without eclipses and with a star of at most 1.1 or 1.4 solar masses.

| weighting of the angle | share of draws above 2.53 |
|---|---|
| fixed in advance: even from 37 to 78 degrees | 0.99 |
| joint draws, angle even or orientation random, cap 1.1 or 1.4 | 0.98 to 0.99 |
| always the largest angle without eclipse, cap 1.1 | 0.90 |
| always 78 degrees | 0.89 |

So the object passes with each weighting we tried and fails the 95% rule without one.

**Gaia** (`code/gaia_errors.py`, `results/gaia_errors.json`). The table of the discovery paper does not print the correlation between orbit size and parallax. With any correlation from -1 to +1, and parallaxes shifted by -0.02 to +0.04 milliarcseconds, all 23 objects stay heavy. BH13, which the reviewer names, moves between class 1 and class 2 (5th percentile of its mass function 2.52); its mass stays above the limit. With all errors doubled BH4 drops out.

**Changed.** Section 4 gives 26 of 39 as the result with a weighting and 25 of 39 as the cautious one; so do Table 6 and the limitations. A new paragraph covers the Gaia errors. Figure 3 (right) shades the range that fits the central values and draws the rest dashed. Section 2 says that the quantities of one object are drawn independently.

## 4. The range of Newtonian limits: right, corrected

**Checked** (`code/newton_limits.py`, `results/newton_limits.json`; `code/variations_mass.py`). The limit of 1.65 (free neutrons, all energy attracts) stood in the text but not in the range. It leaves 50 of 62 and 27 of 39. While filling in the missing definitions we also found that our two limits for the stiffest matter use the density of all energy, while the usual 5.73 for free neutrons uses that of rest mass. We computed the missing combinations: with rest mass the stiffest matter has no largest mass.

**Changed.**
- The range is now 50 down to 0, in the abstract, Section 5, Table 1 and the conclusion. The text adds that 1.65 cannot be the limit of real neutron stars, because heavier ones have been weighed; without it the largest count is 46.
- New Table 2 with all six cases, with and without the condition that light can leave the surface. Section 5 states the equation, the attracting density, the matter below and above the matching density, the matching density and how the largest mass is found.
- "Excluding heavy neutron stars needs general relativity" is limited to the conventional bound near 3 that holds for every kind of matter. The paper now says that Newton's theory can exclude them too, once the matter is specified.

## 5. The Gaia selection (residual): right, corrected

**Checked** at the source (arXiv:2612.04279, Sections 2.1 to 2.3). 126 candidates split into 103 orbits from positions (60 unreliable, 5 refuted, 17 uncertain, 21 kept), 8 from velocities (5 rejected, 2 uncertain, 1 kept) and 15 combined ones (2 rejected, 9 uncertain, 4 kept). That gives 72 rejected and 28 uncertain. We had 71 and 29.

**Changed.** The numbers in Section 8 and `data/dated_lists.json`. Section 2 describes the separate cuts, says that none of them equals our 95% rule, and that BH4 and BH13 need the mass of the star. The count without the 23 stays beside every main count.

## 6. Definitions and labels (residual): right, corrected

**Changed.**
- Section 1 separates "heavier than the weighed neutron stars", which is what we count, from "compact and dark" (Section 7) and "heavier than any neutron star" (Section 5). The titles of Section 4 and the caption of Figure 3 follow this.
- Table 3 separates arguments from something not seen from those that rest on a measured signal (ring, damped oscillation). The abstract now says six kinds of argument, three of which apply to the stars; it said five.
- Section 2 says what is recorded, what is inferred with undisputed physics and what exists only within a model, and explains the labels. The mixed verdict and the Newtonian counts carry a label.
- The paragraph on objects without a horizon (Section 9) is conditional and says that there is no evidence for them.

## 7. Traceability (minor): right, corrected

**Changed.**
- Gaia BH1 in Table 7: 3.9358 [3.9355, 3.9362].
- Table 9: number and share, with the denominator explained. For the 20 BlackCAT objects it is 67 of 85, because the 65 candidates stay in the list.
- DOIs, checked at Crossref, for the old papers that had only an ADS address. The 2019 thesis and the 2009 study are numbered references marked "not openly accessible, not read".
- `code/CHECKSUMS.txt` holds the SHA-256 checksums of all programs, inputs, results and working documents; the paper prints the checksum of that file. The public repository is created only when the paper is released.

DISAGREEMENT: none
