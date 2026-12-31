# ASSUMPTIONS: T008

Form: question / assumption / reason / consequence if wrong.

Phase 1:

- **A1. Which objects are "catalogued"?** / The union of CatNoir 1.2.0, Nambena 2026, BlackCAT (27 December 2026) and WATCHDOG 2016. / No single list holds quiet binaries, transients and persistent sources together. / Another union changes the denominators; candidates would shift more than the main sample.
- **A2. The new Gaia objects BH4 to BH26 are in the sample, but every headline count is given without them too.** / They are "confirmed" in CatNoir, but were selected by mass function. / Counting them only in the total would raise the share of class 1 by selection.
- **A3. The Gaia papers of 20 and 24 December 2026 are named, not counted.** / They are in none of the four lists. / Up to 22 more objects, all of the same kind.
- **A4. Headline counts are for the Milky Way.** / The brief asks for "our galaxy". / Six objects in other galaxies are shown separately.
- **A5. The verdict on (A) uses the heaviest measured neutron star, not 3 solar masses.** / The brief asks for a limit not taken from the theory. / The measured limit is lower than the theoretical one, so more objects pass. It shows "heavier than all known", not "heavier than all possible". The paper must say this next to the count.
- **A6. Exceeding a limit means 95% of the draws.** / Usual one-sided level. / Varied: 90 and 99%.
- **A7. The astrometric mass function counts as class 1, marked 1a.** / It is a lower limit from Kepler's law, like the spectroscopic one. / It contains a measured inclination. A reader who objects can look at 1s alone.
- **A8. An inclination from a radio jet or from the X-ray disc is class 3.** / It assumes that the jet or inner disc is aligned with the orbit; for MAXI J1820+070 a misalignment is published (named in arXiv:2606.19952, to be checked). / GRS 1915+105 depends on it.
- **A9. Velocities inferred from the width of the hydrogen line are class 3K.** / The companion was not seen. / Moves about five objects.
- **A10. Lensing is class 3L.** / The factor between angle and mass is taken from general relativity. The deflection itself is well tested in weak fields. / One object.
- **A11. "Clear majority" is two thirds; "a number of objects" for a horizon criterion is 10.** / Two thirds is clearly more than chance would give near a half. Ten is half of the 20 objects BlackCAT calls dynamically confirmed. / Both fixed before counting.
- **A12. Distant galaxy: M87, not NGC 4258.** / Only M87 has both a mass and an image. / Its masses from stars and from gas differ by about a factor of two, which has to be reported.
- **A13. Event: GW150914.** / An open paper (arXiv:1608.01940) argues with orbits rather than with the full waveform. GW250114 belongs to topic R11.
- **A14. A university copy of Rhoades and Ruffini 1974 was not used.** / The journal is closed; the copy is on a course page of a third party. / The paper is listed as closed; its content is cited through Kalogera and Baym and through Chamel et al., and said to be so.
- **A15. No commit was made.** / Phase instructions do not ask for one. / `data/` is ignored by git and needs `git add -f`.

Phase 2:

- **A16. Which paper is "the original" when a catalogue cites several?** / The latest cited one that measures the quantity (METHOD section 3); newer papers not cited there are kept as `_alt` values. / Frozen rule. / Matters for Cyg X-1: 21.2 +- 2.2 (2021) is the main value, 12.7 to 17.8 (2025) the alternative. Both are far above every limit.
- **A17. Velocities from a wind line (NGC 300 X-1, IC 10 X-1) are treated like class 3K.** / The line forms in the wind and was not shown to follow the star; for IC 10 X-1 its phase contradicts the X-ray eclipse (Laycock et al. 2015). METHOD has no class for this. / Only objects in other galaxies, so no headline count changes. Give the count of the other galaxies with and without this.
- **A18. An inclination from the depth of the dip in the hydrogen line is not "2i".** / METHOD names eclipses, light curve and astrometry. The dip uses an empirical relation, like the line width. / If a mass exceeds the limit only with such an inclination, the object goes to class 3. Affects GRO J0422+32, XTE J1859+226 and three objects that are 3K already.
- **A19. GRO J0422+32: main inclination 55.6 +- 4.1 degrees (2022), alternative 45 +- 2 (2003, light curve).** / "Latest that measures" decides. / This object can change sides. Both outcomes must be printed.
- **A20. XTE J1859+226: K = 550 +- 59 km/s, not 562 +- 40.** / The second value mixes in the line width. / Larger error, so slightly harder to pass.
- **A21. GRO J1655-40: K = 226.1 +- 0.8 km/s (2008), alternative 215.5 +- 2.4 (1999, quiescence).** / "Latest that measures". The two exclude each other. / With the smaller one f is 2.73 instead of 3.16; phase 4 varies it.
- **A22. HD 130298: the inclination of 54 degrees is not used for a class.** / It holds only if a brightness period of 2.8 days is the rotation of the star, and the paper says that the origin of the signal is not known. / None for the class: the minimum mass of 7.7 +- 1.5 at 90 degrees does not need it.
- **A23. Periods without a printed error:** Swift J1357.2-0933 (2.8 h), MAXI J1803-298 (about 7 h). / 10 percent, marked, as METHOD says. / Both are 3K objects.
- **A24. "Not stated" in the column `limit_named` means that a word search of the paper found no sentence comparing the mass with a limit.** / The papers were searched, not read from end to end. / A count of papers that name a limit is a lower bound.
- **A25. Reasons for the 65 candidates come from one paper or catalogue entry each** (WATCHDOG for 50, single papers for 10, BlackCAT notes for 5). / The question is why the object was listed. / Newer evidence is not covered; phase 3 looks at reclassified objects separately.

Phase 3:

- **A26. Printed limits and ranges.** / An upper limit on the inclination is used as the inclination, an upper limit on the companion mass or mass ratio as zero, a lower limit on the inclination as 90 degrees; ranges are uniform. / Always the end that makes the dark mass smallest, except for ranges, where METHOD fixes "uniform". / For GX 339-4 this decides the class, see A27.
- **A27. GX 339-4 is class 2i by the letter of METHOD** (37 to 78 degrees, uniform: above L_M in 99.0% of the draws). / At 78 degrees it passes in only 87%, and the authors do not exclude a neutron star. / Without the 23 new Gaia objects, S2 stands or falls with this one object. Both results are printed everywhere.
- **A28. New label 3d** for an inclination from the dip in the hydrogen line (A18). / METHOD has no name for it. / Belongs to class 3. No object needs it for L_M.
- **A29. Burst estimate: length of observation.** / The exposure of the published search for bursts is used, not the full archive, and only until the end of that search. / Only there has somebody looked and found none. / Later observations (Swift J1753.5-0127, MAXI J1659-152) are left out; the estimate is too low rather than too high.
- **A30. Burst estimate: luminosity.** / Daily rate of the RXTE all-sky monitor, Crab = 75.44 counts/s = 2.8e-8 erg/cm2/s (2 to 10 keV), total = twice that. / A single factor for all states is rough. / Varied by 0.5 and 2: 7 to 9 of 12 candidates meet B1.
- **A31. Burst rates.** / Rate A: Fig. 16 of Galloway et al. 2008 (known bursters, too high for neutron stars in general). Rate B: Tournear et al. 2003, 19 bursts in 1122 ks, neutron stars chosen without regard to bursts. MINBAR could not be downloaded (D24). / Both kinds asked for in METHOD section 7. / Both give 8 objects.
- **A32. B2 uses one compilation,** Fig. 9 of Narayan and McClintock 2008, points read from the vector file of the figure; objects identified by period. Upper limits for neutron stars are not used, upper limits for candidates are. / The largest compilation read that prints both kinds. / 10 objects; 9 if "similar period" means a factor 1.5, 8 if only objects heavier than L_M count.
- **A33. B3 is counted from Done and Gierlinski 2003:** Cyg X-1, GX 339-4, XTE J1550-564, XTE J1859+226, GRO J1655-40. / The only classification of single objects that was read. / 5 objects, far from 10 in any case.
- **A34. Smallest size.** / Closest approach of the visible star; for X-ray sources also the Roche lobe; for four objects the radius of a Kepler orbit with the fastest X-ray oscillation, which bounds the size only if the oscillation is an orbit. / Works without general relativity. / The first two say little about compactness: at least 60 000 GM/c^2.
- **A35. Lifetime of a dark cluster** after Maoz 1998, for neutron stars of 1.4 solar masses with an assumed radius of 10 km, half the mass inside the measured radius. / Same formula for all centres. / Near the radio rings the stars would move at a good part of the speed of light, where the formula is only an order of magnitude.

Phase 4:

- **A36. Burst rate of a heavy body.** / Three versions beside the rates of neutron stars: rate times 1.4/M; the calculation of Remillard et al. 2006 for 8 solar masses, read from its Fig. 9; both with nothing below log(L/L_Edd) = -1.5 in the calculation, as the authors do. / At equal L/L_Edd the gas per area and second falls as 1/M if the radius grows with the mass; phase 3 ignored this. / The expected number is 17 to 123 instead of 113 to 123. The paper must give the range and must not lead with 113 to 123.
- **A37. The factor 1.4/M assumes a fixed amount of gas per area at ignition.** / The published calculation lets it vary and gives higher rates (33 to 108). / 1.4/M is the unfavourable end.
- **A38. Second compilation for B2:** Armas Padilla et al. 2014, Fig. 3, points read from the vector file, objects named by period. Three points were left out because they fit no object or two. / The newest compilation of both kinds that was read. / 13 instead of 10 objects. The main result stays the one of 2008 (10), as METHOD asks for one compilation; the 13 is a variation.
- **A39. "Inclinations selected by X-rays" (METHOD section 11)** means: from the absence of eclipses, a grazing eclipse, dips, or a jet. / The wording was open. / Two reasonable readings differ only in GX 339-4.
- **A40. Limit "light can still leave the surface".** / Largest mass on the Newtonian sequences with 2GM/(Rc^2) <= 1. / Answers the objection that a star of 57 solar masses would not look like a star. / 8.7, 6.5 and 2.8 solar masses. Added after the results; it is a variation, not a new L_N2.
- **A41. Limit for a dark pair: twice L_M = 5.06.** / Two of the heaviest known neutron stars. Applied to all objects and, separately, only to those without X-rays. / A detached dark companion may be double. / 40 or 45 instead of 49.
- **A42. S2 is reported as "not stable", not as "met".** / In 27 variations (first written as 28, see D43) with all 39 objects it is met 11 times. / The verdict of phase 3 by the letter stays, with this sentence beside it.

Phase 5:

- **A43. L_M stays 2.53 although two pulsars were printed with larger masses.** / PSR J1748-2021B (2.74 +- 0.21, later 2.548 +0.047-0.078) and PSR B1957+20 (2.40 +- 0.12). / Of the first only the total mass is measured; its own mass assumes a random orientation, which METHOD refuses for black holes. The second was revised to 1.81 +- 0.07. / Limits 2.597 and 2.625: count unchanged, 49 and 26. Limit 3.085: 44 of 62, 22 of 39, 83 of 127 entries without a secure mass. The paper says "heaviest reliably weighed neutron star" and prints these counts.
- **A44. The object in omega Centauri (arXiv:2606.18350, 4.46 +1.22-1.01) is named but not counted.** / It is in none of the four lists. / METHOD fixes the sample by the lists.
- **A45. The object shown in detail is Gaia BH1.** / 41 printed velocities, no X-rays, class 1. / Our fit: period 184.86 d, K 66.5 km/s, e 0.444, f 4.04 (paper 4.08 +- 0.08); 0.3 km/s added to the errors for the zero points of the instruments. / The counts use the later value 3.94, not this fit.
- **A46. The dagger marks everything not named in METHOD section 11.** / Named there: other limits, 90% and 99%, isotropic inclinations, no X-ray inclinations, smaller published velocity, without the new Gaia objects, burst rates halved and divided by ten. / All other variations, also the compilation of 2014, carry it.

Revision after the review of 30 December 2026:

- **A47. A pair with a neutron star that has only an upper limit is "open".** / It counts neither for nor against. An upper limit for a candidate is used as its value. / An upper limit bounds the brighter side from the wrong end. / 2008: 8 of 10 candidates have one open pair; 2014: none.
- **A48. The main count of objects with evidence stays 15** (compilation of 2008, measured neutron stars only). / METHOD asks for one compilation; the later one is a variation. / 18 with both, 9 with 2008 alone and no open pair.
- **A49. The neutron star at 7.1 hours is MXB 1659-29.** / By its period; the figure of 2008 prints no names. / Its measured flux (Cackett et al. 2008) supports the result but is not needed for it. / At 6.5 kpc it would equal the brightest of the 8 candidates; estimates start at 10 kpc.
- **A50. Main rates and stress tests.** / Main: two neutron-star rates, the same times 1.4/M, three calculated ones. Stress: luminosity halved, rates halved, rates divided by ten. / The first are estimates, the second are made low on purpose. / "Every main rate" means seven.
- **A51. Mixture for the bursts.** / Log-normal factor with mean and scatter of 13 neutron stars, each counted once; 1 in 13 silent; objects independent. / The simplest form that contains the silent one. / A common cause is not covered.
- **A52. GX 339-4, joint draws.** / Velocity and q normal, angle even or orientation random, no eclipse, star at most 1.1 (2008) or 1.4 (2019) solar masses. / The two ends of the printed range come from these conditions. / No weighting is supplied by the data.
- **A53. Gaia: correlation of orbit size and parallax from -1 to +1, parallax shifted by -0.02 to +0.04 mas.** / The table prints no correlations. / Covers every possible correlation. / All 23 stay heavy.
