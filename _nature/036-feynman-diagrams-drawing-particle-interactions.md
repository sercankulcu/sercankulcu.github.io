---
title: 'Feynman Diagrams: Drawing Particle Interactions'
date: 2025-07-17
description: "Feynman diagrams are explained as terms in a calculation rather than films of events, with a careful look at virtual particles and the electron's magnetism."
permalink: /nature/036-feynman-diagrams-drawing-particle-interactions/
chapter: 3
chapter_title: 'Cosmos and Origins'
order: 36
tags:
   - physics
   - quantum-field-theory
   - particle-physics
   - interactions
---

On paper, particle physics can look surprisingly simple. Two lines come in, meet at a point, and two lines go out, perhaps with a wavy line running between them. It looks like a tiny sketch of particles flying towards each other, exchanging something, and flying apart. These pictures are **Feynman diagrams**, among the most famous tools in theoretical physics and among the most misunderstood. A Feynman diagram is not a film of invisible particles. It is a compact way of writing down one term in a quantum field theory calculation. Knowing the difference makes the diagrams more impressive, not less.

## A bookkeeping trick that became a way of thinking

In the late 1940s, quantum electrodynamics was in trouble. Calculations of how electrons and light interact produced pages of algebra, and the more precise the calculation, the more often it gave infinite answers. Richard Feynman, then at Cornell, developed a private shorthand in which each piece of the calculation corresponded to a simple drawing. He first showed it at a small conference in the Pocono Mountains in 1948, where the audience, including Niels Bohr, found it hard to follow. It was Freeman Dyson who, in 1949, proved that Feynman's pictures gave the same results as the formal methods of Julian Schwinger and Sin-Itiro Tomonaga, and who explained how to use them. Within a few years they had spread through physics departments around the world, as the historian David Kaiser describes in *Drawing Theories Apart* (2005). Feynman liked them enough to have them painted on the side of his van.

The rules are simple to state. **External lines** stand for the particles that come in and go out, the ones that can in principle be prepared in an experiment or caught in a detector. A **vertex**, where lines meet, stands for an interaction the theory allows. In QED there is essentially one basic vertex: an electron line meets a photon line. Other theories have other vertices, and in quantum chromodynamics gluon lines can meet other gluon lines, because gluons carry colour charge themselves. **Internal lines** connect vertices inside the diagram. Each theory comes with a set of **Feynman rules** that turn every element of the picture into a mathematical factor: one for each external line, one for each vertex, a "propagator" for each internal line, a requirement that energy and momentum balance at every vertex, and an integration over any momentum that is not fixed. Without the rules, the drawing predicts nothing. With them, it is a precise instruction for building a formula.

The visual details are partly convention. Some physicists draw time running upwards, others from left to right, and tilting the lines or stretching the drawing does not change the term it represents, as long as the incoming and outgoing particles stay the same. In this notation an antiparticle moving forwards in time is mathematically equivalent to a particle line pointing backwards, an idea that Ernst Stueckelberg and Feynman both used. It is elegant and it makes calculations easier, but it is not evidence that positrons literally travel into the past.

## What virtual particles are not

Internal lines are usually called **virtual particles**, and this is where most of the confusion begins. Take two electrons repelling each other. The standard cartoon says they exchange a virtual photon. That captures something true about QED, but read literally it invites questions with no answer. Which path did the photon take? When exactly did it exist? Could a detector halfway between the electrons catch it? An internal line is a propagator, a mathematical function in an expansion. It is not a detector event, and nothing in the theory says it is a particle travelling from one place to another.

One technical difference makes this clear. A real, free particle of mass $$m$$ always satisfies the relation

$$E^2 = p^2c^2 + m^2c^4$$

between its energy $$E$$ and momentum $$p$$; physicists say it is "on shell". The quantities carried by internal lines do not have to satisfy this relation, and in loop diagrams they take every possible value inside an integral. A "virtual photon" exchanged between two electrons can have a mass-like value that no real photon could have. That is a strong reason not to think of it as an ordinary particle that happens to be short-lived.

It also shows what is wrong with a popular explanation. Many books say virtual particles briefly violate energy conservation by "borrowing" energy from the vacuum, which the uncertainty principle allows as long as the loan is repaid quickly. This is a poor story. In the standard formulation energy and momentum are conserved exactly at every vertex, and the energy-time uncertainty relation is not a licence to break conservation laws for short periods. What departs from the usual rules is the on-shell relation of the internal line, not conservation itself.

## Many diagrams, one prediction

Quantum field theory calculates **amplitudes**, not probabilities, and amplitudes from different diagrams add together and interfere before being squared into a probability. Several different diagrams can describe the same process, with the same particles coming in and going out. It makes no sense to ask which one "really happened". You cannot say nature chose diagram number three. All of them are pieces of one calculation, not rival classical histories.

The diagrams are organised by **perturbation theory**. When an interaction is weak, the amplitude can be written as a series in powers of the coupling constant. In QED that constant is the fine-structure constant, $$\alpha \approx 1/137$$, and each extra pair of vertices multiplies a diagram by roughly another factor of $$\alpha$$. The simplest diagrams, with no closed loops, are called **tree-level** diagrams and usually give the main part of the answer. Diagrams with loops add smaller and smaller quantum corrections, and they shift masses, magnetic strengths, scattering rates and the effective strength of the interaction itself.

The best example is the magnetic strength of the electron. A simple theory predicts a value called $$g = 2$$. In 1947 experiments at Columbia found it slightly larger, and in 1948 Schwinger calculated the first loop correction, an extra amount of

$$\frac{\alpha}{2\pi} \approx 0.00116,$$

in close agreement with the measurement. Since then the calculation has been extended order by order. The fifth order, first completed in 2012 by Toichiro Kinoshita and his collaborators, involved 12,672 separate diagrams and has since been checked by independent calculation. For this small correction to the electron's magnetism, theory and experiment now agree to about one part in a billion, which makes this one of the most precise comparisons between prediction and measurement in all of science.

The method has limits. Diagrams are also used for the weak interaction, where W and Z lines describe decays, and for quarks and gluons at very high energies, where asymptotic freedom makes the strong coupling small. But at the low energies inside a proton, the strong coupling is close to one, and adding more loops no longer makes the answer better. There physicists use other tools, above all lattice QCD, introduced by Kenneth Wilson in 1974, which solves the theory numerically on a grid of points in spacetime. Feynman diagrams are a method for calculating with quantum field theory, not its definition.

## From diagrams to detectors

At the Large Hadron Collider, diagrams link theory with the data. The Higgs boson discovered in 2012 is produced mostly through a diagram called gluon fusion, in which two gluons from the colliding protons create a loop of top quarks, which then produces the Higgs. One of its key decays, into two photons, also goes through a loop, mainly of W bosons with a smaller contribution from top quarks. None of the particles in those loops is seen. What the ATLAS and CMS detectors record are tracks, energy deposits and timings. Physicists use the diagrams to calculate the expected rates and distributions, use detailed simulations of the detectors to predict what those distributions would look like in the data, and then compare. The diagram lives in the theory, not in the detector.

Feynman diagrams are a good example of a broader point about science. A representation can be extremely accurate in its predictions without looking anything like the thing it represents. The diagrams show at a glance which particles interact, which vertices the theory allows, how the expansion grows and which conservation laws apply, and that is why they became the shared language of particle physics. Treating them as photographs leads to category errors, such as asking where a virtual photon was halfway through its trip. The skill they demand is the one most of modern physics demands: taking a picture seriously as a tool while keeping clear that the calculation, not the cartoon, carries the meaning.
