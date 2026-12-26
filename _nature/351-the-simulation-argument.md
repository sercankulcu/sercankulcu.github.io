---
title: 'The Simulation Argument'
date: 2026-05-28
description: "Bostrom's trilemma rests on substrate independence and anthropic counting, and a simulated world would be implemented differently, not made unreal."
permalink: /nature/351-the-simulation-argument/
chapter: 19
chapter_title: 'Reality and the Final Questions'
order: 351
tags:
   - simulation
   - reasoning
   - probability
   - reality
---

The suspicion that the world we see might not be the real one is very old. In Plato's *Republic*, prisoners chained in a cave take the shadows on the wall for reality. In his *Meditations* of 1641, Descartes imagined a powerful demon feeding him a false world, and in 1981 Hilary Putnam updated the image as a brain in a vat. Computing has added a new version: perhaps a technologically advanced civilization could run simulations detailed enough to contain conscious beings, and perhaps we are such beings. The best-known modern form of this idea is not the bare claim that we are probably simulated. It is a more careful argument, published by the philosopher Nick Bostrom in 2003 in a paper titled "Are You Living in a Computer Simulation?".

## The trilemma

It helps to separate two things. The simulation hypothesis is the claim that we live in a simulation. The simulation argument is a reasoning about future civilizations and the number of observers they might create, and its conclusion is a trilemma. In simplified form, Bostrom argues that at least one of the following must be true:

1. Almost all civilizations at our stage go extinct before they become technologically mature.
2. Almost no technologically mature civilizations are interested in running large numbers of ancestor simulations.
3. We are almost certainly living in a simulation.

An ancestor simulation is a detailed simulation of beings like the civilization's own biological ancestors, with experiences comparable to ours. The force of the argument comes from counting observers. A single mature civilization with vast computing power might run billions of simulated human lives, so simulated observers could far outnumber the original biological ones. If we write the number of real observers as $$N_R$$ and simulated observers as $$N_S$$, a simple self-sampling estimate gives

$$
P(\text{simulated})
=
\frac{N_S}{N_R+N_S}
$$

If $$N_S \gg N_R$$, this ratio approaches 1. Bostrom's point is that the only ways to avoid this conclusion are to say that civilizations rarely reach that point, which is option 1, or that they rarely choose to run such simulations, which is option 2. Popular summaries usually drop the first two branches, turning a careful conditional argument into a sensational headline. The three options are also not exclusive in practice. Civilizations might often fail, sometimes abstain and occasionally simulate; the trilemma concerns limiting proportions.

## The assumptions behind the count

The first assumption is substrate independence: that consciousness can be produced by computation and does not require biological tissue. If functionalism about the mind is true, this is plausible in principle. If something like John Searle's biological naturalism is true, a simulation might contain perfect behavioural copies with no one experiencing anything. In that case $$N_S = 0$$ for conscious simulated observers, and the argument collapses. The whole argument depends on this unresolved question about consciousness, which earlier essays in this series discussed.

The second assumption is computational feasibility. A simulation need not compute every particle in the universe; it could render only what affects its observers, using approximations and adaptive detail, as video games already do in a crude way. But conscious agents would themselves need to be simulated in fine detail, and whether this is achievable is unknown.

The first branch of the trilemma links to Robin Hanson's idea of the Great Filter, which he proposed in the 1990s to explain why we see no sign of other civilizations: some step on the way to a long-lived advanced civilization may be extremely difficult. If that filter lies ahead of us, few civilizations ever reach the stage at which they could run ancestor simulations. The argument says nothing about what the filter would be. The second branch is about choice. Being able to do something is not the same as doing it. Advanced societies might ban ancestor simulations by law, find them uninteresting, or have better uses for their computers. Ethics may be the strongest reason. If simulated beings can suffer, running a realistic simulation of human history would mean recreating wars, plagues and famines for beings who actually experience them. That would be closer to repeating the harm than to depicting it, and turning off such a world would end a whole population. A civilization that understood this might refuse to do it.

## The trouble with anthropic probability

The argument relies on anthropic reasoning, reasoning from the fact that we exist as observers of a certain kind. This is where it is most fragile. The self-sampling assumption tells us to reason as if we were a random member of the relevant class of observers, but which class is relevant? Counting all humans, all conscious beings or all human-like observers gives different ratios. This is the reference class problem. A rival principle, the self-indication assumption, gives extra weight to hypotheses that contain more observers, and it can lead to quite different conclusions. Should we count persons or individual conscious moments, given that a long life contains many more moments than a short one? If a simulation runs the same person a million times, does that make you a million times more likely to be simulated? Copies with identical memories make it unclear which one should expect to be "you", so personal identity and probability become tangled together. If infinitely many observers may exist, simple counting fails altogether and we need a measure over observers, a problem cosmologists already face with eternal inflation. These are not minor technical details. They drive the conclusion.

Simulated civilizations might also run their own simulations, producing a stack of worlds within worlds. Each level would have fewer resources than the one above it, so deeper levels might be cruder or smaller, but the possibility makes the counting even harder. The universe at the bottom, the one containing the original hardware, is usually called base reality. If the stack did go on forever, the regress would be uncomfortable, but nothing requires it. There could simply be a base level.

## Could we ever tell?

If a simulation reproduced every observation perfectly, no evidence from inside could distinguish it from base reality, which is the same problem as brain-in-a-vat scepticism. Physicists have nonetheless suggested possible signatures. In 2012 Silas Beane, Zohreh Davoudi and Martin Savage proposed that a universe computed on a lattice, as particle physicists simulate the strong force today, might leave traces in the directions of the highest-energy cosmic rays. No accepted evidence of this or any other kind shows that our universe is simulated.

Many popular "clues" do not survive scrutiny. A discrete spacetime would not imply software, since a fundamental physical theory could simply be discrete. Treating the speed of light as the simulation's processing limit ignores the fact that relativity already explains it as an invariant feature of spacetime. The Planck length marks the scale at which quantum gravity is expected to matter; it is not known to be a pixel size. Describing quantum measurement as the universe "rendering only when observed" is an analogy, not a deduction, and quantum mechanics does not imply computer graphics. Stories about "glitches in reality" are anecdotes better explained by memory errors and coincidence. And if every possible observation can be explained as "the simulator programmed it that way", the hypothesis becomes unfalsifiable. It would become scientific only if a specific version predicted specific deviations we could look for.

A Bayesian framing makes the difficulty precise:

$$
P(\text{simulation} \mid \text{evidence})
\propto
P(\text{evidence} \mid \text{simulation})
P(\text{simulation})
$$

The prior is deeply uncertain, since we have no record of how often universes are base universes. The likelihood $$P(E \mid \text{simulation})$$ is just as hard to specify, because a simulator could choose to make almost any world, and a hypothesis that predicts everything predicts very little. Ockham's razor seems to favour ordinary physical reality, since the simulation hypothesis adds an outer universe, simulators and their motives. A defender can reply that simple computational rules might generate our complex universe, so the comparison is less clear than it looks. The simulation idea also resembles some arguments for a creator, and apparent fine-tuning could be read as a simulator's choice. But fine-tuning is equally compatible with a multiverse and selection effects, and the simulators would be finite technological beings, not gods. Deliberately deceptive simulators are possible in principle, which leads to extreme scepticism, but possibility is not probability.

## Simulated is not unreal

The idea is often pictured, as in *The Matrix*, as a fake world set against a real one. Philosophically, the contrast is weaker than it seems. If we live in a simulation, pain still hurts and relationships still matter. Our world would be implemented differently from how we assumed, not nonexistent. A virtual machine is a real computational process, and its files are real within it. A simulated world would be grounded in some other physical system, and, as [the previous essay](/nature/350-are-wholes-as-real-as-their-parts/) argued about wholes and parts, dependence does not imply illusion. The regularities we discover would still be our physics, and science would remain valid at our level even if the ontology beneath it changed. Free will would also be no worse off. If compatibilism is true, an agent in a deterministic simulation can be free in the same way as an agent in a deterministic physical universe. Running on software does not by itself remove agency.

Bostrom's argument therefore does not show that we are simulated. It shows that, if mature civilizations create huge numbers of conscious simulations, simulated observers would dominate the reference class, and that rejecting this requires accepting one of the other two branches. We do not know how likely civilizations are to reach maturity, what computing power they would have, or what their ethics would be, and we have no agreement on how to choose reference classes or weigh observers. Confident numbers are premature. The argument's real value may be the questions it forces together about consciousness, computation, identity and probability. Whether any evidence could actually settle the matter is far from clear, and that is a reason to hold the conclusion lightly.
