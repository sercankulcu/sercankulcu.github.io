---
title: 'Can Computation Explain Nature?'
date: 2026-02-08
description: "Prediction, simulation and explanation come apart; models need verification and validation, and explain when they reveal mechanisms, as Reynolds's boids do."
permalink: /nature/242-can-computation-explain-nature/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 242
tags:
   - models
   - simulation
   - philosophy-of-computation
---

We simulate climate, galaxies, molecules, epidemics and even small pieces of brains, and the results are often astonishingly good. It is tempting to conclude that computation can explain everything. But running a model, predicting an outcome and explaining why it happens are three different achievements. This essay is about the gap between them. Earlier essays asked whether the universe itself computes; here the question is narrower and more practical: when a computer model succeeds, what exactly have we understood?

## Prediction and Explanation Come Apart

An explanation should tell us more than what happens. It should show the structure behind the event: what depends on what, through which mechanism, and why. Prediction and explanation can separate in both directions. A machine-learning model may forecast which patients will be readmitted to hospital with impressive accuracy while giving us no idea why; the prediction succeeds, but nothing has been explained. In the other direction, the theory of chaos explains perfectly well why weather is sensitive to small disturbances, which is exactly why we cannot predict the exact state of the atmosphere a month ahead. We understand the reason for our ignorance without being able to remove it.

Consider a thought experiment. Suppose a simulation tracked every molecule in a tornado and reproduced its path perfectly. It would predict flawlessly, yet a meteorologist would still find a description in terms of pressure, vorticity and convection more illuminating. The molecular trace contains everything and explains almost nothing, because a trillion-step record cannot be held in a human mind. Explanation is partly epistemic: it must help someone organize knowledge and see dependencies. This is also why interpretability has become an important topic in machine learning. Scientists do not only want an accurate model; they want the variables that matter, the causal relations among them and a simplified mechanism they can reason with.

## A Simulation Is an Experiment on a Model

A computational model specifies a way to represent states, rules for how those states change, and parameters. Running it reveals consequences that are hidden from pen-and-paper mathematics, which is why simulation is often called a third method of science alongside theory and experiment. But a simulation is an experiment on the model, not on nature. If the model leaves out an important mechanism, the simulation can be precise and wrong at the same time.

Computational scientists therefore distinguish two questions. **Verification** asks whether we solved the equations or implemented the model correctly. **Validation** asks whether the model adequately represents the real system, which can only be settled by comparing its output with observations and experiments. A perfectly verified bad model is still bad science. Because simulations produce exact-looking numbers and convincing images, they can create false confidence; the precision of the output says nothing about the accuracy of the assumptions.

This is also why computation replaces neither theory nor experiment. A simulation needs equations, rules, parameters and initial conditions, and theory decides what is simulated. Computation amplifies theory by exploring consequences too complicated for closed-form analysis. Experiment, in turn, anchors the model to the physical world. Without it, a simulation can become an internally consistent fictional universe.

## When Computational Models Do Explain

None of this means computation cannot explain. A model becomes explanatory when it identifies how states causally transform, rather than simply mapping inputs to outputs. One of its great strengths is support for counterfactual questions: what would happen if this parameter changed, if this connection were cut, if this species disappeared? A good computational model lets us intervene and rerun the world, which is close to what explanation means on many philosophical accounts. Running equations alone does not give causal meaning, though; we still need assumptions about which variables can be intervened on and how they depend on each other, since correlation is not enough.

Computation is especially good at showing how simple local rules produce complex global behavior. Craig Reynolds's "boids" model of 1987 showed that a flock-like pattern appears when each simulated bird follows only three rules: avoid crowding, match neighbors' heading, and stay close to the group. Such a model explains flocking in a real sense, because it shows that no leader or global plan is needed. Cellular automata make the same point. Still, a model of this kind must be justified empirically before we claim that real birds or real physical systems work this way.

Computational explanation also has a characteristic level. It often answers the question "what function is being performed?": estimating depth from two eyes, keeping body temperature stable, selecting an action. David Marr's framework, discussed in more detail in [the essay on information processing](/nature/226-information-processing/), separates three levels: the computational level (what problem is solved and why), the algorithmic level (what representations and procedures are used), and the implementation level (how it is physically realized). Because the same algorithm can run on silicon, on mechanical relays or, in principle, on neurons, the computational description has some independence from the material. This multiple realizability is why the higher-level account often stays useful even when, in principle, everything could be reduced to physics.

## Where the Computational Story Runs Out

In physics, computation adds something but does not replace equations and causal laws. Complexity theory can tell us whether a prediction is tractable, and information theory reveals constraints such as the minimum energy cost of erasing a bit, but the explanations themselves remain physical. In biology, computational models clarify gene regulation, neural processing and collective behavior, yet life also involves metabolism, mechanics and evolution, and a purely computational story is likely to be incomplete. Evolutionary algorithms capture the core logic of variation and selection, but real evolution includes historical accident, ecological interaction and developmental constraints. The abstraction is useful precisely because it leaves out detail, and that same omission limits it. For the mind, the computational theory says that cognition is computation over representations. It explains some capacities elegantly, but whether meaning and consciousness reduce to computation is still disputed, and later essays take that question up directly.

Two popular ideas deserve caution. The first is that explanation is compression: a short program that generates a pattern explains it, which links explanation to algorithmic information theory. There is something right in this, but the shortest description is not always the most illuminating one. The second is computational irreducibility, Stephen Wolfram's term for systems whose future state can only be found by running every step. If that is the case, a model may reproduce behavior without compressing it, and it is unclear whether mere replay counts as explanation. Perhaps partly, but explanation usually seeks something more general than a replay.

Formal limits remain too. Computability theory shows that some questions about computational systems are undecidable, so even if nature were entirely computational, not everything about it could be computed. And not everything computable can be understood: a huge calculation, like the computer-assisted proof of the four colour theorem in 1976, can deliver an answer that has no short conceptual account. Calculation can outrun understanding. Universality does not help here either. A universal computer can simulate any computable process, but running a model of a domain is not the same as explaining that domain.

So can computation explain nature? It can, when it reveals mechanisms, representations, causal structure, emergent behavior or limits on what is possible. In those cases it works like a new kind of microscope, letting us see into systems where many interactions, nonlinear dynamics and randomness defeat ordinary intuition. What it cannot do is turn simulation into understanding automatically. A computational model is a map that chooses variables, scales and rules, and even a very accurate map is not the territory. Whether nature is computational at its root remains open, and we should not assume that conclusion in order to use the tool.

This brings Part XIII to a close. We have moved from what computation is, through algorithms, computability and complexity, to biological, quantum and physical views of computation. One physical system seems more closely connected to computation than any other, and it produces perception, memory, action and perhaps the mind itself. If computation can explain anything in nature beyond metaphor, the brain is where the claim will be tested hardest.
