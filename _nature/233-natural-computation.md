---
title: 'Natural Computation'
date: 2026-01-30
permalink: /nature/233-natural-computation/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 233
tags:
   - computation
   - cellular-automata
   - evolutionary-computation
   - nature
---

Conventional computers are engineered. Nature was not. Yet natural systems often carry out structured transformations that look like computation, and over the last half century a whole field has grown up around this observation. **Natural computation** covers two quite different ideas that are worth keeping apart. The first uses nature as *inspiration* for algorithms that still run on ordinary hardware: genetic algorithms, swarm methods and artificial neural networks. The second uses natural physical processes *themselves* to compute: molecules in a test tube, light passing through a lens, a chemical wave spreading in a dish. The previous essay asked whether living things compute. This one asks what we can compute with nature, and what that teaches us about what a computer is.

## Simple Rules, Universal Machines

The theoretical starting point is the cellular automaton: a grid of cells, each in one of a few states, all updated together by the same local rule that looks only at neighbouring cells. John Conway's Game of Life, which appeared earlier in this chapter, is the best-known example. Its interest here is one specific fact. Its moving patterns, called gliders, can be used as signals; collisions between them can be arranged to act as logic gates and memory; and by the early 1980s it was shown that the Game of Life can simulate any Turing machine. Nothing in its rules says "move" or "compute". Both emerge from repeated local updates.

An even sparer case is **Rule 110**, a one-dimensional automaton studied by Stephen Wolfram in which each cell looks only at itself and its two neighbours. Matthew Cook proved in the 1990s, and published in 2004, that Rule 110 is also computationally universal. A row of black and white squares, updated by a rule that fits in eight table entries, can in principle run any program. Universality, in other words, is cheap. It appears in tiling puzzles, word games, card games and simple physical models, which suggests that the ability to compute is not tied to any one architecture and can itself be an emergent property. Universal does not mean useful, though: these systems are extraordinarily slow, and building anything with them is a feat of patience.

## Computing With Physical Media

The oldest form of natural computation is the analog computer, in which physical quantities such as voltage, rotation or pressure stand for the variables of a problem and the physics carries out the mathematics. Vannevar Bush's differential analyzer at MIT, completed in 1931, solved differential equations with rotating shafts, gears and wheel-and-disc integrators. The machinery did not calculate step by step; its motion simply obeyed the same relations as the equation. Optical computing follows the same idea with light. A lens performs a Fourier transform on an image at the speed of light, and interference and diffraction can carry out certain operations on many values in parallel.

Chemistry can do the same. Chemical reaction networks change concentrations over time, and they can be designed to implement logic, oscillation and pattern formation. The Belousov–Zhabotinsky reaction, discovered by Boris Belousov in the 1950s and studied further by Anatol Zhabotinsky in the 1960s, produces colour waves that spread through a thin layer of liquid. Researchers have used these waves to find paths through mazes and to build simple gates, letting the reaction–diffusion dynamics do the work.

The most famous chemical experiment is Leonard Adleman's. In 1994 he encoded a small instance of the Hamiltonian path problem, a graph of seven cities, in short strands of DNA. Billions of strands mixed and joined in a test tube, each joined strand representing one possible route, and laboratory filtering steps then pulled out the strands that visited every city exactly once. The experiment showed that molecular biology can instantiate computation, and it made the idea of massive parallelism through physical multiplicity concrete. But the parallelism was not free. Preparing the strands and reading out the answer took about a week of laboratory work, errors accumulated, and the amount of DNA needed grows exponentially with the size of the problem. A huge number of molecular operations does not automatically beat an ordinary computer, and DNA computing has found its niche in molecular programming and diagnostics rather than in solving large puzzles.

A more recent approach, **reservoir computing**, does not try to control every internal detail of a system. It drives a complex dynamical system with inputs and trains only a simple readout that extracts useful patterns from the system's changing state. The idea was introduced in software around 2001–2002, as Herbert Jaeger's echo state networks and Wolfgang Maass's liquid state machines. It was soon tried with real physical media: in 2003 Chrisantha Fernando and Sampsa Sojakka used the ripples on the surface of a bucket of water to tell spoken words apart. Since then optical, electronic and mechanical reservoirs have been studied. The point is that a system's natural dynamics can be exploited instead of simulated digitally.

## Algorithms Borrowed From Life

The other branch of natural computation imitates biological processes in software. Evolutionary algorithms, popularized by John Holland's 1975 book *Adaptation in Natural and Artificial Systems*, maintain a population of candidate solutions, evaluate their fitness, select the better ones, and create new candidates by mutation and recombination over many generations. They have designed antennas, timetables and machine parts. The key difference from biology, noted in earlier essays, is that the programmer defines what counts as success. Natural evolution has no such fixed objective; an evolutionary algorithm is an engineered search process that borrows the mechanism but not the open-endedness.

Swarm methods borrow from collective behaviour. In Marco Dorigo's ant colony optimization, introduced in 1992, artificial ants walk through a graph and leave virtual pheromone on their paths; shorter routes are reinforced faster, and the pheromone slowly evaporates, so over time the colony converges on short paths. Particle swarm optimization, proposed by James Kennedy and Russell Eberhart in 1995, was inspired by bird flocking. In both cases the algorithm keeps only an abstract outline of the real animals.

Artificial neural networks show how far inspiration can drift. They began as loose models of biological neurons, but modern deep learning, with its backpropagation and huge matrix multiplications, is no longer a faithful model of any brain. It has become an engineering tradition of its own. Neuromorphic hardware tries to move back toward biology by using event-driven spikes, memory stored next to processing, and massive parallelism. The usual motive is energy: the human brain runs on roughly twenty watts while doing perception and control that demand far more power from digital machines, though direct comparisons are tricky because the tasks and architectures differ so much.

## Bodies, Dynamics and Limits

Computation can also be done by a body. In robotics, **morphological computation** means letting the shape and material of a body handle part of the control. Compliant materials can absorb shocks or coordinate movements that would otherwise need constant calculation. The extreme case is passive dynamic walking: in 1990 Tad McGeer built walking machines with no motors or controllers that walked steadily down a gentle slope, powered only by gravity, with their leg geometry producing a stable gait. The "controller" was built into the mechanics.

All computers use physics, of course. What distinguishes natural computation is that it uses specific physical dynamics directly, interference, chemical kinetics or mechanical resonance, instead of abstracting them away into clean digital switches. A useful engineering definition follows: a computer is a physical system whose natural dynamics have been constrained so that they implement a transformation we want. Silicon, molecules and light can all play that role. Natural systems also suggest how to make such machines robust, since they tolerate noise, component failure and imprecision in ways that digital circuits usually do not.

This view also guards against overreach. Does a hurricane compute? It has rich dynamics, but it counts as computing only if we can give a defensible mapping between its physical states, computational states and transitions, and show that the mapping does some work. Otherwise "computation" just renames weather. Natural computation does not require saying that everything computes; it can stay selective, treating some physical systems as computers because we have harnessed them and leaving others to the language of physics.

What the field has shown is that a computer need not be a box of transistors. Computation can be realized in molecules, light, water, mechanical bodies and populations of simple agents, as long as we can say precisely which function the natural dynamics implement and how to read the answer out. One physical substrate stands apart from all of these, because it follows rules that classical intuition does not: quantum systems, with superposition, entanglement and interference. Whether those properties give genuinely new computational power is the subject of the next essay.
