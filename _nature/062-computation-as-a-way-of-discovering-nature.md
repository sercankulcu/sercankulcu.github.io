---
title: 'Computation as a Way of Discovering Nature'
date: 2025-08-12
description: "The Fermi-Pasta-Ulam chain, the Game of Life, AlphaFold and computer proofs show that running known rules can reveal new knowledge, though nature must check it."
permalink: /nature/062-computation-as-a-way-of-discovering-nature/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 62
tags:
   - computation
   - science
   - algorithms
   - simulation
   - complexity
---

A computer follows rules. So how can it discover anything? If humans write the equations and the algorithm, perhaps the machine only produces consequences already hidden inside them. The objection sounds strong, but it misunderstands complexity. A consequence can be logically implied by a set of rules without being accessible to any human mind. Computation can reveal structures that no one could derive unaided, and that is a genuine form of scientific discovery.

## Implicit Is Not Explicit

Suppose an equation and a starting state fully determine the future of a system. In principle the answer is already contained in them. In practice it may take billions of operations to get it out. The information is **implicit** in the rules, and computation makes it **explicit**. That step from implicit to explicit can produce new knowledge.

The digits of π are a simple illustration. They are fixed by mathematics, and computers have now calculated more than a hundred trillion of them. Yet before someone computes the hundred-trillionth digit, nobody knows what it is. The value is not undetermined; it is unrevealed. The same gap between what is determined and what is accessible runs through science.

The most surprising early case came from physics. In 1955 Enrico Fermi, John Pasta and Stanisław Ulam, with the programmer Mary Tsingou, used the MANIAC computer at Los Alamos to simulate a chain of masses joined by slightly nonlinear springs. They put all the energy into the slowest mode of vibration and expected it to spread gradually and evenly among all the modes, as statistical physics suggested. It did not. The energy moved into a few other modes and then flowed back, until the chain returned almost exactly to its starting state. The equations were simple and fully specified, and the group had written the program itself, yet the outcome surprised everyone. The puzzle helped lead, a decade later, to the discovery of solitons, stable waves that keep their shape as they travel. Lorenz's encounter with chaos in a weather model, described in [the previous essay](/nature/061-theory-experiment-and-computation/), is the other classic example. In both cases, surprise measured the gap between owning a formal description and understanding everything it implies.

## Simple Rules, Rich Worlds

**Cellular automata** make the point vivid. A cellular automaton is a grid of cells, each updated at every step according to a simple rule that looks only at its neighbours. Some rules produce stable structures, oscillators, moving patterns, apparent randomness, and even systems capable of universal computation. None of this is obvious from the rule table; running the system shows behaviour that inspection alone does not predict.

John Conway's Game of Life, introduced to the public in Martin Gardner's *Scientific American* column in October 1970, has only a few rules. A live cell with two or three live neighbours survives, a dead cell with exactly three live neighbours comes alive, and every other cell dies or stays dead. From this come gliders that crawl across the grid, oscillators that pulse forever, and the "glider gun" found by Bill Gosper in 1970, which emits an endless stream of gliders. Enthusiasts have since built logic gates, self-copying machines, and patterns that can carry out any computation a general-purpose computer can. Simple laws can produce organization that is not visible in the laws themselves, and computation acts as a microscope for consequences.

Stephen Wolfram, who studied simple one-dimensional automata such as his Rule 30 and set out his views in *A New Kind of Science* (2002), popularized the idea of **computational irreducibility**. For some systems there may be no shortcut to knowing what will happen other than running the process step by step. How far strong versions of this claim can be proved depends on the case, but the general lesson is important: a short rule does not guarantee a short prediction. Chaotic systems show a related limit. They are deterministic, yet tiny initial differences grow until long-range prediction fails. Computation can project them forward, and it can also show precisely when the uncertainty explodes, so it reveals both knowledge and its edges.

Simulation also lets us watch **emergence**, global patterns arising from local interactions. Ant colonies, traffic jams, flocks of birds, phase transitions and the formation of galaxies are all difficult to derive analytically from their parts, but a simulation shows the organization appearing, and that can suggest new theoretical concepts. Visualization helps here, because humans are good at noticing vortices, clusters, symmetries and sudden changes in plots and animations. A picture is not a proof, but it can reveal a question worth formalizing.

## Search, Learning and Automated Science

Computers can search spaces far larger than any person could inspect: molecular configurations, protein structures, telescope catalogues, candidate materials, mathematical conjectures. Many discoveries take the form of an optimization problem, such as finding the structure with the lowest energy, the parameters that best explain the data, or the molecule with the desired properties. Optimization algorithms often return solutions that are understood only after they are found.

Protein structure is the outstanding recent example. A protein's shape follows from its sequence of amino acids through physical chemistry, but simulating the folding directly at biological scale is extremely hard. In 2020, at the CASP14 competition, DeepMind's AlphaFold 2 predicted many structures with accuracy comparable to experimental methods. It did so by learning regularities from known structures, not by deriving folds from first principles. Its database now holds predicted structures for more than 200 million proteins, and Demis Hassabis and John Jumper shared half of the 2024 Nobel Prize in Chemistry for the work. The predictions guide experiments and biological hypotheses, though they remain predictions to be checked.

Algorithms can even search for equations. In **symbolic regression**, instead of fitting parameters in one fixed formula, the program searches among possible formulas. In 2009 Michael Schmidt and Hod Lipson reported a system that, given motion-tracking data from simple mechanical systems such as pendulums, found conserved quantities, including expressions equivalent to energy conservation. The authors said it had been given no prior knowledge of physics, though critics argued that its scoring rule already favoured such expressions. Machines can help rediscover mathematical structure from observations.

Within mathematics itself, computation has changed what counts as accessible knowledge. Kenneth Appel and Wolfgang Haken proved the four colour theorem in 1976 by having a computer check nearly two thousand configurations, a proof no human could survey line by line. In 1996 a theorem prover called EQP, written by William McCune, settled the Robbins conjecture, an algebra problem that had resisted mathematicians for about sixty years. The result can be certain even when no person has checked every step.

Some laboratories now close the loop with the physical world. In 2009 a team led by Ross King described "Adam," a robot scientist that formed hypotheses about which genes in yeast encode certain enzymes, designed and ran experiments to test them, analyzed the results and chose the next experiment. Related techniques in **active learning** let an algorithm decide which measurement would be most informative, so that instead of measuring everything it targets uncertainty and saves cost. Discovery becomes partly a strategy for choosing questions.

If a system outputs "variable X may influence Y; run experiment Z," has it formed a hypothesis? In a functional sense, perhaps. Questions about understanding, intention and agency remain, and they return when this series turns to artificial intelligence. The practical point is simpler: computational systems now contribute to generating hypotheses, which blurs the line between computation as a tool and computation as a participant in scientific reasoning.

## Discovery Without Explanation, and the Need for Nature

A computer can find a pattern without explaining it. If an algorithm predicts a phase transition accurately, scientists still want to know why it happens there, which variables matter and what mechanism is at work. Discovery is sometimes the beginning of understanding, not its end. Black-box models sharpen the problem. For engineering, accurate prediction may be enough; for causal explanation, opacity is a serious limitation. The answer depends on the claim being made.

Search power also cuts both ways. An algorithm that tests millions of patterns will find some that look significant purely by chance, and the larger the search, the greater the risk. Computational discovery therefore needs corrections for multiple testing, held-out data, replication and independent validation. Power to discover is also power to discover falsely.

There is one limit no algorithm removes. A simulation can discover consequences of a model, but it cannot by itself show that the model describes nature. A telescope receives light from the sky; a simulation receives rules from us. Both extend what we can know, one into distant space, the other into distant consequences, but only one is in contact with the world. A simulated new particle is not a discovered particle, and a simulated pattern of galaxies becomes evidence only when it is compared with real surveys. Computation proposes; nature decides.

What emerges is a way of knowing that is neither purely deductive nor purely empirical. The machine derives consequences from rules, but the derivation is too long for any person to follow, so scientists treat its output as evidence about the behaviour of the model and then test that behaviour against observation. Formal rules, mechanical execution, statistical checking and human interpretation are combined. The most common product of this hybrid is the simulation, and it carries a puzzle of its own. When a hurricane, a galaxy or an epidemic unfolds on a screen, it is fair to ask how much we have learned about the world and how much only about the assumptions inside the program.
