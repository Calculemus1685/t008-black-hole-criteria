# METHOD: T008, what identifies a black hole

Written 2026-12-30, phase 1, and frozen. Later changes go to `DISCREPANCIES.md`, never here.

**What was known when this was written.** The catalogues had been downloaded and looked at, including the printed masses and mass functions. The papers on bursts, on the mass
limit and on the new Gaia objects had been read. The rules below are therefore not blind. No mass function had been recomputed, no object assigned to a class, nothing counted.

## 1. Two statements

- **(A)** The object is dark, compact and heavier than any neutron star.
- **(B)** The object has a horizon.

They are judged separately. That (B) cannot be shown directly even in principle is known (Abramowicz, Kluzniak, Lasota 2002) and is not a finding. An unproved horizon is never used as an argument that an object is not a black hole.

## 2. Prior work, and what remains

- **Sorting by evidence exists.** WATCHDOG (Tetarenko et al. 2016) sorts 77 objects into A (mass from the orbit, 21), B (X-ray behaviour, 30) and C (weak evidence, 26). BlackCAT marks 20 of 75 as dynamically confirmed. Van Paradijs 1998 separates mass function, inclination and mass for 10 objects and lists 25 by X-ray spectrum.
- **Mass lists exist.** Rocha et al. 2026 (CatNoir, 42 objects in the paper, 64 in version 1.2.0) and Nambena et al. 2026 (40 objects) recompute masses with errors. Both take the objects to be black holes.
- **That the mass limit needs general relativity is known.** Celotti, Miller and Sciama 1999, p. 13, say so in words, and that with Newtonian theory all candidates of the time could be neutron stars. Chamel et al. 2013 state that an incompressible star has no largest mass in Newtonian gravity.
- **The burst argument has been quantified** (Tournear et al. 2003, Remillard et al. 2006) and criticised (Abramowicz et al. 2002). No quantitative update after 2006 was found.
- **Not found:** a count, object by object, of how many pass by the mass function alone, how many need an inclination, how many a model, for several limits including one not taken from general relativity; a test of the 1998 and 2016 candidate lists against what became of them; a table criterion by assumption covering all classes. This is what the task adds.

## 3. Objects

- Source lists: CatNoir 1.2.0, Nambena et al. 2026, BlackCAT (state of 2026-12-27), WATCHDOG 2016. Merged by `code/build_sample.py` into `data/objects.csv`: 133 objects.
- **Main sample:** every object that CatNoir or Nambena list, that BlackCAT marks as dynamically confirmed or gives an orbital velocity for, or that WATCHDOG puts in class A. 68 objects, 62 in the Milky Way.
- **Candidates:** the other 65. They count in "all catalogue entries".
- The six objects in other galaxies are shown and counted separately. **Headline counts are for the Milky Way.**
- **The 23 new Gaia objects (BH4 to BH26) are always shown separately as well.** Their authors selected them by mass function and companion mass, so they pass by construction. Every headline count is given with and without them.
- Later Gaia papers of December 2026 (arXiv:2612.33435, 2612.41239) are named, not counted: they are in none of the lists.

**Which value is used.** The original paper cited by the catalogue; if several, the latest one that measures the quantity. If the lists differ by more than their errors, the original paper decides and the case goes to `DISCREPANCIES.md`. A missing error is set to 10% of the value and marked.

**Check sample, drawn in advance** (seed 8, `data/check_sample.json`): the first 12 objects of `order` and the first 3 of `order_gaia_dr4` are compared with their original papers. An object whose paper is not open is noted and replaced by the next in the list.

## 4. Mass from the orbit

- Spectroscopic: f = P K^3 (1 - e^2)^(3/2) / (2 pi G) = M sin^3 i / (1 + q)^2, with q = companion mass over M. Kepler and Newton at distances of many thousand gravitational radii or more. f < M always.
- Astrometric: f = (a0/parallax)^3 / P^2 = M^3 / (M + M_star)^2 for a dark companion. The inclination is measured and already contained in it. f < M always.
- Constants: G M_sun = 1.32712440018e20 m^3/s^2; day 86400 s; astronomical unit 1.495978707e11 m.
- Errors by Monte Carlo, 200 000 draws, normal or two-sided normal as printed, ranges as uniform.
- **First check:** the recomputed f against the printed f. Agreement means within 2 combined errors or 3%.

## 5. Classes of evidence for the mass

For a given limit L, an object gets the **first** class it satisfies. "Exceeds L" means: at least 95% of the draws lie above L.

| Class | Rule | What it assumes beyond Kepler and Newton |
|---|---|---|
| **1** mass function alone | f exceeds L | the measured velocity is that of the star; the light belongs to one star |
| 1s, 1a | spectroscopic, astrometric; reported separately | 1a: the companion emits no light |
| **2** geometry added | M exceeds L with: 2q companion mass, i at 90 degrees; 2i inclination measured from eclipses, light curve or astrometry (not from a radio jet, see 3j) | stellar models for the companion; shape of a star that fills its Roche lobe |
| **3** model | M exceeds L only with: 3K velocity inferred from the width of an emission line; 3x mass from X-ray spectrum or variability; 3L gravitational lensing; 3j inclination taken from a jet or from the X-ray disc | 3K an empirical relation; 3x a disc around a black hole, that is, general relativity; 3L light deflection of general relativity |
| **4** orbit measured, L not exceeded | an orbit exists, and M exceeds L in fewer than 95% of the draws | |
| **5** no mass | listed because it behaves in X-rays like other candidates | that X-ray behaviour identifies the class |

- An isotropic inclination is never used to lift an object into class 2. It is a variation for phase 4.
- An absence of eclipses may bound the inclination from above. This raises the mass and is allowed in 2i.
- **Dark and compact** are recorded for each object of classes 1 to 3: what shows that the companion is not a normal star (missing light, X-rays, variability), and the smallest measured size. An object without such evidence is marked "heavy, not shown to be dark".

## 6. The limits

| Name | Value (solar masses) | Origin | General relativity? |
|---|---|---|---|
| **L_T** | 3.0; variants 2.2, 2.9, 3.2, and 3.2 raised by 25% for rotation = 4.0 | Rhoades and Ruffini 1974 as described by Kalogera and Baym 1996, who find 2.9 and 2.2 | yes: the equation of stellar equilibrium |
| **L_M** | 2.53 = 2.35 + 1.645 x 0.11 | heaviest measured neutron star, PSR J0952-0607 (arXiv:2512.05099); rule below | no for the orbit; the light-curve model of the companion enters |
| **L_N1** | the Chandrasekhar mass for free neutrons, computed from constants (about 5.7) | Newtonian star of free neutrons; Eksi 2015 eq. 3.1 | no; nuclear forces neglected |
| **L_N2** | to be computed | Newtonian equilibrium, known matter up to a density r, above it pressure rising with sound speed c, as in Rhoades and Ruffini; r = 1 and 2 times 2.7e14 g/cm^3 | no; special relativity only |
| **none** | no limit | Newtonian star of incompressible matter | no |

- **Rule for L_M:** the heaviest object shown to be a neutron star by pulsations or bursts, whose mass error is at most 10%. If phase 2 finds a heavier one by this rule, it replaces the value and the change is recorded. Variant: 2.08 +- 0.07 (PSR J0740+6620, arXiv:2104.00880; uses the light delay of general relativity in a weak field).
- **What L_M can and cannot do.** It is not taken from the theory. It shows that an object is heavier than every known neutron star, not that no neutron star could be so heavy.
- **Verdict on (A)** uses L_M. Counts for L_T, L_N1, L_N2 are always printed beside it. They answer the question which objects remain if general relativity is not assumed.

## 7. Criteria for the horizon

| | Criterion | Recorded | Inferred |
|---|---|---|---|
| B1 | no thermonuclear bursts | X-ray counts over time | gas does not collect on a surface |
| B2 | faint when accreting little | X-ray luminosity in quiescence | energy vanishes instead of being radiated at a surface |
| B3 | X-ray spectrum | soft spectra without a second hot component | no layer where gas hits a surface |
| B4 | image and infrared faintness | radio interferometry, infrared flux | dark centre; no warm surface |
| B5 | ringdown | strain of a gravitational-wave detector | damped oscillation of a horizon-sized object |

Two questions are answered for each with source and page:

1. **Does a step use general relativity?** Yes if any step needs its field equations or one of their solutions: a mass limit used to choose the objects, a smallest radius, a redshift, a metric, a waveform. The weak-field redshift alone (GM/Rc^2, which follows from the equivalence principle) does not count. A mass limit does not count either if the same objects can be chosen with L_M instead of L_T.
2. **Has the matter model been tested independently?** Yes if the same model, with nothing adjusted, predicted data on objects known to have a surface, and the step from those objects to the candidates is itself supported by a measurement.

**An object meets a criterion** if a paper that was read, or our own calculation, shows it for this object. B2: a measured quiescent luminosity below that of every neutron star of similar orbital period (within a factor 2) in the same compilation. B3: a published spectral classification of this object as disc without boundary layer. B4, B5: an image, or a measured ringdown. Membership in a list is not enough.

**Bursts, own estimate (B1).** Expected number = observed burst rate of neutron stars at the same luminosity over Eddington luminosity x observing time of the candidate. The rate comes from data (MINBAR), not from a burst theory. Rates are taken only from neutron stars *not* chosen because they burst, as far as the data allow; both versions are given. An object **meets B1** if at least 3.0 bursts are expected and none was seen (chance below 5%). Published values (Tournear 2003, Remillard 2006) are reproduced first. The remaining assumption is stated every time: ordinary gas reaches a surface and burns there as on a neutron star.

## 8. How reliable were the criteria? Three dated lists

The lists of 1998 (van Paradijs, Tables 2 and 3) and 2016 (WATCHDOG; BlackCAT as published) were fixed before later data came in. For each entry: later shown to have a surface (bursts, pulsations); later mass above L_M; later shown not to contain a compact object; still open. Reported per class of evidence, with the number still open beside every rate. "Later shown" needs a paper that was read.
All other reclassifications found are listed, but give no rate, because nobody counted the total. The 126 entries of the Gaia list (26 solid, 29 uncertain, 71 refuted) are reported separately: there the authors rejected their own candidates before announcing them.

## 9. Worked examples, fixed now

- **Galactic centre:** Sgr A*. Mass from the orbit of the star S2, size from its closest approach and from the radio image.
- **Distant galaxy:** M87. Mass from the stars, size from the radio image. NGC 4258 (gas orbits) is mentioned for comparison only.
- **Gravitational-wave event:** GW150914, following arXiv:1608.01940, which argues largely with Newtonian orbits. The waveform analysis of GW250114 belongs to another topic (R11) and is not done here.

For each: mass, size over GM/c^2, what a non-black-hole would have to be, which criterion of section 7 works.

## 10. Conditions, fixed now

**Supports the standard account**, both needed:
- **S1:** at least one of B1 to B5 has the answer "no" to question 1 and is met by **at least 10** objects of the main sample in the Milky Way.
- **S2:** at least **two thirds** of the main sample in the Milky Way are in class 1 or 2 with the limit L_M. Judged with and without the 23 new Gaia objects; if the two answers differ, S2 is undecided.

**Supports the objection**, one is enough:
- **O1:** for every one of B1 to B5, question 1 is answered "yes" or question 2 "no".
- **O2:** more than half of all 127 Milky Way entries (main sample and candidates) are in classes 3 to 5 with the limit L_M, or are above L_T but not above L_M. Reported also for the main sample alone.

S2 and O2 can both be true: they have different denominators, and the paper must say so. S1 and O1 can both be true if a criterion is free of general relativity and its matter model is untested. Then (B) is called "supported without the theory, but model-dependent". Mixed results are reported as mixed.

**Expected, written down so that it cannot be claimed later:** (A) holds firmly for many objects. For (B) the evidence consists of things not seen and depends on models. What counts is the number of objects per criterion.

**What would count as surprising:** fewer than a third of the main sample in class 1 or 2; or a candidate of 1998 or 2016 with a mass from class 1 or 2 later shown to have a surface.

## 11. Fixed for later phases

- Variations of phase 4: all limits of section 6; 90% and 99% instead of 95%; isotropic inclinations; without the new Gaia objects; without the X-ray-selected inclinations; the smaller published K where two exist; burst rates halved and divided by ten.
- Figure: all main-sample objects, f with error and quoted mass, against L_T, L_M, L_N1 and the measured neutron-star masses. Table: criterion by object class with assumptions.
- Evidence tiers (RUBRIC section 2): f is E1 to E2, class 2 is E2, class 3x is E3.
