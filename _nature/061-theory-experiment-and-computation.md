---
title: 'Theory, Experiment, and Computation'
date: 2025-08-11
description: "The 2015 detection of gravitational waves is used to argue that computation now links theory and experiment, alongside Lorenz's chaos and Monte Carlo methods."
permalink: /nature/061-theory-experiment-and-computation/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 61
tags:
   - theory
   - experiment
   - computation
   - scientific-method
   - simulation
---

Modern science is often described as a dialogue between theory and experiment: theory predicts, experiment tests. The picture is powerful, but it leaves out a third partner that has become indispensable, **computation**. Computers do much more than speed up arithmetic. They work out consequences of theories that no one can derive by hand, and they turn raw measurements into something that can be compared with those consequences. My claim in this essay is a specific one: for many of the most important results of recent decades, neither theory nor experiment could have delivered the result even with the other's help, unless computation stood between them. The clearest way to show this is with one discovery.

## A Discovery That Needed All Three

On 14 September 2015 the two detectors of LIGO, in Hanford, Washington and Livingston, Louisiana, recorded a signal that lasted about a fifth of a second. The arms of each detector, four kilometres long, changed length by a fraction of the width of a proton. The signal rose in frequency and strength and then stopped, a pattern physicists call a chirp. It was the first direct detection of gravitational waves, and it came from two black holes, of about 36 and 29 times the mass of the Sun, merging some 1.3 billion light-years away.

The **theory** behind the event is a century old. Einstein predicted gravitational waves from general relativity in 1916, and the equations that govern two orbiting black holes have been known ever since. But knowing the equations did not mean knowing the waveform. For the final orbits and the merger itself, where gravity is strongest, the equations cannot be solved with pen and paper, and for decades attempts to solve them on computers failed: the simulations became unstable and crashed after a short time. The breakthrough came in 2005, when Frans Pretorius, and soon afterwards groups at the University of Texas at Brownsville and at NASA's Goddard centre, found numerical methods that could follow two black holes through a full orbit, merger and ringdown. This branch of work is called numerical relativity.

The **experiment** could not have made sense of the data without that computation. The LIGO signal was mixed with noise. A general search for short bursts flagged it within minutes, but identifying its source meant comparing the data with large banks of predicted waveforms, built from numerical relativity and from approximations calibrated against it. A match with a particular template told the scientists not only that a wave had passed but which masses and spins had produced it, and about how much energy, roughly three solar masses' worth, had been radiated. Theory alone gave an equation without a picture; experiment alone gave a wiggle in the noise. Computation turned the first into a prediction and the second into a measurement. That is the triangle in a concrete form, and it is why I think the old two-part picture of science is no longer accurate.

## Why Equations Are Not Enough

The general lesson of the black-hole case is that a theory's consequences are not visible just because its equations are written down. The equations of fluid motion have been known since the nineteenth century, yet no one can derive every vortex in a turbulent river from them. Galaxy formation, climate, protein folding and epidemics are similar: the local rules may be known while the global behaviour is overwhelming.

An **analytic solution**, a closed mathematical formula, is ideal when it exists. Projectile motion, the harmonic oscillator and the orbit of two point masses all have one. Most real systems do not. Add a third body to the two-body problem and the motion can already become chaotic, with no general closed formula to describe it. When exact solutions fail, scientists turn to **numerical methods**: they approximate derivatives by small differences, divide space into a grid, advance time in small steps and solve the equations again and again. Continuous mathematics becomes a finite procedure. The answer is approximate, but a controlled approximation can be extremely accurate.

## Computation as Exploration

A calculator evaluates an expression that is already known. Scientific computation often does more: it maps behaviour across ranges of parameters, uncovers instabilities and sometimes shows a phenomenon before anyone understands it. The best-known story is Edward Lorenz's. In 1961, at MIT, Lorenz was running a simplified weather model on a small computer. To repeat part of a run, he typed in a value from a printout, 0.506, instead of the 0.506127 stored in memory. The new run soon diverged completely from the old one. That tiny rounding difference, of about one part in four thousand, produced entirely different weather a simulated couple of months later. Lorenz published the result in 1963 as "Deterministic Nonperiodic Flow," a founding text of chaos theory. The computer did not create chaos. It exposed a consequence that was already in the equations but that Lorenz had not expected.

Randomness itself became a computational tool. During the Manhattan Project at Los Alamos in the 1940s, Stanisław Ulam, John von Neumann and Nicholas Metropolis estimated quantities such as neutron behaviour by repeated random sampling, and named the approach after the Monte Carlo casino. **Monte Carlo methods** are now used in particle physics, statistical mechanics, finance and Bayesian statistics. In particle physics the whole chain runs through them: event generators produce millions of possible collisions, detector simulations such as the Geant4 toolkit model how each would look in the real apparatus, and analysts compare these expectations with actual detector records. The 2012 discovery of the Higgs boson depended on that link, much as the LIGO result did.

Researchers sometimes call such work **computational experiments**, because they vary parameters and compare outcomes much as in a laboratory. But one distinction remains essential. A computer explores a model; a laboratory explores a physical system. A computational experiment cannot independently confirm the assumptions built into the model.

## Where No Laboratory Exists

Computation matters most where experiment is impossible. Astronomers cannot move galaxies, but they can simulate them. The Millennium Simulation, published in 2005 by an international team led from the Max Planck Institute for Astrophysics, followed more than ten billion particles under gravity from small density ripples in the early universe to the present, producing a cosmic web of halos, filaments and clusters that could be compared with real galaxy surveys. Climate science has no planet-sized laboratory either. In 1967 Syukuro Manabe and Richard Wetherald used one of the first climate models to estimate how much the Earth would warm if carbon dioxide doubled, and Manabe shared the 2021 Nobel Prize in Physics partly for this work.

Some sciences now begin with data rather than equations. Sky surveys catalogue billions of objects, genomics has sequenced enormous numbers of genomes, and algorithms find patterns no human could inspect by hand. The order of work changes: data, then algorithm, then pattern, then hypothesis. Machine learning in particular finds predictive structure without explicit mechanisms, which is powerful and also troubling, because a model can predict accurately without showing why. The old tension between prediction and explanation returns in a new form.

Because computation is so persuasive, it needs its own checks. Is the program solving the equations correctly, and are they the right equations for reality? Those two questions, usually called verification and validation, are the centre of [the essay on whether simulations can teach us about reality](/nature/063-can-simulations-teach-us-about-reality/), so here it is enough to note that a computer, unlike a telescope, receives no signal from nature. It transforms a formal model, and its output is only as good as that model and its code.

## A Third Pillar?

Computation is sometimes called the **third pillar of science**, after theory and experiment. The LIGO story shows why the phrase caught on, but I think it slightly overstates computation's independence. Numerical relativity was valuable only because general relativity was already trusted and because detectors were built to test it. A simulation inherits its assumptions from theory, and a data pipeline depends on measurements. Computation's real power lies in connecting the other two, in places where they could not otherwise meet. There is still a puzzle in this. If the rules are given in advance, it is not obvious that a computer running them discovers anything. Yet nobody could read the shape of LIGO's signal directly from Einstein's equations.
