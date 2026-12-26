---
title: 'Phase Transitions and Criticality'
date: 2025-09-19
description: "Boiling water, magnets and critical points introduce order parameters, symmetry breaking and universality, which Wilson's renormalization group explains."
permalink: /nature/100-phase-transitions-and-criticality/
chapter: 6
chapter_title: 'Reductionism, Emergence, and Complexity'
order: 100
tags:
   - phase-transitions
   - universality
   - emergence
   - physics
---

Heat a pan of water and nothing dramatic happens for a while. Then, at 100 °C under normal atmospheric pressure, the liquid starts turning into gas. Heat an iron magnet past about 770 °C and it suddenly loses its magnetism. Cool certain metals close to absolute zero and their electrical resistance vanishes. In each case the molecules or atoms are the same before and after. What changes is their collective state. These sudden reorganizations are **phase transitions**, and they are among the clearest examples of emergence in all of science, because large-scale order appears or disappears as a result of many small interactions.

## Phases and Order

A **phase** is a regime of matter with stable large-scale properties. Solid, liquid and gas are the familiar ones, but physics also recognizes ferromagnetic, superconducting, superfluid and topological phases, among others. Water molecules are H₂O in ice, in liquid water and in steam, yet these phases differ in density, rigidity, flow and heat capacity. The difference lies entirely in how the molecules are arranged and how they move together. A phase is defined by collective organization, not by what the material is made of.

Physicists describe many phases with an **order parameter**, a quantity that is zero in the disordered phase and nonzero in the ordered one. For a magnet it is the magnetization. Above a critical temperature, called the Curie temperature, the tiny magnetic moments of the atoms point in random directions and cancel out. Below it, they line up and the material as a whole becomes magnetic. A single macroscopic number arises from an enormous number of local degrees of freedom.

Many transitions also involve **spontaneous symmetry breaking**. The laws governing a magnet treat every direction equally, so nothing in the laws prefers north over south. Yet when the magnet cools, its moments must line up in *some* direction, and they choose one. The laws remain symmetric; the state the system settles into does not. A pencil balanced on its tip is a simple picture of the same idea: the situation is symmetric until the pencil falls, and then it points one way.

## Abrupt and Continuous Transitions

Transitions come in two broad kinds. In a **first-order transition**, properties change by a jump. Boiling water at fixed pressure is the standard example: the density drops sharply from liquid to vapor, and turning a kilogram of boiling water into steam takes about 2,260 kilojoules of latent heat without raising its temperature at all. Near such a transition two phases can coexist, as bubbles of steam do in a boiling pan.

In a **continuous** or **second-order transition**, the order parameter grows smoothly from zero, but something else becomes dramatic: fluctuations. As the system approaches its **critical point**, regions of one phase and the other appear at every size. Water itself has such a point. At about 374 °C and 22 megapascals (roughly 218 times atmospheric pressure) the difference between liquid and gas disappears, and above it there is only a single fluid. Carbon dioxide, whose critical point Thomas Andrews mapped in 1869, has its critical temperature near 31 °C, and close to that point the clear fluid turns milky. This **critical opalescence** happens because density fluctuations grow to the size of light wavelengths and scatter light.

The key quantity is the **correlation length** $$\xi$$, roughly the distance over which one part of the material "feels" another. Normally it is tiny, a few molecular spacings. Near the critical temperature $$T_c$$ it grows as

$$\xi \propto \lvert T - T_c \rvert^{-\nu},$$

and in an ideal infinite system it diverges at $$T_c$$ itself. Microscopic fluctuations become macroscopic. At this point the system has no characteristic size: clusters of all sizes appear, and a picture of the material looks statistically the same at different magnifications. This **scale invariance** links criticality to fractals, [which a later essay explores](/nature/117-fractals-self-similarity-and-scale-invariance/).

## Universality and Critical Exponents

The most surprising discovery about critical points is **universality**. Below the critical temperature of a magnet, the magnetization vanishes as a power of the distance from that temperature:

$$M \propto (T_c - T)^{\beta}.$$

The density difference between liquid and gas near the critical point of a fluid follows the same kind of law, with the same structure. Numbers such as $$\beta$$ and $$\nu$$ are called **critical exponents**, and the remarkable fact is that they come out the same for very different systems. Simple uniaxial magnets and the liquid-gas transition of water or carbon dioxide share $$\beta \approx 0.33$$, even though one involves electron spins and the other involves molecules colliding. The exactly solvable two-dimensional Ising model, a grid of spins that can point only up or down, gives $$\beta = 1/8$$. Simple averaging arguments, known as mean-field theory, predict $$\beta = 1/2$$, and the failure of that prediction in real three-dimensional systems was one of the puzzles that led to modern theory.

Systems are grouped into **universality classes** according to a few broad features: the dimension of space, the symmetry of the order parameter and the range of the interactions. Within a class, the critical exponents are identical. The large-scale behavior depends on these general features rather than on chemical composition, atomic structure or any other detail. This is one of the strongest forms of emergent autonomy that science knows.

The explanation came from the **renormalization group**, developed by Kenneth Wilson in the early 1970s and recognized with the 1982 Nobel Prize in Physics. The idea, which built on Leo Kadanoff's work of 1966, can be pictured as repeated coarse-graining. Replace each small block of spins with a single averaged spin, then repeat with blocks of blocks. At each step, fine detail disappears. Some parameters shrink in importance with every step, while a few grow and come to dominate. Different microscopic models can flow toward the same large-scale description, called a fixed point, and every model that flows to the same fixed point shares the same exponents. The theory does not just observe universality; it shows why microscopic details must stop mattering.

## Beyond Physics, With Care

Near a critical point, a system also takes longer and longer to recover from a disturbance, an effect called **critical slowing down**. Ecologists and climate scientists, following work such as Marten Scheffer and colleagues' 2009 review in *Nature*, have studied whether rising sluggishness and growing fluctuations might warn of approaching tipping points in lakes, ecosystems or the climate. The idea is promising, but transferring a concept from physics to such systems requires evidence for each case.

Some threshold phenomena outside physics are genuine phase transitions in the mathematical sense. In **percolation theory**, links are added at random to a lattice or network. Below a threshold, clusters stay small; above it, a giant connected cluster suddenly spans the system. For bonds on an infinite square grid the threshold is exactly one half. In a random network, a giant component appears once the average node has more than one connection. Epidemics behave similarly: if each infected person infects on average fewer than one other person, outbreaks die out, and above that threshold large epidemics become possible. The details depend on how a population is structured, but the shift between two collective regimes is real.

Some researchers have gone further and proposed that living systems operate near critical points. In 2003 John Beggs and Dietmar Plenz reported "neuronal avalanches" in slices of rat brain tissue, bursts of activity whose sizes followed a power law, as criticality would predict. Similar claims have been made for gene regulation and for flocks of birds. The appeal is clear: a critical system balances stability and sensitivity, being neither frozen nor chaotic, and can coordinate responses over long distances. But the evidence differs from system to system, and power laws can arise in other ways. The popular phrase that life exists "at the edge of chaos" is useful in specific models and misleading as a general slogan. A concept loses its value when it becomes a metaphor without measurement.

Phase transitions show why scale matters. At the microscopic level we see only local interactions between neighbors. At the macroscopic level we see phases, critical points and universal exponents, regularities invisible from the standpoint of one particle. Nothing in a phase transition violates the underlying physics, yet the most powerful explanations appear only after changing scale. Higher-level science here is both fully grounded and genuinely autonomous, and the renormalization group shows exactly how both can be true at once.
