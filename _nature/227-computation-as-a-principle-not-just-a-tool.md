---
title: 'Computation as a Principle, Not Just a Tool'
date: 2026-01-24
description: "A beetle's motion detector shows computation explaining more than material alone, while computationalism, cellular automata and digital physics are weighed."
permalink: /nature/227-computation-as-a-principle-not-just-a-tool/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 227
tags:
   - computation
   - computationalism
   - digital-physics
   - philosophy-of-computation
---

Computers began as tools. They calculated artillery tables, stored census records and later simulated weather, molecules and whole galaxies. Over the twentieth century, though, computation slowly became something more ambitious: a way of explaining systems rather than only a way of studying them. Instead of asking "How can a computer solve this problem?", scientists and philosophers began to ask "Is this system itself computational?" The earlier essays in this chapter asked what separates computation from mere change, what makes a procedure an algorithm, and at what levels information processing can be described. This one asks the larger question those essays prepare: can computation be a principle of nature, and not only an instrument for studying it?

My answer, argued below, is a qualified yes. A computational description becomes a principle when it predicts how a system behaves better than a description of what the system is made of. That happens more often than sceptics think, but far less often than the boldest claims suggest.

## Tool, Description and Principle

The difference is easiest to see with weather. As a tool, computation lets us run a numerical model of the atmosphere and get a forecast. As a principle, computation would be part of the explanation itself: the atmosphere would be said to evolve as an information-processing system. The two claims sound similar but differ greatly in strength.

A successful simulation does not show that the simulated system is a computer, just as a map can represent a city without the city being a map. Nor does it help much to point out that almost anything can be described computationally. Nearly every lawful process can be integrated numerically or modelled by some automaton, so "describable by computation" is a weak claim. The interesting question is whether some systems are *best* understood computationally. A comparison with geometry helps. Physical objects are not made of geometry, yet a crystal really does have hexagonal symmetry, and that fact explains things about it. A system might likewise really have computational organisation without computation being the substance of reality.

## A Beetle That Computes

The clearest test case I know is small. In 1956 the biologist Bernhard Hassenstein and the physicist Werner Reichardt studied how the beetle *Chlorophanus* turns in response to moving stripes. They did not start from neurons. They started from behaviour and asked what operation would have to be performed to produce it. Their answer, now called the Reichardt detector, is a simple algorithm: take the signal from one point of the eye, delay it slightly, multiply it by the signal from a neighbouring point, and subtract the same computation done in the mirror direction. A pattern moving one way makes the delayed and the direct signals line up; a pattern moving the other way does not.

The model made a prediction that nobody would guess from physics or anatomy. Because it correlates signals in time, the detector should respond not to the speed of a pattern as such but to how many stripes pass a point per second, so a coarse pattern and a fine one moving at the same speed should give different responses. Experiments confirmed this kind of dependence. Decades later, neuroscientists working on the fruit fly found circuits, the T4 and T5 cells of the visual system, that carry out a computation of this type. The algorithm came first, the hardware was found afterwards, and the algorithm is what explains why insects with different neurons behave alike. That is computation working as a principle at a particular scale. David Marr's three levels, described in [the essay on information processing](/nature/226-information-processing/), give the vocabulary: the explanation lives at the algorithmic level, and the implementation could have been otherwise.

## Minds and Brains

The broadest version of this claim came from the study of mind. **Computationalism**, developed in the 1960s and 1970s by philosophers such as Hilary Putnam and Jerry Fodor, holds that mental processes are computations over representations, and it became the working assumption of much of cognitive science. Closely related is functionalism, which identifies a mental state by its causal role. If a state is defined by its role rather than its material, the same organisation could in principle be realised in neurons, silicon or relays. This is **multiple realizability**, and it is the reason computationalism makes artificial minds conceptually possible.

The best-known objection came from John Searle in 1980. In his Chinese Room argument, a person who speaks no Chinese follows a rulebook to answer Chinese questions so well that outsiders think they are talking to a native speaker. Searle concluded that manipulating symbols by their form is not enough for understanding their meaning. Whatever one thinks of the argument, it sharpens a real question: where does the meaning of computational states come from, if not from the computation itself? Computational neuroscience takes a less metaphysical route. Bayesian models describe perception as inferring hidden causes from noisy data, an idea that goes back to Hermann von Helmholtz's nineteenth-century notion of "unconscious inference". Such models can be powerful without proving that neurons literally calculate textbook probabilities. A model can be true at the level of function and silent about mechanism, which is exactly the situation of the beetle detector, only on a much larger and less certain scale.

## Life, Rules and Universality

Biology offers similar temptations. Genetic networks can resemble logic circuits, and evolution is often called a search algorithm. Each analogy has produced useful science, but organisms are also metabolic, mechanical and historical, and evolution has no programmer-defined objective. It is shaped by history, drift and changing environments, so calling it an optimiser can oversimplify.

The strongest evidence that computation can arise from very simple rules comes from cellular automata. In John Conway's Game of Life, introduced to the public in Martin Gardner's *Scientific American* column in October 1970, a few local rules on a grid produce gliders, oscillators, logic gates and eventually universal computation. Stephen Wolfram, in *A New Kind of Science* (2002), proposed a **principle of computational equivalence**: most systems above a low threshold of complexity are equally sophisticated computationally. It is a broad hypothesis, not a theorem, and it remains controversial. Universality itself is a real structural property, but universal does not mean efficient; a universal machine may simulate another one extremely slowly. Some thinkers go further, into **digital physics**, John Archibald Wheeler's 1989 slogan "it from bit" and the idea that reality itself computes. Those claims get their own essays later in the chapter.

## When the Computational View Explains

The danger of all this is triviality. If every physical process computes, saying that X computes distinguishes nothing. [The essay on what computation is](/nature/224-what-is-computation/) discussed the implementation problem, Putnam's and Searle's argument that a rock or a wall could be mapped onto any program, and the reply that a real implementation must preserve causal structure under different inputs. That reply is also the test I have been using: the Reichardt detector passes it, because it tells us what the beetle would do with stripes it has never seen.

The same caution applies to computation as a scientific method. Simulation is often called a third pillar of science, alongside theory and experiment. In 1971 the economist Thomas Schelling showed, with coins moved by hand on a grid, that even a mild preference among neighbours for living near similar neighbours can produce strongly segregated patterns. The model explained something no individual intended. But a simulation tests the model, not nature directly, and its conclusions inherit every assumption written into it. A model with a billion parameters can predict accurately while remaining opaque, so computation can produce answers without producing understanding.

So is computation a principle of nature or just a very good tool? At the scale of a fly's motion detector or a cell's signalling network, I think it is sometimes a genuine principle, because the algorithm explains and predicts what the material alone does not. At the scale of the whole universe, current physics does not decide, and "computation" risks becoming a new name for "law". As a principle, computation has earned its place wherever it tells us something the ordinary description did not.
