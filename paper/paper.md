---
title: What identifies a black hole? The deciding observation, object by object
field: astrophysics
further_fields: [gravitation, methodology]
abstract: >
  We sort the catalogued black holes of the Milky Way by the observation that decides
  their status. The sample has 127 entries from four catalogues, 62 of them with a
  published mass or orbit. We recompute the mass functions with their errors and
  compare them with several limits. Heavier than 2.53 solar masses, the heaviest
  reliably weighed neutron star plus its error, are 49 of 62: 42 by the mass function
  alone, 7 with the mass of the star or a measured inclination. In 27 variations of
  data and rules the number lies between 42 and 59. Without the 23 objects of Gaia's
  fourth data release, which were selected for heavy companions, 26 of 39 remain,
  exactly the two thirds we had fixed as a threshold; this is met in only 11 of the
  variations, and one object, GX 339\(-\)4, decides it. The usual limit of about 3
  solar masses follows from general relativity. With Newton's equation it depends on
  the matter and on what is assumed to attract. The cases we computed run from a limit
  of 1.65, which 50 objects exceed, to no limit, which leaves none. Of six kinds of
  argument for a horizon, three apply to these objects. Absence of X-ray bursts: 17 to
  123 bursts are expected from 12 objects, depending on how the rate of neutron stars
  is carried over to heavier bodies (at least 8 in low stress tests), and none was
  seen. Faintness in quiescence: all 13 candidates that can be compared are fainter
  than every neutron star of similar orbital period whose luminosity has been measured.
  Each argument uses general relativity or a model of the gas that has not been tested
  independently on heavy bodies. Of all 127 entries, 78 have no secure mass.
keywords: [black holes, neutron stars, event horizon, mass function, maximum mass, X-ray binaries, X-ray bursts, quiescence, Gaia, general relativity]
licence: CC BY 4.0
language: en
provenance:
  model: Claude Opus 5.6
  tool: Claude Code
  operator: Alexander Unzicker
  method: >
    Objects of four catalogues are sorted by the observation that decides their status:
    mass function alone, with geometry, with a model, no mass. Masses are recomputed with
    errors and compared with limits from observation, from general relativity and from
    Newtonian gravity. Arguments for a horizon are examined for their use of general
    relativity and of untested models of matter. Classes, limits and conditions for a
    verdict were written down (METHOD.md) after the published masses had been seen and
    before anything was computed or counted. Tests added later are marked. Automated
    review by OpenAI GPT-6.3 Astra (Codex) of earlier versions, verdict: reject. The
    paper was amended afterwards; this version has not been reviewed again.
  human_review: false
reproducibility:
  data:
    - url: https://www.astro.puc.cl/BlackCAT/transients.php
      what: BlackCAT, state of 27 December 2026
    - url: https://arxiv.org/abs/2609.14154
      what: CatNoir 1.2.0 (catalogue paper)
    - url: https://arxiv.org/abs/2611.36596
      what: Nambena et al. 2026
    - url: https://arxiv.org/abs/1512.00778
      what: WATCHDOG
    - url: https://arxiv.org/abs/2612.04279
      what: Gaia Data Release 4, black holes in binaries
    - url: https://arxiv.org/abs/2209.06833
      what: Gaia BH1, velocities
    - url: https://arxiv.org/abs/2312.13244
      what: masses of 125 neutron stars
    - url: https://arxiv.org/abs/astro-ph/0509758
      what: burst searches and calculated rates
    - url: https://arxiv.org/abs/0803.0322
      what: quiescent luminosities, 2008
    - url: https://github.com/Calculemus1685/t008-black-hole-criteria/blob/main/paper.json
      what: "the other 2 sources, with addresses, under \"data\""
  code:
    - url: https://github.com/Calculemus1685/t008-black-hole-criteria
      what: the analysis code that produced every number and figure here
  environment: Python 3.12, numpy, scipy, matplotlib, astropy; curl, pdftotext, latexmk; about 2 minutes without downloads
  recompute: >
    The commands of README.md from top to bottom; code/CHECKSUMS.txt pins the version;
    code/check_numbers.py compares every computed number of the text with results/;
    code/make_figures.py and code/make_draft.py rebuild the paper.
ethics: true
---

# In plain words

Catalogues list many black holes in our galaxy. A black hole is defined by its horizon, a boundary from which nothing returns. What is observed is almost always something else: that a dark object is heavy. We asked, for each listed object, which observation decides, and whether that step already uses the theory it is meant to support. Of 62 objects in the Milky Way with a published mass or orbit, 49 are heavier than the heaviest neutron star that has been reliably weighed. For 42 of them the motion of the visible star is enough. This does not depend on Einstein's theory of gravity. The usual next step does: the calculated largest mass of a neutron star, about 3 solar masses, comes from that theory. With Newton's law of gravity the calculation gives anything from below 2 solar masses to no limit at all. Evidence that something is missing where a surface should be exists for 15 of the 62. It does not need Einstein's equations, but it needs assumptions about how gas behaves. For most of the heavy objects nobody has such evidence, because no gas is seen falling on them. That is not an argument against a horizon; it says what has been shown and what has not.

We sort the catalogued black holes of the Milky Way by the observation that decides their status. The sample has 127 entries from four catalogues, 62 of them with a published mass or orbit. We recompute the mass functions with their errors and compare them with several limits. Heavier than 2.53 solar masses, the heaviest reliably weighed neutron star plus its error, are 49 of 62: 42 by the mass function alone, 7 with the mass of the star or a measured inclination. In 27 variations of data and rules the number lies between 42 and 59. Without the 23 objects of Gaia's fourth data release, which were selected for heavy companions, 26 of 39 remain, exactly the two thirds we had fixed as a threshold; this is met in only 11 of the variations, and one object, GX 339\(-\)4, decides it. The usual limit of about 3 solar masses follows from general relativity. With Newton's equation it depends on the matter and on what is assumed to attract. The cases we computed run from a limit of 1.65, which 50 objects exceed, to no limit, which leaves none. Of six kinds of argument for a horizon, three apply to these objects. Absence of X-ray bursts: 17 to 123 bursts are expected from 12 objects, depending on how the rate of neutron stars is carried over to heavier bodies (at least 8 in low stress tests), and none was seen. Faintness in quiescence: all 13 candidates that can be compared are fainter than every neutron star of similar orbital period whose luminosity has been measured. Each argument uses general relativity or a model of the gas that has not been tested independently on heavy bodies. Of all 127 entries, 78 have no secure mass.

# 1. The question

A black hole is a region that light cannot leave. Its boundary, the horizon, cannot be seen directly, not even in principle [1]. That is known and is no finding of this paper. In practice an object enters a catalogue of black holes because of something that can be observed: a mass, an X-ray spectrum, a missing burst, an image. We ask three things about each object. Which observation decides? Does this step use general relativity, the theory whose most striking prediction is at stake? And which objects remain if that theory is not assumed?

Two statements are kept apart throughout.

- [(A)] The object is compact, dark and heavier than any neutron star.
- [(B)] The object has a horizon.

That (B) has not been shown for an object is never used here as an argument against it. Statement (A) has parts that need different evidence. What an orbit can show is weaker: *the object is heavier than the neutron stars that have been weighed*. This is what we count and what we call “heavy”. That it is dark and compact is shown by other means (Section 7), and that no neutron star at all could be so heavy needs a calculated limit (Section 5).

#### What was known.

Sorting by evidence is not new. The WATCHDOG catalogue has three classes, from a measured mass down to weak indications [2]. BlackCAT marks the objects with a mass from the orbit as dynamically confirmed [3]. Van Paradijs separated in 1998 objects with an orbit from objects that only resemble them in X-rays [4]. McClintock and Remillard counted 12 of 18 objects whose mass function alone exceeds 3 solar masses [5]. They also name the condition: they call the objects black holes “assuming that GR is valid in the strong-field limit”. Celotti, Miller and Sciama wrote in 1999 that with Newtonian theory all stellar candidates of the time “could easily be accounted for as neutron stars” [6]. The burst argument has been put in numbers [7, 8] and criticised [1, 9]. For gravitational waves and for the radio images, Doboszewski and Elder have analysed where general relativity enters and when this becomes circular [10]; they do not treat stellar masses from orbits.

#### What this paper adds.

We found no count, object by object, that uses several limits, one of them not taken from general relativity, with present data and errors. We also found no check of old candidate lists against what became of the objects, and no table that sets the assumptions of all horizon arguments side by side. These three are given here. We searched for earlier work twice, last on 30 December 2026.

# 2. Data and rules

#### Sample.

We merged four lists: CatNoir 1.2.0 [11], the list of Nambena et al. [12], BlackCAT in its state of 27 December 2026 [3], and WATCHDOG [2]. They hold 127 objects of the Milky Way and 6 in other galaxies. The *main sample* consists of the 62 Milky Way objects for which a mass or an orbital velocity is published or that a catalogue calls confirmed. The other 65 are called candidates in the catalogues, and nobody claims more. All input values, 430 in number, were taken from the original papers with page numbers, except five that exist only in a catalogue.

Of the main sample, 23 objects were published in December 2026 from Gaia's fourth data release [13]. Their discoverers selected them for heavy companions, with different cuts for three kinds of orbit. Orbits from positions alone had to have a mass function above 2 solar masses. Orbits from velocities had to have a companion of at least 5 solar masses and more than twice the mass of the star. Combined orbits had to have a mass function above 2, and those below 3 were set aside as uncertain. The final list also demands a companion of more than twice the star's mass. None of these cuts is our 95% criterion for a mass above 2.53, so an object could still fail it. None does, but Gaia BH4 and BH13 need the mass of the star. The sample is strongly enriched in heavy objects all the same, so every count is also given without these 23. Not counted, because they are in none of the four lists, are later Gaia papers [14, 15] and an object in \(\omega\) Centauri (Section 8).

#### Mass function.

From the period \(P\), the velocity amplitude \(K\) of the visible star and the eccentricity \(e\) follows

\[ f=\frac{P K^3(1-e^2)^{3/2}}{2\pi G}=\frac{M\sin^3 i}{(1+q)^2}<M , \]

with \(M\) the mass of the dark object, \(i\) the inclination of the orbit (\(90^\circ\) is edge-on) and \(q\) the mass of the star divided by \(M\). The *mass function* \(f\) is a lower limit on \(M\) that needs Kepler's law and nothing else. Gaia measures the size of the orbit on the sky, with semi-major axis \(a_0\), instead of a velocity. Then

\[ f_{\rm a}=\frac{(a_0/\varpi)^3}{P^2}=\frac{M^3}{(M+M_\star)^2}<M , \]

with the parallax \(\varpi\) and the mass \(M_\star\) of the star, in units of astronomical units, years and solar masses. This holds if the companion gives no light. The inclination is measured along with the orbit. Errors are propagated with 200 000 random draws per object. A printed error is drawn as a normal distribution, with two widths if two are printed, a printed range evenly. The quantities of one object are drawn independently; Section 4 tests this for GX 339\(-\)4 and for the Gaia orbits.

#### Classes.

An object is *above* a limit if at least 95% of the draws are. Each object gets the first class that applies:

1. The mass function alone exceeds the limit.
2. The mass exceeds it once the mass of the star is used, or an inclination measured from the light curve, from eclipses or their absence, or on the sky.
3. The mass exceeds it only with a model: a velocity inferred from the width of a hydrogen line or from a line formed in a stellar wind, a mass from the X-ray spectrum, a mass from gravitational lensing, or an inclination taken from a jet or from a dip in a hydrogen line.
4. An orbit is measured, but the mass does not exceed the limit.
5. There is no mass from an orbit that could exceed it.

We call an object *heavy* if it is in class 1 or 2 and say that it has a *secure mass* above the limit. A random orientation is never used to lift an object into class 2.

#### The limit that is not taken from theory.

Our main limit is 2.53 solar masses. It is \(2.35+1.645\times0.11\), from PSR J0952\(-\)0607 [16], the heaviest neutron star whose mass is known to 10% or better without a guess at the orientation of its orbit. Pulsations show that it is a neutron star. Its mass comes from the orbit and a model of the heated companion's light. Exceeding this limit means “heavier than the neutron stars that have been weighed”. It does *not* mean “heavier than a neutron star can be”.

Two pulsars have been quoted with larger masses. PSR J1748\(-\)2021B was given 2.74\(\pm\)0.21 [17], later \(2.548^{+0.047}_{-0.078}\) (in a thesis [18] that we could not open; quoted in [19]). Only the total mass of that binary is measured; the pulsar's share assumes a random orientation of the orbit, the assumption we refuse for black holes. PSR B1957+20 was given 2.40\(\pm\)0.12 [20]; eclipses in gamma rays have since reduced this to 1.81\(\pm\)0.07 [21]. We came across both only in the second search. If one insists on them, the limit becomes 2.60 or 2.63, and the count of heavy objects stays at 49. Only with the first value for J1748\(-\)2021B, which gives a limit of 3.09, does it fall to 44 of 62 and 22 of 39.

#### Fixed in advance.

Classes, limits and the conditions for a verdict (Section 10) were written down before anything was computed or counted. We had seen the published masses by then, so the rules are not blind. The other limits and a few variations were named beforehand as well. Tests and variations added after the first results were known carry a dagger (\(^\dagger\)); they are the majority.

#### How direct the numbers are, and what the labels mean.

Recorded directly are spectra, positions and counts of X-rays. Mass functions, masses of class 2 and luminosities are inferred from them with physics that is not in dispute here. Masses of class 3 from X-ray spectra, the burst rates of heavy bodies and the Newtonian limits exist only within a model. Main statements carry a label. *Demonstrated*: it follows from the listed numbers or sources. *Holds up*: it survived our tests. *Indicated*: the evidence points that way but is not stable or not complete.

#### Checks.

For 29 of the 64 recomputed mass functions a printed value exists, and 28 agree. The exception is HD 130298. Its printed orbit gives 0.394\(\pm\)0.012, while the paper prints 0.3292\(\pm\)0.0073 [22]. We found no explanation; its class does not depend on it. Of 61 recomputed masses, 59 overlap with the published range, and the other two are understood or within chance.

# 3. One object in detail

![Figure 1. Kepler's law alone excludes a light companion in Gaia BH1. Points: the 41 velocities printed in the discovery paper [23], with errors where they are larger than the symbols. Solid: the orbit fitted to them. Dashed: the largest swing a companion of 2.53 solar masses could cause, with the orbit seen edge-on and a star without mass. Dotted: the same with the star's own 0.93 solar masses. The measured swing is larger than either.](figures/velocity.png)

Gaia BH1 shows what the strongest kind of evidence looks like (Figure 1). An ordinary star, slightly lighter than the Sun, moves to and fro every 185 days. Our fit to the printed velocities gives an amplitude of 66.5 km/s and a mass function of 4.04 solar masses; the discovery paper has 4.08\(\pm\)0.08 [23]. Later and more precise velocities give 3.94 [24], the value used below. A companion of 2.53 solar masses could move the star with at most 56.9 km/s, and with the star's own mass included with 46.1 km/s. The spectrum shows no light from the companion.

What has been shown? There is a dark mass of at least 3.9 solar masses. The step uses Kepler's law at a distance of more than a million times the size of the supposed horizon. What has not been shown is that this mass is concentrated in one small body, and that it has a horizon.

# 4. How many objects are heavier than the weighed neutron stars

![Figure 2. For most objects the lower limit from the orbit alone (filled symbols, bars from 5 to 95%) already lies above the heaviest reliably weighed neutron star. Squares: at least 95% of the draws are above 2.53 solar masses; diamonds: not. Open circles: the mass quoted in the literature, one standard deviation or the printed range. Ticks at the top: 74 neutron stars with masses known to 10% (from [25], with the newer value for the heaviest). Where no filled symbol is drawn, the velocity of the star has not been measured. NGC 3201-1 and -2 have only a published minimum mass, which is not drawn.](figures/masses.png)

\setlength{\tabcolsep}{4.5pt}

| limit (solar masses) | GR | 1 | 2 | 3 | 4 | 5 | heavy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **2.53**, heaviest reliably weighed neutron star | no | 42 (21) | 7 (5) | 10 (10) | 2 (2) | 1 (1) | **49** (26) |
| 2.20, from PSR J0740+6620 [26] | no\(^*\) | 43 (21) | 6 (5) | 11 (11) | 2 (2) | 0 (0) | **49** (26) |
| 2.9, general relativity [27] | yes | 37 (16) | 9 (7) | 10 (10) | 5 (5) | 1 (1) | **46** (23) |
| 3.0, usual | yes | 35 (14) | 11 (9) | 8 (8) | 7 (7) | 1 (1) | **46** (23) |
| 3.2, value of 1974 | yes | 34 (13) | 10 (9) | 8 (8) | 9 (8) | 1 (1) | **44** (22) |
| 4.0, the value of 1974 raised by a quarter for fast rotation | yes | 32 (12) | 11 (9) | 6 (6) | 12 (11) | 1 (1) | **43** (21) |
| 1.65, Newton, free neutrons, all energy attracts\(^\dagger\) | no | 45 (23) | 5 (4) | 12 (12) | 0 (0) | 0 (0) | **50** (27) |
| 5.73, Newton, free neutrons, rest mass attracts | no | 17 (8) | 20 (10) | 5 (5) | 18 (14) | 2 (2) | **37** (18) |
| 2.8, the same as 5.73, light can leave the surface\(^\dagger\) | no | 37 (16) | 9 (7) | 10 (10) | 5 (5) | 1 (1) | **46** (23) |
| 6.5, Newton, stiffest matter above twice nuclear density, light can leave\(^\dagger\) | no | 11 (3) | 15 (9) | 5 (5) | 28 (19) | 3 (3) | **26** (12) |
| 8.7, the same above nuclear density\(^\dagger\) | no | 4 (1) | 7 (3) | 2 (2) | 44 (28) | 5 (5) | **11** (4) |
| 40.7 or 57.2, the same without the condition on light | no | 0 (0) | 0 (0) | 0 (0) | 57 (34) | 5 (5) | **0** (0) |
| 5.06, a pair of the heaviest neutron stars\(^\dagger\) | no | 23 (9) | 17 (10) | 5 (5) | 15 (13) | 2 (2) | **40** (19) |
| \(^*\) The measurement uses the delay of light in a weak gravitational field. |  |  |  |  |  |  |  |

**Table 1.** *How many of the 62 Milky Way objects exceed each limit, and in which class. In brackets: without the 23 new Gaia objects (39 objects). “GR”: the limit is derived with general relativity. “Heavy” is class 1 plus class 2.*

**49 of the 62 objects are heavier than every reliably weighed neutron star, 42 of them by the mass function alone** (Table 1, Figure 2; confidence label: *holds up*). Of the 42, 19 rest on velocities and 23 on positions measured by Gaia. In class 2, five objects need the mass of the star and two an inclination. Class 3 holds 10 objects: 6 with a velocity inferred from a line width, 3 with a mass from X-ray spectra and one found by lensing. Table 7 in the appendix lists all objects.

#### How stable is this?

We changed one thing at a time in the data or the rules, mostly after the main result was known (daggers in Table 9). In the 27 variations that keep the limit and all 62 objects, between 42 and 59 are heavy (Table 9). Without any measured inclination 47 remain. With all velocities 10% smaller 45 remain, with all errors doubled 45, and with several unfavourable choices at once 46.

#### Without the new Gaia objects the result is weaker.

Then 26 of 39 are heavy. This is exactly two thirds, the share we had fixed as a “clear majority”. In 27 variations it is reached 11 times. The condition is met by the letter, but not stable (label: *indicated*). One object decides. The companion star of GX 339\(-\)4 moves with 219\(\pm\)3 km/s, which gives a mass function of 1.91; the inclination lies between 37 and 78 degrees [28]. The two ends of this range are not independent of the mass ratio. The upper end comes from the absence of eclipses. The lower end comes from a largest mass of 1.1 solar masses for the companion star [29], taken at the edge of the error of \(q\). With the central value \(q=0.18\) an angle of 37 degrees would give a dark mass of 12.2 and a star of 2.2, twice what is allowed; the central values allow 49 to 76 degrees and at most 6.1 solar masses (Figure 3, right).

The count of 26 rests on a weighting that the data do not supply. Our rule fixed in advance draws the angle evenly between 37 and 78 degrees, and then 99% of the draws exceed 2.53. We therefore also drew velocity, mass ratio and angle together\(^\dagger\) and kept only draws without eclipses and with a companion of at most 1.1 or 1.4 solar masses (the second value from [30]). Whether the angles are spread evenly or the orbits oriented at random, 98 to 99% of the draws exceed 2.53. The object thus passes with any of these weightings. Without a weighting it does not: at the largest angle without eclipses only 0.90 of the draws pass, at 78 degrees 0.89, with a median mass of 2.85. The authors themselves do not exclude a heavy neutron star. So 26 of 39 is the result with a weighting of the angle, and 25 of 39 the cautious one. In the other direction, GRO J0422+32 is not above the limit with the latest inclination, but would be with an older one, which gives 27 of 39.

#### Errors of the Gaia orbits.

We drew parallax and orbit size independently, although their errors are correlated, and the table of the discovery paper does not print the correlations. All correlations from \(-1\) to \(+1\), and parallaxes shifted by up to 0.04 milliarcseconds, leave all 23 new Gaia objects above 2.53.\(^\dagger\) Only BH13 moves between classes 1 and 2; its mass function alone lies at the border (5th percentile 2.52), but not its mass. With all errors doubled BH4 drops out. The discoverers' own errors do include the correlations and 0.007 milliarcseconds for the uncertain zero point of the parallax; by these, the least secure of the 23, BH5, lies 2.1 standard deviations above the limit, where 1.645 are needed.

#### Kinds of objects differ.

Of the 31 X-ray sources in the main sample, 19 are heavy. Of the 20 that BlackCAT calls dynamically confirmed, 18 are. The two exceptions are GRO J0422+32 and XTE J1650\(-\)500.

# 5. Where the limit comes from

![Figure 3. The number of objects above the limit depends on the limit chosen for neutron stars. Left: objects above the limit. A: Newton, free neutrons, all energy attracts. B: heaviest reliably weighed neutron star. C: usual limit from general relativity. D: Newton, free neutrons, rest mass attracts. E: Newton, stiffest matter above nuclear density, and light can still leave the surface. F: stiffest matter above twice nuclear density, without the condition on light. Right: the one object that decides whether two thirds of the 39 pass, GX 339\(-\)4, for central values of velocity and mass ratio. Only in the shaded range (thick line) is the companion star at most 1.1 solar masses and no eclipse expected; the dashed parts are allowed only for other mass ratios.](figures/limit.png)

#### The usual limit uses general relativity.

The number 3 goes back to Rhoades and Ruffini (1974), who found 3.2 solar masses [31]. Their paper is not openly accessible; we read it through Kalogera and Baym [27], who repeated the argument with newer nuclear physics and obtained 2.9, or 2.2 if more is assumed to be known. The argument has two parts. Matter is taken as known up to some density, and above it pressure rises as fast as is possible without sound outrunning light. Then the heaviest star in equilibrium is computed *with the equation of general relativity*. We repeated the calculation and find 3.17 for the density used in 1974. A recent study finds that 4 or more is possible if matter is stiff below nuclear density [32].

So the common step “heavier than 3, therefore a black hole” takes its decisive premise from the theory that also says what a black hole is. This is not an error. It is consistent, and its users say so [5]. But the step cannot be counted as independent support for that theory (label: *demonstrated*).

#### What if the theory is not assumed?

Then there is no single answer. We replaced Einstein's equation of equilibrium by Newton's, \(dp/dr=-Gm\rho/r^2\), and kept the matter. Newton's theory does not say which density \(\rho\) attracts once pressure and motion carry much energy, so we computed both choices: the density of rest mass, and that of all energy divided by \(c^2\). Below the matching density the matter is a cold gas of free neutrons. Above it, in the stiffest case, the pressure rises by \(c^2\) times the rise of the energy density. The matching density is that of nuclei, \(2.7\times10^{14}\) g/cm\(^3\), or twice that. The largest mass is the maximum along a row of stars with rising central pressure. Table 2 gives all cases.

| matter | what attracts | limit | above it | light escapes | above it |
| --- | --- | --- | --- | --- | --- |
| free neutrons | rest mass | 5.73 | 37 (18) | 2.85 | 46 (23) |
| free neutrons | all energy | 1.65 | 50 (27) | 1.65 | 50 (27) |
| stiffest above nuclear density | all energy | 57.2 | 0 (0) | 8.74 | 11 (4) |
| stiffest above nuclear density | rest mass\(^\dagger\) | none | 0 (0) | 8.96 | 11 (4) |
| stiffest above twice nuclear density | all energy | 40.7 | 0 (0) | 6.54 | 26 (12) |
| stiffest above twice nuclear density | rest mass\(^\dagger\) | none | 0 (0) | 6.78 | 22 (11) |

**Table 2.** *Largest mass of a neutron star with Newton's equation, in solar masses, and the number of the 62 objects above it (in brackets: of the 39 without the new Gaia objects). “Light escapes”: largest mass for which \(2GM/(Rc^2)\) at the surface is at most 1.\(^\dagger\)*

- The often quoted value for free neutrons, 5.73, holds if the rest mass attracts [33]. If all energy attracts it is 1.65.
- The stiffest matter reaches 57.2 or 40.7 if all energy attracts. If only the rest mass attracts, heavier stars exist for every pressure, and there is no limit.\(^\dagger\)
- Matter that cannot be compressed has no limit either [34].

Stars of 41 to 57 solar masses in this calculation would be smaller than their own Schwarzschild radius \(2GM/c^2\). An astronomer would object that such a body is not a star in any ordinary sense. This is why we added the demand that light, treated as in Newton's theory, can escape from the surface.

Over all cases computed, the count without general relativity runs from 50 down to 0 (label: *demonstrated* as arithmetic; the cases are model calculations, not statements about real matter). The 50 belong to the limit of 1.65. That one cannot be the limit of real neutron stars, because heavier ones have been weighed. Without it the largest count is 46. With the measured limit of 2.53 it is 49.

So Newton's theory can exclude heavy neutron stars too, once the matter is specified. What needs general relativity is the conventional bound: a limit near 3 that holds for every kind of matter in which sound is not faster than light. In Newton's theory we find no such general bound.

None of this says that Newton's theory is right for such bodies. General relativity is well tested in the Solar System and in binary pulsars, and Celotti et al. point out that pulsars leave little room for alternatives [6]. The calculation only shows how much of the usual limit rests on the theory.

# 6. Evidence for a horizon

\setlength{\tabcolsep}{4pt}

| argument | what is recorded | where general relativity enters | what is assumed about matter | stars (of 62) | Sgr A* | M87 | GW\(^\mathrm{d}\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| *Heavier than a limit for neutron stars (part of statement A)* |  |  |  |  |  |  |  |
| mass above a limit [35] | velocity and period of a star | in the limit of 3; not in the limit of 2.53 | with 3: pressure rises at most with the speed of light | 49 (2.53) 46 (3.0) | yes | yes | yes\(^\mathrm{a}\) |
| X-ray spectrum like that of known candidates [36] | X-ray colours | none | analogy; Cir X-1, one of the first examples, is a neutron star | not a mass | – | – | – |
| *Statement B, from something that is not seen* |  |  |  |  |  |  |  |
| no X-ray bursts [37, 1] | X-ray counts over time | not in the count of bursts; in the calculated rate | ordinary gas collects and burns as on a neutron star | 1 to 8\(^\mathrm{b}\) | – | – | – |
| faint in quiescence [38, 39, 40] | lowest X-ray luminosity | none | equal inflow of gas at equal period | 10 (13)\(^\mathrm{c}\) | – | – | – |
| no layer where gas lands [41] | X-ray spectrum | size of the energy released | a dense hot layer forms on any surface | 5 | – | – | – |
| no warm surface [42, 43] | infrared brightness | hardly | steady inflow; surface shines like a black body | – | yes | yes | – |
| *Statement B, from a signal that is measured and compared with a calculation* |  |  |  |  |  |  |  |
| ring with a dark centre in an image [44, 45] | radio waves at many telescopes | size of the shadow, comparison images | hot gas around the centre | – | yes | yes | – |
| damped oscillation [46, 47] | stretching of a detector | entirely | none | – | – | – | yes |

\vspace{0.4em}\raggedright
\(^\mathrm{a}\) The masses follow from the radiation formula of general relativity. \(^\mathrm{b}\) 1 if at least 3 bursts must be expected with each of the seven main rates of Table 4, 8 with the rates of neutron stars. \(^\mathrm{c}\) Fainter than every *measured* neutron star of similar period: 10 in the compilation of 2008; 13 with that of 2014. \(^\mathrm{d}\) GW150914.
**Table 3.** *What each kind of argument records, what it assumes, and which objects it covers. “Stars” counts objects of the main sample. A dash means that the method does not apply or has not been applied. Sources: earliest open paper read that states the argument, and a critic where there is one.*

A mass above a limit says nothing about a horizon. Table 3 collects the arguments that do. They come in two forms. Four say: if there were a surface, something should be seen, and it is not. The other two rest on a signal that was measured, a ring or a damped oscillation, and compare it with a calculation for a black hole. The first form is the only one that exists for the stars of our sample.

## 6.1. No bursts

Gas that falls on a neutron star collects there and explodes from time to time. These X-ray bursts are the clearest sign of a surface. From the candidates we examined none has been reported. How many should have been seen? We took the 12 candidates for which a search with a known observing time has been published [8, 7] and their daily brightness from the all-sky monitor of the RXTE satellite. We multiplied the time spent at each luminosity by the burst rate at that luminosity. Table 8 in the appendix gives the numbers for each object and how brightness was assigned to observing time.

| burst rate used | expected | objects with 3 |
| --- | --- | --- |
| neutron stars known to burst [48] | 123 | 8 |
| neutron stars chosen without regard to bursts [7] | 113 | 8 |
| the first, reduced for the larger body by 1.4 solar masses over its mass\(^\dagger\) | 19 | 2 |
| the second, reduced in the same way\(^\dagger\) | 17 | 1 |
| calculated for 8 solar masses, surface at 9/8 Schwarzschild radii [8]\(^\dagger\) | 108 | 6 |
| the same, surface at 2 Schwarzschild radii\(^\dagger\) | 95 | 4 |
| the same, surface at 3 Schwarzschild radii\(^\dagger\) | 33 | 4 |
| the last one, and all luminosities only half as large\(^\dagger\) | 8 | 1 |
| the first, halved | 61 | 6 |
| the second, halved | 57 | 5 |
| the first, divided by ten | 12 | 0 |
| the second, divided by ten | 11 | 1 |

**Table 4.** *Bursts expected from the 12 candidates if they had surfaces; none was seen. “Objects with 3”: single objects with at least 3 expected. If the expected number is taken as exact, silence then has a chance below 5%. Upper part: main rates. Lower part: stress tests, rates made low on purpose.*

The answer depends on the rate (Table 4). With rates measured on neutron stars, about 113 to 123 bursts are expected. But a body of ten solar masses is larger than a neutron star. If its radius grows with its mass, the same fraction of the largest possible luminosity spreads less gas on each square metre, and bursts become rarer. With this correction\(^\dagger\) 17 to 19 remain. The one published calculation for a heavy body, 8 solar masses with a surface at 9/8 to 3 Schwarzschild radii [8], gives 33 to 108 with our observing times.\(^\dagger\) We read its curves from the published figure and recover the authors' own numbers to within 15%.

**For the group, silence is significant with every rate, provided the objects differ independently of each other. For single objects it is not** (label: *holds up*). Taken at face value, only GRS 1915+105 should have shown 3 bursts with all seven main rates; its lowest value is 3.6. In the stress tests even this fails: with a tenth of the first rate 2.6 are expected, and no object reaches 3 in every row of the table. For Cyg X-1, the best-known candidate, the calculation for heavy bodies expects none, because the object is too faint for its mass.

How good is such an estimate? We applied it to 13 neutron stars. It expects 484 or 228 bursts, and 606 were seen. Single objects scatter by a factor of 6.6. One of them, 4U 0614+09, showed no burst at all in the catalogue used, although 34 to 122 are expected, and it certainly has a surface. We therefore let every candidate have its own random factor and let one in 13 be silent for unknown reasons.\(^\dagger\) The factor is log-normal, with the mean and the scatter found for the 13 neutron stars, each counted once. The chance that all 12 are silent is then between \(2\times10^{-8}\) and \(5\times10^{-4}\) for the main rates, and at most \(1.2\times10^{-2}\) in the stress tests. For one object the picture is different: if 3 bursts are expected, silence has a chance of 0.32, not 0.05, and even with the largest number expected of any object it is still 0.10. Silence can never prove a missing surface for a single object as long as one neutron star in 13 is silent as well. The numbers in the last column of Table 4 therefore only say where a search was long enough. A cause common to all of them cannot be excluded by counting. Yuan, Narayan and Rees name one, burning in many small spots, and think it unlikely [49]. Mitra suggests strong magnetic fields [9]. The assumption in every case is that ordinary gas reaches the surface and burns there as on a neutron star.

## 6.2. Faintness in quiescence

![Figure 4. Between outbursts, black-hole candidates are fainter than the measured neutron stars of similar orbital period. Points read from the figures of two published compilations [50, 51]. Open symbols with arrows are upper limits; the neutron star marked “only a limit” leaves 8 comparisons of 2008 open and is measured in 2014. Bars in the right panel: range of distances for Swift J1357.2\(-\)0933 (0.5 to 6.3 kpc, with its uncertain period) and MAXI J1659\(-\)152 (4.5 to 8.5 kpc). The faint neutron star at the lower left of the right panel is 1H 1905+000; its period is not known and was believed to be very short.](figures/quiescence.png)

Many X-ray binaries are bright for weeks and faint for years. In the faint state, called quiescence, little gas arrives. If it lands on a surface, its energy must come out there. If it passes a horizon, the energy is lost to us. One therefore compares objects at similar orbital period, where the inflow should be similar.

For a neutron star with only an upper limit, the comparison is open: it may be fainter than the limit, and then fainter than the candidate. An upper limit for a candidate does no harm. We therefore count only comparisons with neutron stars whose luminosity was measured, and list the open ones.

In a compilation of 2008 [50], 10 candidates have a measured neutron star with a period within a factor of 2, and all 10 are fainter than each of these (Figure 4). For 8 of them one comparison is open, always with the same neutron star at 7.1 hours; only 4U 1543\(-\)475 and XTE J1550\(-\)564 have none open. A compilation of 2014\(^\dagger\) [51] closes the gap. It shows a measured value at this period, and none of its upper limits lies within a factor of 2 of a candidate's period. All 11 candidates that can be compared are fainter in all 55 comparisons, also at the largest distances considered possible for the two most uncertain ones, Swift J1357.2\(-\)0933 and MAXI J1659\(-\)152, and with 2.5 to 3.1 hours for the uncertain period of the first. The two candidates that appear only in 2008, XTE J1650\(-\)500 and XTE J1550\(-\)564, are also fainter than the neutron stars measured in 2014.

The neutron star at 7.1 hours is, by its period, MXB 1659\(-\)29. It was detected in each of seven observations while it cooled [52]. The lowest printed flux corresponds to about \(8\times10^{31}\) erg/s between 0.5 and 10 keV at 10 kpc, the lower end of the distance estimates; the brightest of the 8 candidates has \(3\times10^{31}\).

**Taken together, 13 of 13 candidates are fainter than every neutron star of similar period whose luminosity has been measured** (label: *holds up*). For periods between 2 and 20 hours the medians differ by a factor of 70. Of the 13, 9 have a secure mass above 2.53. If every luminosity had an independent error of a factor of 2, as distances may cause,\(^\dagger\) about 12.0 of 13 would be expected to pass, and at least 10 in 95% of cases.

Three reservations belong to this. First, equal inflow at equal period is a model of how binaries evolve, not a measurement. An error of a factor of ten for all candidates\(^\dagger\) would leave 7 of 13 fainter. Second, the comparison at equal period is essential. The neutron star 1H 1905+000 is as faint as the faintest measured candidates, and if periods are ignored no candidate can be shown to be fainter than every neutron star. Third, the comparison uses X-rays only. Campana and Stella added the visible and ultraviolet light that does not come from the companion star; the contrast between outburst and quiescence is then the same for both kinds of object [40]. Whether that light comes from the inner flow or from the outer disc is open.

## 6.3. How many objects have any such evidence

Counting bursts (with the rates of neutron stars), faintness and spectrum, 15 of the 62 objects have at least one piece of evidence for a missing surface; 6 have two or more. With the second compilation\(^\dagger\) it is 18, and all of these keep their evidence if every open comparison is discarded. With the compilation of 2008 alone, and without its open comparisons,\(^\dagger\) only 9 remain. If bursts must be expected with every main rate\(^\dagger\) it is 14. Of the 49 heavy objects, 37 have none (36 with the second compilation), among them all 26 Gaia objects. For most of these no gas is seen falling in, so nothing could be missing.

**Every argument in the lower part of Table 3 uses general relativity or a model of the gas that has not been tested independently on heavy bodies** (label: *demonstrated*, for the arguments listed). An independent test would need a body of ten solar masses that is known to have a surface. None is known.

\FloatBarrier

# 7. What orbits do not show

#### Smallness.

Orbits prove mass, not compactness. In 30 X-ray binaries the star comes no closer to the dark object than 92 000 times \(GM/c^2\) (this length is half the Schwarzschild radius); in the 31 systems without X-rays it is 790 000 or more. That the object is small follows from other facts: from rapid X-ray variability, and from the absence of light that an ordinary star of that mass would give. In four X-ray binaries the fastest regular flicker corresponds to a circular orbit at 5 to 6.5 \(GM/c^2\) (frequencies from [53]). This bounds the size only if the flicker is an orbit.

#### One body or two.

A dark companion without X-rays could be a close pair. The limit for two of the heaviest neutron stars is 5.06 solar masses. If it is applied to the objects without X-rays,\(^\dagger\) four drop out (G3425, Gaia BH4, Gaia BH13 and NGC 3201-1), and 45 of 62 remain. The discoverers of such objects discuss this possibility [54, 13].

#### The right line.

A mass function is only as good as the velocity. MWC 656 had a published mass of 3.8 to 6.9 solar masses until it turned out that the line used came from the disc of the visible star; the companion is probably a hot subdwarf [55]. For IC 10 X-1, in another galaxy, the line does not follow the star, and its mass is unknown [56]; CatNoir still lists it with 23.1.

# 8. Entries without a mass, and what became of old lists

**Of all 127 entries, 78 (61%) have no secure mass above 2.53** (label: *demonstrated*): the 65 candidates and 13 objects of the main sample. This does not contradict Section 4, where the share is taken of the objects with a published mass or orbit. The figure needs care. The catalogues call these entries candidates. Without the 26 weakest entries of WATCHDOG\(^\dagger\) it is 52 of 101 (51%). If in addition every mass from line widths, spectra and lensing is accepted, it is 42%, and the majority disappears.

\setlength{\tabcolsep}{4pt}

| list | entries | secure | model | orbit, | surface | no black | open or |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  | mass | only | below limit |  | hole | disputed |
| 1998, with orbit | 10 | 9 | 0 | 1 | 0 | 0 | 0 |
| 1998, X-rays only | 18 | 5 | 3 | 0 | 1 | 0 | 9 |
| WATCHDOG 2016, class A (mass) | 21 | 18 | 1 | 2 | 0 | 0 | 0 |
| WATCHDOG 2016, class B (X-rays) | 30 | 1 | 5 | 0 | 0 | 1 | 23 |
| WATCHDOG 2016, class C (weak) | 26 | 0 | 0 | 0 | 2 | 0 | 24 |
| BlackCAT 2016, dynamical | 17 | 15 | 0 | 2 | 0 | 0 | 0 |
| BlackCAT 2016, candidates | 42 | 1 | 6 | 0 | 0 | 0 | 35 |

**Table 5.** *What became of the entries of dated lists by December 2026 (numbers of entries). “Secure”: class 1 or 2 with the limit 2.53. “Surface”: bursts or pulsations found. No rate of failure can be derived, because too few entries are decided and those with a mass are not a random choice.*

How reliable was the resemblance in X-rays? Table 5 follows the lists of 1998 [4] and 2016 [2, 3]. **No entry with a secure mass was later found to have a surface** (label: *indicated*: only papers we read count). Of the 18 objects listed in 1998 for their X-rays only, 5 now have a secure mass, one is a neutron star, and 12 are undecided. The neutron star, GS 1826\(-\)238, was already flagged as a burster in a footnote of that list. Outside these lists there are more cases. Cir X-1, one of the first examples of the “soft spectrum” criterion, showed bursts [57]. Swift J1858.6\(-\)0814 showed bursts after its spectrum had been fitted as that of a black hole [58, 59]. The Gaia team examined 126 candidates and rejected 72 itself before publication [13]: 65 orbits from positions (60 unreliable, 5 refuted), 5 from velocities and 2 combined ones. Another 28 it calls uncertain.

A new object in \(\omega\) Centauri shows the reverse. Its dark companion was first taken for a neutron star of about 1.4 solar masses; a longer series of positions now gives \(4.46^{+1.22}_{-1.01}\) [60]. It is in none of our four lists and is not counted.

\FloatBarrier

# 9. Three other kinds of object

#### The centre of the Milky Way.

Stars move around a dark mass of 4.30 million solar masses [61]. This uses Kepler's law, with small corrections. One of them, S2, comes within 120 astronomical units, or 2819 \(GM/c^2\). A swarm of neutron stars inside that distance would disperse within about a million years (after [62]). The radio image [63] shows a ring with a radius of 5.0 \(GM/c^2\); a swarm that small would last years. So the object is a single body, or something unknown. For the horizon, the argument is that a warm surface fed by the inflowing gas would shine nearly 100 times brighter in the infrared than observed [63]. This hardly uses general relativity. It assumes that gas falls in steadily and that the surface has come into balance with it. The same authors leave a gap: a surface extremely close to the horizon is not excluded.

#### M87.

The mass at the centre of this galaxy was in dispute: 6.6 billion solar masses from stars [64], 3.5 billion from gas [65]. The stars were resolved only to 22 000 \(GM/c^2\), where a swarm of dark bodies would survive for longer than the age of the universe. The radio ring changed this. Its diameter is 11.5\(\pm\)1.1 \(GM/c^2\) with the mass from stars and 21.8\(\pm\)5.8 with the mass from gas. General relativity predicts 10.4 for a black hole without rotation. The ring therefore agrees with the stars. This is a test the theory could have failed; the comparison uses the theory's prediction for the size, as a test must.

#### GW150914.

The frequency of the first gravitational-wave signal rose to 150 Hz at its largest amplitude [66]. If the source was a binary in a Kepler orbit whose two parts were equal, each had about 35 solar masses, and they were 345 km apart, 1.70 times the sum of their Schwarzschild radii. Two neutron stars at our limit have together 5.1 solar masses. The smallness thus follows from Kepler's law. The masses do not: they come from the rate at which the frequency rose, through the radiation formula of general relativity. The damped oscillation at the end is computed entirely from that theory, and an object with a ring of trapped light but no horizon would at first sound the same [47].

#### What such an object would have to be if it had no horizon.

One body, a few \(GM/c^2\) across, dark, and with a surface either so close to the place of the horizon that its light is lost, or made of something that does not radiate. The observations discussed here do not exclude this. They are also no evidence for it.

# 10. Verdict by the rules fixed in advance

| condition | outcome |
| --- | --- |
| *In favour of the standard account (both needed)* |  |
| At least one argument for a horizon works without general relativity and applies to at least 10 objects. | Met, by faintness in quiescence, but only through the compilation added later:\(^\dagger\) 11 objects, none with an open comparison, 8 of them with a secure mass. In the compilation of 2008, 10 are fainter than every measured neutron star, but only 2 have no open comparison. |
| At least two thirds of the main sample have a secure mass above 2.53, with and without the new Gaia objects. | Met by the letter, not stable: 49 of 62, but exactly 26 of 39, and 25 of 39 if no weighting is accepted for the inclination of GX 339\(-\)4. |
| *In favour of the objection (one is enough)* |  |
| Every argument for a horizon uses general relativity or a model of matter not tested independently. | Met. |
| More than half of all catalogue entries have no secure mass. | Met: 78 of 127. Not with the most generous choice of entries and masses (42%). |

**Table 6.** *The four conditions written down before the count, and their outcome.*

Both sides are met by the letter (Table 6), so the formal result is mixed (label: *indicated*, because the first two conditions hang on choices made along the way). This is less odd than it sounds, because the conditions concern different things. For most of the well-studied objects one part of statement (A) is secure: they are heavier than the neutron stars we have weighed. That measurement is inferred with undisputed physics. Statement (B) is supported without the theory, but through models of gas.

# 11. What this does not show

- It does not show that any listed object is not a black hole. Missing evidence for a horizon is not evidence against one.
- It does not show that no neutron star can be heavier than 2.53 solar masses. A heavier one would shift the counts (Figure 3). Two thirds of all 62 objects pass for any limit up to 4.4, two thirds of the 39 up to 2.63.
- Published velocities are taken as those of the star. That was checked by their authors, not by us.
- It does not give the inclination of GX 339\(-\)4 a measured distribution. The share of draws above the limit depends on the weighting we chose.
- The burst estimate takes every burst during an observation as detected and the luminosity of a whole day as constant.
- The quiescent luminosities were read from figures. We found no newer compilation than that of 2014 and did not make one.
- The largest list of X-ray bursts, MINBAR [67], could not be downloaded; an older catalogue [48] and the printed rates were used. For two candidates observed later, Swift J1753.5\(-\)0127 and MAXI J1659\(-\)152, we found no published search for bursts and did not count them.
- Most conditions sit on numbers we chose, such as two thirds or ten objects. The tables allow a reader to choose others.

# 12. Discussion

The meaning of the word has shifted. In 1986 A0620\(-\)00 was put forward because its mass function, 3.18\(\pm\)0.16, exceeded 3 [35]. With today's velocity it is 2.76, below 3; with an inclination its mass is 6.61, far above. The object lost its original proof and gained a better one. Meanwhile “dynamically confirmed black hole” came to stand for “mass above 3”. That is a convenient shorthand, as long as one remembers that two steps are contained in it: a measured mass, and a limit computed with the theory.

What could make the case for a horizon stronger without the theory? For bursts, longer observations of single objects at the luminosities where bursts are expected. For quiescence, a compilation with present data, with all wavelengths and with the inflow measured rather than inferred from the period. For the mass, nothing is needed for most objects, but GX 339\(-\)4 and GRO J0422+32 need a better inclination.

# 13. Conclusion

Of 62 catalogued black holes in the Milky Way with a published mass or orbit, 49 are heavier than every reliably weighed neutron star, and for 42 Kepler's law alone shows it. That conclusion does not use general relativity. The conventional bound near 3 solar masses, which is to rule out heavier neutron stars of any matter, does. Without the theory the count depends on what is assumed about matter, light and what attracts, and runs from 0 to 50 in the cases we computed. For a horizon there is evidence in 15 objects. It consists mostly of things not seen, and it rests on models of gas rather than on Einstein's equations. The missing X-ray bursts are significant for the group, but not for most single objects. The remaining heavy objects are dark masses whose nature is inferred by analogy.

# Appendix A. All objects of the main sample

{
\setlength{\tabcolsep}{4pt}

| object | class | \(f\) | \(M\) | 3.0 | 5.73 | evidence | sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| object | class | \(f\) | \(M\) | 3.0 | 5.73 | evidence | sources |
| *X-ray sources and other objects of the Milky Way* |  |  |  |  |  |  |  |
| 3A 1524\(-\)617 | 3K | – | 6.81 [4.46, 11.9] | 3K | 4 | – | [68] |
| 4U 1543\(-\)475 | 2i | 0.22 [0.19, 0.26] | 8.17 [6.53, 10.3] | 2i | 4 | Q\(_{12}\) | [69, 70] |
| A0620\(-\)00 | 1 | 2.76 [2.75, 2.78] | 6.61 [6.36, 6.88] | 2q | 2i | Q\(_{12}\) | [71, 72] |
| Cyg X-1 | 2q | 0.25 [0.24, 0.25] | 21.2 [18.9, 23.5] | 2q | 2q | B S | [73, 74, 75] |
| G3425 | 2q | 1.09 [1.07, 1.11] | 3.59 [3.10, 4.28] | 4 | 4 | – | [54] |
| GRO J0422+32 | 4 | 1.19 [0.96, 1.45] | 2.61 [2.16, 3.18] | 4 | 4 | Q\(_{12}\) | [76, 77, 78] |
| GRO J1655\(-\)40 | 1 | 3.14 [3.08, 3.19] | 6.86 [6.37, 7.37] | 1 | 2i | B S | [79, 80] |
| GRS 1009\(-\)45 | 1 | 3.17 [2.98, 3.37] | 4.30 [4.11, 4.49] | 2q | 4 | Q\(_{12}\) | [81] |
| GRS 1716\(-\)249 | 3K | – | 6.30 [4.04, 11.7] | 3K | 4 | – | [82] |
| GRS 1915+105 | 1 | 7.02 [6.74, 7.30] | 11.7 [10.2, 13.9] | 1 | 1 | B | [83, 84] |
| GS 1124\(-\)684 | 1 | 3.02 [2.92, 3.12] | 11.0 [9.77, 12.8] | 2q | 2i | Q\(_{12}\) | [85, 86] |
| GS 1354\(-\)64 | 1 | 5.74 [5.26, 6.25] | 7.93 [7.44, 8.44] | 1 | 2q | – | [87] |
| GS 2000+251 | 1 | 5.01 [4.77, 5.25] | 8.14 [6.50, 11.4] | 1 | 2i | Q\(_{12}\) | [88] |
| GX 339\(-\)4 | 2i | 1.91 [1.79, 2.05] | 4.45 [3.13, 8.15] | 4 | 4 | B S | [28] |
| H 1705\(-\)250 | 1 | 4.65 [4.33, 4.97] | 5.61 [5.03, 6.54] | 1 | 4 | Q\(_{2}\) | [89, 90, 91] |
| H 1743\(-\)322 | 3x | – | *\(11.21^{+1.65}_{-1.96}\)* | 3x | 3x | B | [92] |
| HD 130298 | 2q | 0.39 [0.38, 0.41] | 9.49 [7.75, 13.4] | 2q | 2q | – | [22] |
| MAXI J0637\(-\)430 | 5 | – | *\(5.1\pm1.6\)* | 5 | 5 | – | [93] |
| MAXI J1305\(-\)704 | 1 | 6.94 [6.45, 7.46] | 9.02 [8.13, 10.6] | 1 | 1 | – | [94] |
| MAXI J1535\(-\)571 | 3x | – | *\(8.9\pm1.0\)* | 3x | 3x | – | [95] |
| MAXI J1659\(-\)152 | 3K | – | 5.35 [3.81, 7.27] | 4 | 4 | Q\(_{2}\) | [96] |
| MAXI J1803\(-\)298 | 3K | – | 4.97 [3.18, 7.42] | 4 | 4 | – | [97] |
| MAXI J1813\(-\)095 | 3x | – | *\(7.4\pm1.5\)* | 3x | 5 | – | [98] |
| MAXI J1820+070 | 1 | 5.18 [4.94, 5.42] | 6.77 [6.29, 7.42] | 1 | 2i | – | [99, 100] |
| NGC 3201-1 | 1 | 3.25 [2.79, 3.77] | *\(\ge\) \(4.53\pm0.21\)* | 2q | 4 | – | [101] |
| NGC 3201-2 | 1 | 6.56 [5.77, 7.42] | *\(\ge\) \(7.68\pm0.50\)* | 1 | 1 | – | [101] |
| OGLE-2011-BLG-0462 | 3L | – | *\(7.15\pm0.83\)* | 3L | 3L | – | [102] |
| Swift J1357.2\(-\)0933 | 3K | – | 11.8 [9.90, 14.0] | 3K | 3K | Q\(_{2}\) | [76, 103] |
| Swift J1727.8\(-\)1613 | 1 | 2.77 [2.63, 2.91] | 3.11 [3.02, 3.21] | 4 | 4 | – | [104] |
| Swift J1753.5\(-\)0127 | 3K | – | 8.67 [7.52, 9.98] | 3K | 3K | – | [105] |
| V404 Cyg | 1 | 6.07 [6.00, 6.14] | 8.81 [8.32, 9.10] | 1 | 1 | – | [106, 107] |
| V4641 Sgr | 1 | 2.74 [2.55, 2.94] | 6.76 [6.15, 7.51] | 2q | 2i | – | [108, 109] |
| XTE J1118+480 | 1 | 6.30 [6.19, 6.42] | 7.50 [6.97, 8.30] | 1 | 1 | Q\(_{12}\) | [71] |
| XTE J1550\(-\)564 | 1 | 7.65 [7.04, 8.29] | 9.12 [8.53, 9.82] | 1 | 1 | B Q\(_{1}\) S | [110] |
| XTE J1650\(-\)500 | 4 | 2.73 [1.90, 3.77] | 2.73 [2.21, 3.34] | 4 | 4 | B Q\(_{1}\) | [111] |
| XTE J1859+226 | 1 | 4.76 [2.65, 7.75] | 7.11 [5.00, 9.80] | 2q | 4 | B Q\(_{12}\) S | [112] |
| *Gaia objects* |  |  |  |  |  |  |  |
| Gaia BH1 | 1 | 3.9358 [3.9355, 3.9362] | 9.28 [9.18, 9.38] | 1 | 2i | – | [24] |
| Gaia BH2 | 1 | 6.72 [5.89, 7.54]\(^\mathrm{a}\) | 8.93 [8.59, 9.27] | 1 | 1 | – | [113, 114] |
| Gaia BH3 | 1 | 31.2 [27.5, 35.4]\(^\mathrm{a}\) | 32.7 [30.4, 35.2] | 1 | 1 | – | [115] |
| Gaia BH4 | 2q | 5.81 [1.62, 14.2]\(^\mathrm{a}\) | 7.63 [4.47, 12.2] | 2q | 4 | – | [13] C |
| Gaia BH5 | 1 | 11.5 [4.74, 25.5]\(^\mathrm{a}\) | 12.8 [8.11, 20.1] | 1 | 2q | – | [13] |
| Gaia BH6 | 1 | 9.08 [4.55, 16.9]\(^\mathrm{a}\) | 9.92 [6.85, 14.1] | 1 | 4 | – | [13] |
| Gaia BH7 | 1 | 12.3 [9.89, 15.6]\(^\mathrm{a}\) | 14.3 [12.7, 16.2] | 1 | 1 | – | [13] |
| Gaia BH8 | 1 | 8.79 [7.72, 10.0]\(^\mathrm{a}\) | 11.0 [10.3, 11.8] | 1 | 1 | – | [13] |
| Gaia BH9 | 1 | 8.61 [5.23, 15.3]\(^\mathrm{a}\) | 10.2 [7.89, 13.8] | 1 | 2q | – | [13] |
| Gaia BH10 | 1 | 8.09 [5.60, 12.0]\(^\mathrm{a}\) | 8.93 [7.27, 11.1] | 1 | 2q | – | [13] |
| Gaia BH11 | 1 | 6.27 [4.81, 8.09]\(^\mathrm{a}\) | 7.88 [6.93, 8.97] | 1 | 2q | – | [13] |
| Gaia BH12 | 1 | 8.15 [8.03, 8.28]\(^\mathrm{a}\) | 10.1 [9.96, 10.3] | 1 | 1 | – | [13] C |
| Gaia BH13 | 2q | 3.94 [2.52, 6.55]\(^\mathrm{a}\) | 6.03 [4.95, 7.52] | 2q | 4 | – | [13] |
| Gaia BH14 | 1 | 6.67 [5.62, 7.99]\(^\mathrm{a}\) | 9.76 [9.02, 10.6] | 1 | 2q | – | [13] |
| Gaia BH15 | 1 | 37.6 [29.4, 48.5]\(^\mathrm{a}\) | 39.2 [34.0, 45.4] | 1 | 1 | – | [13] C |
| Gaia BH16 | 1 | 6.04 [4.75, 7.57]\(^\mathrm{a}\) | 7.58 [6.74, 8.50] | 1 | 2q | – | [13] |
| Gaia BH17 | 1 | 6.21 [5.37, 7.14]\(^\mathrm{a}\) | 9.50 [8.91, 10.1] | 1 | 2q | – | [13] C |
| Gaia BH18 | 1 | 15.4 [14.2, 16.7]\(^\mathrm{a}\) | 17.2 [16.5, 18.0] | 1 | 1 | – | [13] |
| Gaia BH19 | 1 | 5.59 [4.62, 6.83]\(^\mathrm{a}\) | 7.07 [6.43, 7.80] | 1 | 2q | – | [13] |
| Gaia BH20 | 1 | 6.58 [5.45, 7.97]\(^\mathrm{a}\) | 7.84 [7.12, 8.67] | 1 | 2q | – | [13] |
| Gaia BH21 | 1 | 9.54 [8.37, 10.9]\(^\mathrm{a}\) | 10.2 [9.50, 11.0] | 1 | 1 | – | [13] |
| Gaia BH22 | 1 | 10.5 [7.61, 14.0]\(^\mathrm{a}\) | 12.1 [10.3, 14.2] | 1 | 1 | – | [13] |
| Gaia BH23 | 1 | 6.08 [3.81, 9.71]\(^\mathrm{a}\) | 7.50 [5.96, 9.52] | 1 | 4 | – | [13] |
| Gaia BH24 | 1 | 7.66 [6.05, 9.79]\(^\mathrm{a}\) | 9.17 [8.11, 10.4] | 1 | 1 | – | [13] |
| Gaia BH25 | 1 | 5.83 [5.03, 6.78]\(^\mathrm{a}\) | 7.50 [6.91, 8.17] | 1 | 2q | – | [13] |
| Gaia BH26 | 1 | 7.17 [7.00, 7.34]\(^\mathrm{a}\) | 8.61 [8.51, 8.72] | 1 | 1 | – | [13] C |
| *Other galaxies* |  |  |  |  |  |  |  |
| IC 10 X-1 | 3K | – | 28.1 [24.4, 31.9] | 3K | 3K | – | [116] |
| LMC X-1 | 2q | 0.15 [0.14, 0.16] | 10.9 [9.99, 11.9] | 2q | 2i | – | [117] |
| LMC X-3 | 2q | 2.47 [1.98, 3.02] | 6.97 [6.29, 7.67] | 2q | 2i | – | [118] |
| M33 X-7 | 2q | 0.46 [0.35, 0.59] | 10.9 [8.78, 14.2] | 2q | 2q | – | [119, 120] |
| NGC 300 X-1 | 3K | – | 19.3 [16.9, 22.1] | 3K | 3K | – | [121, 122] |
| VFTS 243 | 2q | 0.58 [0.54, 0.63] | 8.70 [8.19, 9.21] | 2q | 2q | – | [123] |

**Table 7.** *Mass function \(f\) (median, 5 to 95% in brackets; \(^\mathrm{a}\) from positions) and mass \(M\) (median, 16 to 84%), in solar masses, computed from the printed values; masses with \(\pm\), \(\geq\) or raised and lowered errors are the published ones. Class for the limit 2.53, then for 3.0 and 5.73: 1 mass function alone; 2q mass of the star used; 2i inclination used; 3K velocity from a line width or wind line; 3x X-ray spectrum; 3L lensing; 4 not above the limit; 5 no mass above the limit and no orbit. Evidence for a missing surface: B at least 3 bursts expected with the rates of neutron stars and none seen; Q fainter in quiescence than every measured neutron star of similar period, index 1 in the compilation of 2008, 2 in that of 2014, 12 in both; S spectrum. The 15 objects of the main count carry B, Q\(_1\), Q\(_{12}\) or S; objects with Q\(_2\) alone make it 18. Values marked C stand only in CatNoir [11].*

}

# Appendix B. Expected bursts, object by object

\setlength{\tabcolsep}{4.5pt}

| object | searched | in range | \(M\) | I | II | I\('\) | II\('\) | 9/8 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4U 1543\(-\)475 | 260 | 137 | 9.4 | 2.9 | 2.3 | 0.4 | 0.3 | 1.7 | 1.9 | 0.8 |
| Cyg X-1 | 1748 | 1378 | 21.2 | 27.2 | 23.3 | 1.8 | 1.5 | 0.0 | 0.0 | 0.0 |
| GRO J1655\(-\)40 | 377 | 346 | 5.4 | 7.8 | 5.9 | 2.0 | 1.5 | 8.1 | 2.8 | 0.7 |
| GRS 1915+105 | 2358 | 2300 | 10.1 | 25.9 | 39.0 | 3.6 | 5.4 | 61.1 | 56.6 | 19.6 |
| GS 1354\(-\)64 | 65 | 36 | 7.8 | 0.8 | 0.6 | 0.1 | 0.1 | 0.9 | 0.3 | 0.1 |
| GX 339\(-\)4 | 1061 | 651 | 7.0 | 23.7 | 11.0 | 4.8 | 2.2 | 1.4 | 0.2 | 0.0 |
| H 1743\(-\)322 | 822 | 558 | 8.0 | 9.3 | 9.4 | 1.6 | 1.6 | 13.5 | 11.2 | 3.6 |
| V4641 Sgr | 154 | 17 | 6.4 | 1.0 | 0.3 | 0.2 | 0.1 | 0.1 | 0.1 | 0.0 |
| XTE J1118+480 | 143 | 0 | 7.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| XTE J1550\(-\)564 | 1030 | 741 | 9.1 | 15.2 | 12.5 | 2.3 | 1.9 | 12.6 | 12.1 | 4.1 |
| XTE J1650\(-\)500 | 345 | 203 | 5.5 | 4.8 | 3.4 | 1.2 | 0.9 | 4.8 | 1.9 | 0.4 |
| XTE J1859+226 | 365 | 321 | 7.8 | 4.3 | 5.4 | 0.8 | 1.0 | 4.2 | 7.9 | 3.9 |
| sum | 8728 | 6689 |  | 122.9 | 113.3 | 18.9 | 16.6 | 108.5 | 94.9 | 33.1 |

**Table 8.** *Bursts expected from each candidate if it had a surface; none was seen. “Searched”: observing time of the published search [8, 7], in thousands of seconds. “In range”: the part of it at \(10^{-2.5}\) to 1 times the largest possible (Eddington) luminosity. \(M\): mass used, in solar masses. I: rate of known bursters; II: rate of neutron stars chosen without regard to bursts; I\('\), II\('\): the same times \(1.4/M\);\(^\dagger\) last three columns: calculation for 8 solar masses with a surface at 9/8, 2 or 3 Schwarzschild radii.\(^\dagger\)*

#### How brightness was assigned to observing time.

The published searches print the total time per object, not the time at each luminosity. We took the archive's list of pointed observations up to the end of the search and gave each one the mean rate of its day from the all-sky monitor, or of the day before or after. The rate was turned into a flux with the Crab nebula (75.4 counts/s for \(2.8\times10^{-8}\) erg/cm\(^2\)/s between 2 and 10 keV) and doubled for the light outside this band. Luminosities are given in units of \(1.3\times10^{38}\) erg/s per solar mass. Observations without a monitor value, or with one below three standard deviations, were counted as expecting no burst; this makes the numbers low rather than high. Where the listed time is longer than the searched time, the result was scaled down by the ratio; it was never scaled up. Every burst during an observation is taken as detected. If only a share of them were, all numbers fall by that share. In the published search, the number of neutron-star bursts found did not change when the required length was varied from 3 to 13 seconds [8].

# Appendix C. Variations

| variation | all | without | no secure mass |
| --- | --- | --- | --- |
| main result | 49 | 26 | 78 (61%) |
| 0.9 of the draws above the limit instead of 0.95 | 49 | 26 | 78 (61%) |
| 0.99 of the draws above the limit instead of 0.95 | 46 | 24 | 81 (64%) |
| 0.5 of the draws above the limit instead of 0.95\(^\dagger\) | 50 | 27 | 77 (61%) |
| all inclinations changed by \(-10^\circ\)\(^\dagger\) | 49 | 26 | 78 (61%) |
| all inclinations changed by \(-5^\circ\)\(^\dagger\) | 49 | 26 | 78 (61%) |
| all inclinations changed by \(+5^\circ\)\(^\dagger\) | 49 | 26 | 78 (61%) |
| all inclinations changed by \(+10^\circ\)\(^\dagger\) | 47 | 24 | 80 (63%) |
| errors of inclinations doubled\(^\dagger\) | 49 | 26 | 78 (61%) |
| ranges of inclination at the end that gives the smallest mass\(^\dagger\) | 48 | 25 | 79 (62%) |
| no measured inclination used\(^\dagger\) | 47 | 24 | 80 (63%) |
| inclinations from X-ray eclipses, dips or jets not used | 48 | 25 | 79 (62%) |
| isotropic inclinations instead of measured ones | 48 | 25 | 79 (62%) |
| 4U 1543\(-\)475 at 24 to 36 degrees\(^\dagger\) | 48 | 25 | 79 (62%) |
| GRO J0422+32 at 45 degrees\(^\dagger\) | 50 | 27 | 77 (61%) |
| GX 339\(-\)4 at 78 degrees\(^\dagger\) | 48 | 25 | 79 (62%) |
| smaller published velocity where two exist | 48 | 25 | 79 (62%) |
| all velocities \(\times\) 0.9\(^\dagger\) | 45 | 22 | 82 (65%) |
| all velocities \(\times\) 0.95\(^\dagger\) | 47 | 24 | 80 (63%) |
| all velocities \(\times\) 1.05\(^\dagger\) | 49 | 26 | 78 (61%) |
| errors of velocities doubled\(^\dagger\) | 47 | 24 | 80 (63%) |
| all errors doubled\(^\dagger\) | 45 | 23 | 82 (65%) |
| masses of the visible stars 20 percent smaller\(^\dagger\) | 49 | 26 | 78 (61%) |
| velocities from line widths accepted\(^\dagger\) | 55 | 32 | 72 (57%) |
| all of class 3 accepted\(^\dagger\) | 59 | 36 | 68 (54%) |
| mass from the star's velocity only, without the mass of the star\(^\dagger\) | 46 | 25 | 81 (64%) |
| mass function alone\(^\dagger\) | 42 | 21 | 85 (67%) |
| objects with a velocity from line widths removed\(^\dagger\) | 49 of 56 | 26 of 33 | 72 (60%) |
| objects without any orbit removed\(^\dagger\) | 49 of 57 | 26 of 34 | 73 (60%) |
| only objects BlackCAT calls dynamically confirmed\(^\dagger\) | 18 of 20 | 18 of 20 | 67 (79%) |
| only objects of CatNoir\(^\dagger\) | 47 of 58 | 24 of 35 | 76 (62%) |
| only objects of Nambena et al.\(^\dagger\) | 26 of 34 | 26 of 34 | 73 (74%) |
| only X-ray sources\(^\dagger\) | 19 of 31 | 19 of 31 | 77 (80%) |
| unfavourable together: smaller velocities, 5 percent off all, inclinations \(+5^\circ\), range ends\(^\dagger\) | 46 | 23 | 81 (64%) |
| the same with limit 3.0\(^\dagger\) | 44 | 21 | 83 (65%) |
| limit 2.60, from PSR B1957+20 before its revision\(^\dagger\) | 49 | 26 | 78 (61%) |
| limit 2.63, from PSR J1748\(-\)2021B, later value\(^\dagger\) | 49 | 26 | 78 (61%) |
| limit 3.09, from PSR J1748\(-\)2021B, first value\(^\dagger\) | 44 | 22 | 83 (65%) |

**Table 9.** *Number of heavy objects when one thing is changed. “All”: Milky Way main sample; “without”: without the new Gaia objects. The number of objects is given where it differs from 62 and 39. Results for other limits are in Table 1. Last column: entries without a secure mass above the limit, and their share. The denominator is the number of objects in the second column plus the 65 candidates, so it is 127 unless a smaller choice of objects is given. That is why the 20 objects of BlackCAT, nearly all heavy, still come with 79%.*

# Data and code availability

All code, input values with source and page, results and working documents are in the repository https://github.com/Calculemus1685/t008-black-hole-criteria. The rules written before the analysis are in `METHOD.md`, departures from them in `DISCREPANCIES.md`, choices in `ASSUMPTIONS.md`, objections and answers in `OBJECTIONS.md`, and the commands in `README.md`. Every computed number in the text is compared with the result files by a program. The file `code/CHECKSUMS.txt` pins the version used here: it holds the SHA-256 checksums of all programs, input tables, result files and working documents, and its own checksum is {`eebaf29191dc976b9696f779e695507c`\allowbreak`ac2b9b9c9253601e740f689836b4c3c2`}. The sources were downloaded on 30 December 2026; addresses and checksums are listed in the repository. X-ray brightness: all-sky monitor data of RXTE from the archive HEASARC (NASA). All cited works were read, at least in the passages used, in the version the reference list links, with these exceptions. Not openly accessible and not read: Rhoades and Ruffini 1974 [31]; the discovery papers on Cyg X-1 of 1972 [124, 125]; a later paper on GS 1354\(-\)64 [126]; and the thesis on PSR J1748\(-\)2021B [18]. No main count of ours rests on them; the value of the thesis enters one variation (limit 2.63).
The programs, the analysis and the text were produced with Claude Opus 5.6 in Claude Code; the responsible researcher decides on publication. Software: Python 3.12.13, numpy 2.5.2, scipy 1.18.0, matplotlib 3.11.1.

# Closing note

Results in science are never final. The findings reported here depend on the data,
methods and sources available at the date of this paper. Further investigation,
independent repetition and criticism are welcome.

# References

1. M. A. Abramowicz, W. Kluzniak and J.-P. Lasota, No observational proof of the black-hole event-horizon, Astron.Astrophys. 396 (2002) L31-L34, [doi:10.1051/0004-6361:20021645](https://doi.org/10.1051/0004-6361:20021645), arXiv:astro-ph/0207270.
2. B. E. Tetarenko et al., WATCHDOG: A Comprehensive All-Sky Database of Galactic Black Hole X-ray Binaries (2015), [doi:10.3847/0067-0049/222/2/15](https://doi.org/10.3847/0067-0049/222/2/15), arXiv:1512.00778.
3. J. M. Corral-Santana et al., BlackCAT: A catalogue of stellar-mass black holes in X-ray transients, A&A 587, A61 (2016), [doi:10.1051/0004-6361/201527130](https://doi.org/10.1051/0004-6361/201527130), arXiv:1510.08869.
4. J. van Paradijs, Neutron Stars and Black Holes in X-Ray Binaries (1998), arXiv:astro-ph/9802177.
5. J. E. McClintock and R. A. Remillard, Black Hole Binaries (2003), arXiv:astro-ph/0306213.
6. A. Celotti, J. C. Miller and D. W. Sciama, Astrophysical evidence for the existence of black holes, Class.Quant.Grav.16:A3,1999, [doi:10.1088/0264-9381/16/12A/301](https://doi.org/10.1088/0264-9381/16/12A/301), arXiv:astro-ph/9912186.
7. D. Tournear et al., X-ray Bursts in Neutron Star and Black Hole Binaries from USA and RXTE Data: Detections and Upper Limits, Astrophys.J. 595 (2003) 1058-1065, [doi:10.1086/377431](https://doi.org/10.1086/377431), arXiv:astro-ph/0303480.
8. R. A. Remillard et al., The Rates of type I X-ray Bursts from Transients Observed with RXTE: Evidence for Black Hole Event Horizons, Astrophys.J.646:407-419,2006, [doi:10.1086/504862](https://doi.org/10.1086/504862), arXiv:astro-ph/0509758.
9. A. Mitra, On the non-occurrence of Type I X-ray bursts from the Black Hole Candidates, Adv.Space Res.38:2917-2919,2006, [doi:10.1016/j.asr.2006.02.074](https://doi.org/10.1016/j.asr.2006.02.074), arXiv:astro-ph/0510162.
10. J. Doboszewski and J. Elder, How Theory-laden are Observations of Black Holes? (2025), arXiv:2502.10541.
11. L. S. Rocha et al., The Galactic Black Hole mass distribution (2026), arXiv:2609.14154.
12. A. S. Nambena et al., Revisiting the electromagnetic perspective on the black hole mass distribution (2026), arXiv:2611.36596.
13. Gaia Collaboration et al., Gaia Data Release 4: Dormant black holes discovered in binaries (2026), arXiv:2612.04279.
14. W. Tenachi et al., Gaia's Eleven: A 1.31-Day Black Hole Binary and Ten Further Dormant Black Holes discovered through Joint Astrometric and Spectroscopic Modeling of Gaia DR4 (2026), arXiv:2612.33435.
15. K. El-Badry et al., Twelve long-period black hole binaries from Gaia DR4 and archival astrometry (2026), arXiv:2612.41239.
16. R. W. Romani et al., PSR J0952-0607: Tightening a Record-High Neutron Star Mass (2025), arXiv:2512.05099.
17. P. C. C. Freire et al., Eight New Millisecond Pulsars in NGC 6440 and NGC 6441 (2007), [doi:10.1086/526338](https://doi.org/10.1086/526338), arXiv:0711.0925.
18. N. Clifford and S. Ransom, Long-term timing of pulsars in NGC 6440: an updated mass limit of millisecond pulsar J1748\(-\)2021B, Bachelor thesis, University of Virginia, Department of Astronomy (2019). [not openly accessible, not read]
19. J.-L. Jiang et al., PSR J0030+0451, GW170817 and the nuclear data: joint constraints on equation of state and bulk properties of neutron stars, 2020, ApJ, 892, 1, [doi:10.3847/1538-4357/ab77cf](https://doi.org/10.3847/1538-4357/ab77cf), arXiv:1912.07467.
20. M. H. van Kerkwijk, R. Breton and S. R. Kulkarni, Evidence for a Massive Neutron Star from a Radial-Velocity Study of the Companion to the Black Widow Pulsar PSR B1957+20, Astrophys. J. 728:95 (2011), [doi:10.1088/0004-637X/728/2/95](https://doi.org/10.1088/0004-637X/728/2/95), arXiv:1009.5427.
21. C. J. Clark et al., Neutron star mass estimates from gamma-ray eclipses in spider millisecond pulsar binaries (2023), [doi:10.1038/s41550-022-01874-x](https://doi.org/10.1038/s41550-022-01874-x), arXiv:2301.10995.
22. L. Mahy et al., Identifying quiescent compact objects in massive Galactic single-lined spectroscopic binaries (2022), [doi:10.1051/0004-6361/202243147](https://doi.org/10.1051/0004-6361/202243147), arXiv:2207.07752.
23. K. El-Badry et al., A Sun-like star orbiting a black hole (2022), [doi:10.1093/mnras/stac3140](https://doi.org/10.1093/mnras/stac3140), arXiv:2209.06833.
24. P. Nagarajan et al., ESPRESSO observations of Gaia BH1: high-precision orbital constraints and no evidence for an inner binary (2023), [doi:10.1088/1538-3873/ad1ba7](https://doi.org/10.1088/1538-3873/ad1ba7), arXiv:2312.05313.
25. L. S. Rocha et al., Mass Distribution and Maximum Mass of Neutron Stars: Effects of Orbital Inclination Angle (2023), [doi:10.3390/universe10010003](https://doi.org/10.3390/universe10010003), arXiv:2312.13244.
26. E. Fonseca et al., Refined Mass and Geometric Measurements of the High-Mass PSR J0740+6620 (2021), [doi:10.3847/2041-8213/ac03b8](https://doi.org/10.3847/2041-8213/ac03b8), arXiv:2104.00880.
27. V. Kalogera and G. Baym, The Maximum Mass of a Neutron Star (1996), [doi:10.1086/310296](https://doi.org/10.1086/310296), arXiv:astro-ph/9608059.
28. M. Heida et al., The mass function of GX 339-4 from spectroscopic observations of its donor star (2017), [doi:10.3847/1538-4357/aa85df](https://doi.org/10.3847/1538-4357/aa85df), arXiv:1708.04667.
29. T. Muñoz-Darias, J. Casares and I. G. Martinez-Pais, On the masses and evolutionary status of the black hole binary GX 339-4. A twin system of XTE J1550-564? (2008), [doi:10.1111/j.1365-2966.2008.12987.x](https://doi.org/10.1111/j.1365-2966.2008.12987.x), arXiv:0801.3268.
30. A. A. Zdziarski, J. Ziółkowski and J. Mikołajewska, The X-ray binary GX 339-4/V821 Ara: the distance, inclination, evolutionary status and mass transfer (2019), [doi:10.1093/mnras/stz1787](https://doi.org/10.1093/mnras/stz1787), arXiv:1904.07803.
31. C. E. Rhoades and R. Ruffini, Maximum mass of a neutron star, Phys. Rev. Lett. 32, 324 (1974), [doi:10.1103/PhysRevLett.32.324](https://doi.org/10.1103/PhysRevLett.32.324). [not openly accessible, not read]
32. D. Blaschke and A. Wojcik, Revisiting the Rhoades-Ruffini bound (2026), arXiv:2604.03204.
33. K. Y. Ekşi, Neutron stars: compact objects with relativistic gravity, Turk J Phys (2016) 40: 127 -138, [doi:10.3906/fiz-1510-11](https://doi.org/10.3906/fiz-1510-11), arXiv:1511.04305.
34. N. Chamel et al., On the Maximum Mass of Neutron Stars, Int. J. Mod. Phys. E22 (2013) 1330018, [doi:10.1142/S021830131330018X](https://doi.org/10.1142/S021830131330018X), arXiv:1307.3995.
35. J. E. McClintock and R. A. Remillard, The black hole binary A0620\(-\)00, Astrophys. J. 308, 110 (1986), [doi:10.1086/164482](https://doi.org/10.1086/164482), https://articles.adsabs.harvard.edu/pdf/1986ApJ...308..110M.
36. N. E. White and F. E. Marshall, The unusually soft X-ray spectrum of LMC X-3, Astrophys. J. 281, 354 (1984), [doi:10.1086/162104](https://doi.org/10.1086/162104), https://articles.adsabs.harvard.edu/pdf/1984ApJ...281..354W.
37. R. Narayan and J. S. Heyl, On the Lack of Type I X-ray Bursts in Black Hole X-ray Binaries: Evidence for the Event Horizon?, Astrophys.J. 574 (2002) L139-L142, [doi:10.1086/342502](https://doi.org/10.1086/342502), arXiv:astro-ph/0203089.
38. R. Narayan, M. R. Garcia and J. E. McClintock, Advection-Dominated Accretion and Black Hole Event Horizons (1997), [doi:10.1086/310554](https://doi.org/10.1086/310554), arXiv:astro-ph/9701139.
39. M. R. Garcia et al., New Evidence for Black Hole Event Horizons from Chandra (2000), [doi:10.1086/320494](https://doi.org/10.1086/320494), arXiv:astro-ph/0012452.
40. S. Campana and L. Stella, On the bolometric quiescent luminosity and luminosity swing of black hole candidate and neutron star low mass X-ray transients (2000), [doi:10.1086/309493](https://doi.org/10.1086/309493), arXiv:astro-ph/0005118.
41. C. Done and M. Gierlinski, Observing the effects of the event horizon in black holes, Mon.Not.Roy.Astron.Soc.342:1041,2003, [doi:10.1046/j.1365-8711.2003.06614.x](https://doi.org/10.1046/j.1365-8711.2003.06614.x), arXiv:astro-ph/0211206.
42. A. E. Broderick, A. Loeb and R. Narayan, The Event Horizon of Sagittarius A*, Astrophys.J.701:1357-1366,2009, [doi:10.1088/0004-637X/701/2/1357](https://doi.org/10.1088/0004-637X/701/2/1357), arXiv:0903.1105.
43. A. E. Broderick et al., The Event Horizon of M87 (2015), [doi:10.1088/0004-637X/805/2/179](https://doi.org/10.1088/0004-637X/805/2/179), arXiv:1503.03873.
44. H. Falcke, F. Melia and E. Agol, Viewing the Shadow of the Black Hole at the Galactic Center (1999), [doi:10.1086/312423](https://doi.org/10.1086/312423), arXiv:astro-ph/9912263.
45. The Event Horizon Telescope Collaboration, First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole, ApJ, 875, L1, 2019 (April 10), [doi:10.3847/2041-8213/ab0ec7](https://doi.org/10.3847/2041-8213/ab0ec7), arXiv:1906.11238.
46. O. Dreyer et al., Black Hole Spectroscopy: Testing General Relativity through Gravitational Wave Observations, Class.Quant.Grav.21:787-804,2004, [doi:10.1088/0264-9381/21/4/003](https://doi.org/10.1088/0264-9381/21/4/003), arXiv:gr-qc/0309007.
47. V. Cardoso, E. Franzin and P. Pani, Is the gravitational-wave ringdown a probe of the event horizon?, Phys. Rev. Lett. 116, 171101 (2016), [doi:10.1103/PhysRevLett.116.171101](https://doi.org/10.1103/PhysRevLett.116.171101), arXiv:1602.07309.
48. D. K. Galloway et al., Thermonuclear (type-I) X-ray bursts observed by the Rossi X-ray Timing Explorer (2006), [doi:10.1086/592044](https://doi.org/10.1086/592044), arXiv:astro-ph/0608259.
49. Y.-F. Yuan, R. Narayan and M. J. Rees, Constraining Alternate Models of Black Holes: Type I X-ray Bursts on Accreting Fermion-Fermion and Boson-Fermion Stars, Astrophys.J.606:1112-1124,2004, [doi:10.1086/383185](https://doi.org/10.1086/383185), arXiv:astro-ph/0401549.
50. R. Narayan and J. E. McClintock, Advection-Dominated Accretion and the Black Hole Event Horizon, New Astron.Rev.51:733-751,2008, [doi:10.1016/j.newar.2008.03.002](https://doi.org/10.1016/j.newar.2008.03.002), arXiv:0803.0322.
51. M. Armas Padilla et al., Swift J1357.2-0933: the faintest black hole? (2014), [doi:10.1093/mnras/stu1487](https://doi.org/10.1093/mnras/stu1487), arXiv:1404.2134.
52. E. M. Cackett et al., Cooling of the crust in the neutron star low-mass X-ray binary MXB 1659-29 (2008), [doi:10.1086/593703](https://doi.org/10.1086/593703), arXiv:0806.1166.
53. R. A. Remillard and J. E. McClintock, X-ray Properties of Black-Hole Binaries, Ann.Rev.Astron.Astrophys.44:49-92,2006, [doi:10.1146/annurev.astro.44.051905.092532](https://doi.org/10.1146/annurev.astro.44.051905.092532), arXiv:astro-ph/0606352.
54. W. Song et al., A potential mass-gap black hole in a wide binary with a circular orbit (2024), [doi:10.1038/s41550-024-02359-9](https://doi.org/10.1038/s41550-024-02359-9), arXiv:2409.06352.
55. T. Rivinius et al., MWC656: A Be+BH or a Be+sdO? (2022), arXiv:2208.12315.
56. S. G. T. Laycock, T. J. Maccarone and D. M. Christodoulou, Revisiting the Dynamical Case for a Massive Black Hole in IC10 X-1 (2015), [doi:10.1093/mnrasl/slv082](https://doi.org/10.1093/mnrasl/slv082), arXiv:1506.03882.
57. M. Linares et al., The return of the bursts: Thermonuclear flashes from Circinus X-1 (2010), [doi:10.1088/2041-8205/719/1/L84](https://doi.org/10.1088/2041-8205/719/1/L84), arXiv:1006.1379.
58. D. J. K. Buisson et al., Discovery of thermonuclear (Type I) X-ray bursts in the X-ray binary Swift J1858.6-0814 observed with NICER and NuSTAR (2020), [doi:10.1093/mnras/staa2749](https://doi.org/10.1093/mnras/staa2749), arXiv:2009.03334.
59. J. Hare et al., NuSTAR observations of the Transient Galactic Black Hole Binary Candidate Swift J1858.6-0814: A New Sibling of V404 Cyg and V4641 Sgr? (2020), [doi:10.3847/1538-4357/ab6a12](https://doi.org/10.3847/1538-4357/ab6a12), arXiv:2001.03214.
60. M. Whitaker et al., A Long Period Stellar-Mass Black Hole Binary in \(\omega\) Centauri (2026), arXiv:2606.18350.
61. GRAVITY Collaboration et al., The mass distribution in the Galactic Centre from interferometric astrometry of multiple stellar orbits, A&A, 2021, [doi:10.1051/0004-6361/202142465](https://doi.org/10.1051/0004-6361/202142465), arXiv:2112.07478.
62. E. Maoz, Dynamical Constraints On Alternatives To Massive Black Holes In Galactic Nuclei (1997), [doi:10.1086/311194](https://doi.org/10.1086/311194), arXiv:astro-ph/9710309.
63. The Event Horizon Telescope Collaboration, First Sagittarius A* Event Horizon Telescope Results. VI: Testing the Black Hole Metric, The Astrophysical Journal Letters, Volume 930, Number 2, id L17, 44pp., 2022 May 12, [doi:10.3847/2041-8213/ac6756](https://doi.org/10.3847/2041-8213/ac6756), arXiv:2311.09484.
64. K. Gebhardt et al., The Black-Hole Mass in M87 from Gemini/NIFS Adaptive Optics Observations (2011), [doi:10.1088/0004-637X/729/2/119](https://doi.org/10.1088/0004-637X/729/2/119), arXiv:1101.1954.
65. The Event Horizon Telescope Collaboration, First M87 Event Horizon Telescope Results. VI. The Shadow and Mass of the Central Black Hole, ApJ, 875, L6, 2019 (April 10), [doi:10.3847/2041-8213/ab1141](https://doi.org/10.3847/2041-8213/ab1141), arXiv:1906.11243.
66. The LIGO Scientific Collaboration et al., The basic physics of the binary black hole merger GW150914, LIGO Scientific and Virgo Collaborations, Annalen der Physik, Volume 529, Issue 1-2, January 2017, 1600209, [doi:10.1002/andp.201600209](https://doi.org/10.1002/andp.201600209), arXiv:1608.01940.
67. D. K. Galloway et al., The Multi-INstrument Burst ARchive (MINBAR), The Astrophysical Journal Supplement Series, Volume 249, Number 2, 2020, [doi:10.3847/1538-4365/ab9f2e](https://doi.org/10.3847/1538-4365/ab9f2e), arXiv:2003.00685.
68. I. V. Yanes-Rizo et al., Evidence for a black hole in the historical X-ray transient A 1524-61 (=KY TrA) (2023), arXiv:2311.08480.
69. J. A. Orosz et al., Orbital Parameters for the Soft X-ray Transient 4U 1543-47: Evidence for a Black Hole (1997), [doi:10.1086/305620](https://doi.org/10.1086/305620), arXiv:astro-ph/9712018.
70. J. A. Orosz, Inventory of Black Hole Binaries (2002), arXiv:astro-ph/0209041.
71. J. I. González Hernández, R. Rebolo and J. Casares, Fast orbital decays of black hole X-ray binaries: XTE J1118+480 and A0620–00 (2013), [doi:10.1093/mnrasl/slt150](https://doi.org/10.1093/mnrasl/slt150), arXiv:1311.5412.
72. A. G. Cantrell et al., The Inclination of the Soft X-ray Transient A0620–00 and the Mass of its Black Hole (2010), [doi:10.1088/0004-637X/710/2/1127](https://doi.org/10.1088/0004-637X/710/2/1127), arXiv:1001.0261.
73. J. C. A. Miller-Jones et al., Cygnus X-1 contains a 21-solar mass black hole – implications for massive star winds (2021), [doi:10.1126/science.abb3363](https://doi.org/10.1126/science.abb3363), arXiv:2102.09091.
74. J. A. Orosz et al., The Mass of the Black Hole in Cygnus X-1 (2011), [doi:10.1088/0004-637X/742/2/84](https://doi.org/10.1088/0004-637X/742/2/84), arXiv:1106.3689.
75. V. Ramachandran et al., Comprehensive UV and Optical spectral analysis of Cygnus X-1: Stellar and wind parameters, abundances, and evolutionary implications, A&A 698, A37 (2025), [doi:10.1051/0004-6361/202554184](https://doi.org/10.1051/0004-6361/202554184), arXiv:2504.05885.
76. J. Casares et al., A correlation between Ha trough depth and inclination in quiescent X-ray transients: evidence for a low-mass black hole in GRO J0422+32 (2022), [doi:10.1093/mnras/stac1881](https://doi.org/10.1093/mnras/stac1881), arXiv:2207.01628.
77. A. V. Filippenko et al., The mass of the probable black hole in the X-ray nova GRO J0422+32, Astrophys. J. 455, 614 (1995), [doi:10.1086/176609](https://doi.org/10.1086/176609), https://articles.adsabs.harvard.edu/pdf/1995ApJ...455..614F.
78. N. A. Webb et al., A TiO study of the black-hole binary GRO J0422+32 in a very low state, Mon.Not.Roy.Astron.Soc. 317 (2000) 528, [doi:10.1046/j.1365-8711.2000.03608.x](https://doi.org/10.1046/j.1365-8711.2000.03608.x), arXiv:astro-ph/0004235.
79. M. E. Beer and P. Podsiadlowski, The quiescent light curve and evolutionary state of GRO J1655-40, Mon.Not.Roy.Astron.Soc. 331 (2002) 351, [doi:10.1046/j.1365-8711.2002.05189.x](https://doi.org/10.1046/j.1365-8711.2002.05189.x), arXiv:astro-ph/0109136.
80. J. I. Gonzalez Hernandez, R. Rebolo and G. Israelian, The Black Hole Binary Nova Scorpii 1994 (GRO J1655-40): An improved chemical analysis (2007), [doi:10.1051/0004-6361:20077141](https://doi.org/10.1051/0004-6361:20077141), arXiv:0705.2693.
81. A. V. Filippenko et al., A Black Hole in the X-Ray Nova Velorum 1993 (1999), [doi:10.1086/316413](https://doi.org/10.1086/316413), arXiv:astro-ph/9904271.
82. J. Casares et al., The orbital period, black hole mass and distance to the X-ray transient GRS 1716-249 (=N Oph 93) (2023), arXiv:2310.11561.
83. M. J. Reid et al., A Parallax Distance to the Microquasar GRS 1915+105 and a Revised Estimate of its Black Hole Mass (2014), [doi:10.1088/0004-637X/796/1/2](https://doi.org/10.1088/0004-637X/796/1/2), arXiv:1409.2453.
84. D. Steeghs et al., The not-so-massive black hole in the microquasar GRS1915+105 (2013), [doi:10.1088/0004-637X/768/2/185](https://doi.org/10.1088/0004-637X/768/2/185), arXiv:1304.1808.
85. J. Wu et al., A Dynamical Study of the Black Hole X-ray Binary Nova Muscae 1991, 2015ApJ...806...92W, [doi:10.1088/0004-637X/806/1/92](https://doi.org/10.1088/0004-637X/806/1/92), arXiv:1501.00982.
86. J. Wu et al., The Mass of the Black Hole in the X-ray Binary Nova Muscae 1991 (2015), [doi:10.3847/0004-637X/825/1/46](https://doi.org/10.3847/0004-637X/825/1/46), arXiv:1601.00616.
87. J. Casares et al., Evidence for a Black Hole in the X-ray transient GS 1354-64 (=BW Cir), Astrophys.J. 613 (2004) L133-L136, [doi:10.1086/425145](https://doi.org/10.1086/425145), arXiv:astro-ph/0408331.
88. E. T. Harlaftis, K. Horne and A. V. Filippenko, The mass ratio and the disk image of the X-ray nova GS 2000+251, Publ. Astron. Soc. Pac. 108, 762 (1996), [doi:10.1086/133799](https://doi.org/10.1086/133799), https://articles.adsabs.harvard.edu/pdf/1996PASP..108..762H.
89. A. V. Filippenko et al., A black hole in the X-ray nova Ophiuchi 1977, Publ. Astron. Soc. Pac. 109, 461 (1997), [doi:10.1086/133902](https://doi.org/10.1086/133902), https://articles.adsabs.harvard.edu/pdf/1997PASP..109..461F.
90. E. T. Harlaftis et al., A Doppler Map and Mass-ratio Constraint for the Black-Hole X-ray Nova Ophiuchi 1977 (1997), [doi:10.1086/118548](https://doi.org/10.1086/118548), arXiv:astro-ph/9707242.
91. R. A. Remillard et al., Dynamical evidence for a black hole in X-ray Nova Ophiuchi 1977, Astrophys. J. 459, 226 (1996), [doi:10.1086/176885](https://doi.org/10.1086/176885), https://articles.adsabs.harvard.edu/pdf/1996ApJ...459..226R.
92. A. A. Molla et al., Estimation of Mass of Compact Object in H 1743-322 from 2010 and 2011 Outbursts using TCAF Solution and Spectral Index - QPO Frequency Correlation (2016), [doi:10.3847/1538-4357/834/1/88](https://doi.org/10.3847/1538-4357/834/1/88), arXiv:1611.01266.
93. R. Soria et al., A 2-hr binary period for the black hole transient MAXI J0637-430 (2022), [doi:10.1093/mnras/stac1896](https://doi.org/10.1093/mnras/stac1896), arXiv:2207.01631.
94. D. Mata Sánchez et al., Dynamical confirmation of a stellar-mass black hole in the transient X-ray dipping binary MAXI J1305-704 (2021), [doi:10.1093/mnras/stab1714](https://doi.org/10.1093/mnras/stab1714), arXiv:2104.07042.
95. J. -R. Shang et al., Evolution of X-Ray Properties of MAXI J1535-571: Analysis with the TCAF Solution, 2019ApJ...875....4S, [doi:10.3847/1538-4357/ab0c1e](https://doi.org/10.3847/1538-4357/ab0c1e), arXiv:1806.07147.
96. M. A. P. Torres et al., Delimiting the black hole mass in the X-ray transient MAXI J1659-152 with H\(\alpha\) spectroscopy (2020), [doi:10.1093/mnras/staa3786](https://doi.org/10.1093/mnras/staa3786), arXiv:2011.02383.
97. D. Mata Sánchez et al., Hard-state optical wind during the discovery outburst of the black-hole X-ray dipper MAXI J1803-298 (2022), [doi:10.3847/2041-8213/ac502f](https://doi.org/10.3847/2041-8213/ac502f), arXiv:2201.09896.
98. A. Jana et al., Accretion Properties of MAXI J1813-095 during its Failed Outburst in 2018 (2021), [doi:10.1088/1674-4527/21/5/125](https://doi.org/10.1088/1674-4527/21/5/125), arXiv:2104.12924.
99. M. A. P. Torres et al., Dynamical confirmation of a black hole in MAXI J1820+070 (2019), [doi:10.3847/2041-8213/ab39df](https://doi.org/10.3847/2041-8213/ab39df), arXiv:1907.00938.
100. M. A. P. Torres et al., The binary mass ratio in the black hole transient MAXI J1820+070 (2020), [doi:10.3847/2041-8213/ab863a](https://doi.org/10.3847/2041-8213/ab863a), arXiv:2003.02360.
101. B. Giesers et al., A stellar census in globular clusters with MUSE: Binaries in NGC 3201, A&A 632, A3 (2019), [doi:10.1051/0004-6361/201936203](https://doi.org/10.1051/0004-6361/201936203), arXiv:1909.04050.
102. K. C. Sahu et al., OGLE-2011-BLG-0462: An Isolated Stellar-Mass Black Hole Confirmed Using New HST Astrometry and Updated Photometry (2025), [doi:10.3847/1538-4357/adbe6e](https://doi.org/10.3847/1538-4357/adbe6e), arXiv:2503.07820.
103. D. Mata Sánchez et al., Swift J1357.2-0933: a massive black hole in the Galactic thick disc (2015), [doi:10.1093/mnras/stv2111](https://doi.org/10.1093/mnras/stv2111), arXiv:1509.05412.
104. D. Mata Sanchez et al., Dynamical confirmation of a black hole in the X-ray transient Swift J1727.8-1613, A&A 693, A129 (2025), [doi:10.1051/0004-6361/202451960](https://doi.org/10.1051/0004-6361/202451960), arXiv:2408.13310.
105. I. V. Yanes-Rizo et al., Revisiting the fundamental parameters for the black hole X-ray transient Swift J1753.5-0127 (2025), arXiv:2501.12463.
106. J. Casares et al., Accretion and Outflow in V404 Cyg (2019), [doi:10.1093/mnras/stz1793](https://doi.org/10.1093/mnras/stz1793), arXiv:1907.00005.
107. J. Khargharia, C. S. Froning and E. L. Robinson, Near-Infrared Spectroscopy of Low Mass X-ray Binaries : Accretion Disk Contamination and Compact Object Mass Determination in V404 Cyg and Cen X-4 (2010), [doi:10.1088/0004-637X/716/2/1105](https://doi.org/10.1088/0004-637X/716/2/1105), arXiv:1004.5358.
108. R. K. D. MacDonald et al., The Black Hole Binary V4641 Sagitarii: Activity in Quiescence & Improved Mass Determinations (2014), [doi:10.1088/0004-637X/784/1/2](https://doi.org/10.1088/0004-637X/784/1/2), arXiv:1401.4190.
109. J. A. Orosz et al., A Black Hole in the Superluminal source SAX J1819.3-2525 (V4641 Sgr) (2001), [doi:10.1086/321442](https://doi.org/10.1086/321442), arXiv:astro-ph/0103045.
110. J. A. Orosz et al., An Improved Dynamical Model for the Microquasar XTE J1550-564 (2011), [doi:10.1088/0004-637X/730/2/75](https://doi.org/10.1088/0004-637X/730/2/75), arXiv:1101.2499.
111. J. A. Orosz et al., Orbital Parameters for the Black Hole Binary XTE J1650-500, Astrophys.J. 616 (2004) 376-382, [doi:10.1086/424892](https://doi.org/10.1086/424892), arXiv:astro-ph/0404343.
112. I. V. Yanes Rizo et al., A refined dynamical mass for the black hole in the X-ray transient XTE J1859+226 (2022), [doi:10.1093/mnras/stac2719](https://doi.org/10.1093/mnras/stac2719), arXiv:2209.10395.
113. K. El-Badry et al., A red giant orbiting a black hole (2023), [doi:10.1093/mnras/stad799](https://doi.org/10.1093/mnras/stad799), arXiv:2302.07880.
114. S. Wen and S. Liao, Gaia DR4 Orbital and Mass Constraints on 14 Binaries Proposed to Host Black Holes (2026), arXiv:2612.06390.
115. Gaia Collaboration et al., Discovery of a dormant 33 solar-mass black hole in pre-release Gaia astrometry (2024), [doi:10.1051/0004-6361/202449763](https://doi.org/10.1051/0004-6361/202449763), arXiv:2404.10486.
116. J. M. Silverman and A. V. Filippenko, On IC 10 X-1, the Most Massive Known Stellar-Mass Black Hole (2008), [doi:10.1086/588096](https://doi.org/10.1086/588096), arXiv:0802.2716.
117. J. A. Orosz et al., A New Dynamical Model for the Black Hole Binary LMC X-1, Astrophys.J.697:573-591,2009, [doi:10.1088/0004-637X/697/1/573](https://doi.org/10.1088/0004-637X/697/1/573), arXiv:0810.3447.
118. J. A. Orosz et al., The Mass of the Black Hole in LMC X-3 (2014), [doi:10.1088/0004-637X/794/2/154](https://doi.org/10.1088/0004-637X/794/2/154), arXiv:1402.0085.
119. J. A. Orosz et al., A 15.65 solar mass black hole in an eclipsing binary in the nearby spiral galaxy Messier 33 (2007), [doi:10.1038/nature06218](https://doi.org/10.1038/nature06218), arXiv:0710.3165.
120. V. Ramachandran et al., Phase-resolved spectroscopic analysis of the eclipsing black hole X-ray binary M33 X-7: System properties, accretion, and evolution, A&A 667, A77 (2022), [doi:10.1051/0004-6361/202243683](https://doi.org/10.1051/0004-6361/202243683), arXiv:2208.07773.
121. B. A. Binder et al., The Wolf-Rayet + Black Hole Binary NGC 300 X-1: What is the Mass of the Black Hole? (2021), [doi:10.3847/1538-4357/abe6a9](https://doi.org/10.3847/1538-4357/abe6a9), arXiv:2102.07065.
122. P. A. Crowther et al., NGC 300 X-1 is a Wolf-Rayet/Black-Hole binary (2010), [doi:10.1111/j.1745-3933.2010.00811.x](https://doi.org/10.1111/j.1745-3933.2010.00811.x), arXiv:1001.4616.
123. T. Shenar et al., An X-ray quiet black hole born with a negligible kick in a massive binary within the Large Magellanic Cloud (2022), [doi:10.1038/s41550-022-01730-y](https://doi.org/10.1038/s41550-022-01730-y), arXiv:2207.07675.
124. B. L. Webster and P. Murdin, Cygnus X-1: a spectroscopic binary with a heavy companion?, Nature 235, 37 (1972), [doi:10.1038/235037a0](https://doi.org/10.1038/235037a0). [not openly accessible, not read]
125. C. T. Bolton, Identification of Cygnus X-1 with HDE 226868, Nature 235, 271 (1972), [doi:10.1038/235271b0](https://doi.org/10.1038/235271b0). [not openly accessible, not read]
126. J. Casares et al., Refined orbital solution and quiescent variability in the black hole transient GS 1354\(-\)64 (= BW Cir), Astrophys. J. Suppl. Ser. 181, 238 (2009), [doi:10.1088/0067-0049/181/1/238](https://doi.org/10.1088/0067-0049/181/1/238). [not openly accessible, not read]
