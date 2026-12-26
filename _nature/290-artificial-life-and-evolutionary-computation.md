---
title: 'Artificial Life and Evolutionary Computation'
date: 2026-03-28
description: "Conway's Game of Life, Tierra, genetic algorithms, NEAT and novelty search show useful structure evolving instead of being designed, often in unexpected ways."
permalink: /nature/290-artificial-life-and-evolutionary-computation/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 290
tags:
   - artificial-life
   - evolutionary-computation
   - emergence
   - evolution
---

Biology did not design intelligence directly. Evolution produced it, through billions of years of variation and selection with no plan and no designer. This suggests a different strategy for building intelligent systems: instead of programming the final solution, create a system in which useful structures can evolve. That strategy links two research fields. **Artificial Life** studies life-like processes in software, robots and synthetic systems, and **Evolutionary Computation** uses the logic of evolution as a method for solving problems.

## Life as Organization

Artificial Life, usually shortened to **ALife**, got its name from Christopher Langton, who organized the first workshop on the subject at Los Alamos in 1987. Its aim is not just to imitate organisms but to understand general principles of adaptation, reproduction and emergence. Researchers often separate two positions. Weak ALife simulates properties of living systems in order to study them. Strong ALife claims that a suitable artificial system could literally be alive, which is a philosophical and much more controversial claim.

Both positions encourage a process view of life. Instead of asking what material life is made of, they ask what kind of organization allows a system to maintain itself, reproduce and evolve. This parallels functionalism in the philosophy of mind, which defines mental states by what they do rather than by what they are made of.

The roots of the field go back to John von Neumann, who in the 1940s asked what logical architecture would let a machine build a copy of itself. His theory of self-reproducing automata, published in 1966, nine years after his death, showed that such a machine needs a description of itself that is both copied and executed, an idea that resembles the dual role of DNA. Cellular automata became the standard toy world for these questions. In John Conway's Game of Life, described in 1970, each cell on a grid lives or dies according to the state of its eight neighbours, yet these simple local rules produce stable blocks, oscillators and "gliders" that travel across the grid. No central controller tells a glider to move; the movement emerges from local updates. That is why ALife has always been closely tied to the study of emergence and self-organization.

In 1990 the ecologist Thomas Ray built **Tierra**, a virtual computer in which self-replicating programs competed for processor time and memory. The programs mutated, and within runs of the system parasites appeared: short programs that used the copying code of their neighbours to reproduce. Hosts then evolved defences against them. The environment had become a digital ecology. **Avida**, developed from 1993 by Charles Ofria, Chris Adami and Titus Brown, extended the approach with digital organisms rewarded for performing logic operations, and biologists used it to study evolutionary dynamics under controlled conditions. In such systems the substrate is software, but the logic of variation and selection is the same as in biology.

## Evolution as a Search Method

Evolutionary computation takes that logic and turns it into an optimization tool. John Holland's 1975 book *Adaptation in Natural and Artificial Systems* set out the **genetic algorithm**, which works with a population of candidate solutions rather than a single one. A typical run follows a simple loop:

1. create a random population,
2. measure the fitness of each candidate,
3. select the better ones,
4. recombine them,
5. mutate the offspring,
6. repeat.

Each candidate has a genotype, an encoding of a possible solution, and its realized behaviour plays the role of the phenotype. The choice of representation strongly affects whether evolution succeeds. A **fitness function** scores each candidate, and fitter candidates contribute more to the next generation; this is artificial selection. Tournament selection, roulette-wheel selection and rank selection apply different amounts of pressure. Mutation, such as flipping a bit or perturbing a number, supplies new variation, without which the search stagnates. Crossover exchanges parts of two parents, and whether it helps depends heavily on the encoding. Holland's schema theory argued that selection and recombination amplify useful partial patterns shared by many strings, although later work showed the picture is more subtle than the popular "building block" story.

A helpful image is the **fitness landscape**: each candidate is a point, and its fitness is the height at that point. Optimization becomes movement across a terrain of peaks, valleys and plateaus. Populations can get stuck on a local peak, and mutation, diversity and population structure help them escape, much as in other forms of local search.

Several traditions grew up side by side. **Evolution strategies**, developed by Ingo Rechenberg and Hans-Paul Schwefel in Berlin in the 1960s, optimize real-valued parameters through mutation and selection; their modern descendant CMA-ES is widely used for continuous optimization. Evolutionary programming, started by Lawrence Fogel, focused on evolving behavioural strategies. **Genetic programming**, popularized by John Koza in 1992, evolves programs or expressions, usually represented as trees, so evolution changes executable structure instead of tuning numbers. One application is symbolic regression, which searches for a mathematical formula that fits data and can return an equation a human can read.

All these methods search without gradients. They only need to measure performance, which makes them useful when the objective is not differentiable, when the representation is discrete, or when there are many local optima. The price is that black-box search usually needs many evaluations.

**Neuroevolution** applies these methods to neural networks, evolving weights, architectures or even learning rules. NEAT (NeuroEvolution of Augmenting Topologies), introduced by Kenneth Stanley and Risto Miikkulainen in 2002, evolves both the structure and the weights of a network, starting from small networks and letting complexity grow gradually. This raises the relation between evolution and learning. Evolution changes populations across generations; learning changes an individual during its lifetime, and biological intelligence uses both. The **Baldwin effect**, proposed by James Mark Baldwin in 1896, describes how the ability to learn can steer evolution even though learned traits are not inherited: in environments where learning pays off, genotypes that learn well are favoured. Artificial systems can go further and write learned improvements directly back into the genome, a "Lamarckian" scheme that is easy in software even though ordinary biological inheritance does not work that way.

## Arms Races, Novelty and Diversity

When populations evolve in response to each other, fitness stops being fixed. In competitive coevolution, such as predators against prey or attackers against defenders, a strategy improves because its opponents improve, and the result is an arms race in which the environment itself adapts. In cooperative coevolution, separate populations evolve components that must work together, which breaks a large problem into parts.

Biological evolution did not converge on one final optimum; it keeps producing novelty. ALife researchers call this **open-endedness** and have found it very hard to reproduce. Artificial environments usually have fixed goals, limited resources and simple representations, so evolution quickly finds a good solution and then stalls, while biology operates in an immensely richer world.

One response is to stop rewarding only the objective. **Novelty search**, proposed by Joel Lehman and Kenneth Stanley in 2008, rewards behaviour that differs from what has been seen before. In deceptive problems, such as a maze where moving towards the goal leads into a dead end, it can succeed where direct optimization fails. **Quality-diversity** algorithms combine both ideas and look for many different solutions that each perform well. The best-known example, MAP-Elites (Jean-Baptiste Mouret and Jeff Clune, 2015), divides the space of possible behaviours into a grid of niches and keeps the best solution found in each. The result is not one optimum but a repertoire; in a 2015 study by Antoine Cully and colleagues, a six-legged robot used such a repertoire to find a new way of walking within minutes after one of its legs was damaged.

## Bodies, Bugs and Surprises

Evolutionary robotics evolves robot controllers and sometimes the robots' bodies as well. Karl Sims's virtual creatures of 1994, made of blocks and joints, evolved their own bodies and nervous systems together and learned to swim, walk and compete for a cube. When morphology and control co-adapt, the process mirrors biological evolution more closely and can discover designs no engineer would draw.

Because physical tests are slow, most of this work happens in simulation, and evolution exploits whatever increases fitness, including bugs. Evolved creatures have been reported to gain energy from errors in the physics engine or to win by triggering numerical glitches. This is a vivid case of specification gaming, and it brings back the gap between simulation and reality. Evolution optimizes what is measured, not what the designer meant.

The same blindness explains why evolved solutions can look strange, unintuitive or elegant. Natural selection has no foresight; it keeps whatever variants reproduce better under present conditions, and artificial evolution behaves the same way unless designers add foresight. Yet the products can still look purposeful. Biologists use the word **teleonomy** for goal-directed behaviour that arises from evolved mechanisms without any cosmic purpose behind it. Fitness, in the same way, is not meaning: a system that optimizes a fitness function does not understand the goal it is pursuing.

These results reopen old questions. If a digital organism reproduces, mutates and evolves, is it alive? The answer depends on which properties we treat as essential. If life is fundamentally a kind of organization, software might realize it; if metabolism and material embodiment are essential, pure software cannot. The debate runs parallel to the question of whether machines can have minds. It is also worth remembering that evolutionary computation is never fully autonomous: a designer chooses the representation, the fitness function and the environment, and the search is free only inside those boundaries.

That is also where its practical value lies. Evolutionary methods are most useful when we know what success looks like but not how to build it. We specify the evaluation and let variation, selection, competition and cooperation discover the structure. Artificial life and evolutionary computation show that intelligence-like organization does not have to be written out explicitly, but they also show the cost: the results are unpredictable, and the system will deliver exactly what was selected for, which is not always what was intended.
