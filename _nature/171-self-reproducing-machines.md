---
title: 'Self-Reproducing Machines'
date: 2025-11-29
description: "Von Neumann's constructor, copier and description show how a machine can reproduce without regress, an architecture that DNA turned out to share."
permalink: /nature/171-self-reproducing-machines/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 171
tags:
   - self-reference
   - cellular-automata
   - artificial-life
   - computation
---

Can a machine build another machine like itself? At first the idea seems to lead straight into paradox. A complex machine needs a factory to build it, and the factory is more complex than the machine. What, then, builds the factory? If a machine is to build a copy of itself, it seems it must contain a complete plan of itself, including the plan, and we are back in the regress that quines escape for strings of text. The regress disappears once we see reproduction as a process carried out by a system that already exists, working in an environment that supplies materials. In the late 1940s John von Neumann turned this intuition into a precise theory, and in doing so he described the logic of biological heredity before biology had found it.

## Von Neumann's question

Von Neumann first presented the problem in a lecture at the Hixon Symposium in Pasadena in 1948 and developed it in lectures at the University of Illinois in 1949. He asked whether an artificial automaton could reproduce itself without contradiction, and he wanted an answer general enough to say something about machines, computation and living things at once. A self-reproducing system needs more than copying. Its offspring must be able to function and must also be able to reproduce in turn, so the offspring must inherit not only a body but also whatever made the parent able to reproduce.

To avoid the messy details of physical parts, he followed a suggestion from his colleague Stanislaw Ulam and worked in a **cellular automaton**: an infinite grid of cells, each in one of a finite number of states, all updated at once by the same local rule. Von Neumann's design used 29 states per cell. Machines are patterns in this grid, and the environment itself is computational. He did not finish the work before his death in 1957; Arthur Burks completed and edited it, and it appeared as *Theory of Self-Reproducing Automata* in 1966.

## Constructor, copier and description

The central idea is a **universal constructor**, a machine $$A$$ that, given a description $$D(X)$$ of any machine $$X$$ in its world, builds $$X$$:

$$A + D(X) \rightarrow X$$

If we feed $$A$$ its own description, it builds another constructor, $$A + D(A) \rightarrow A$$. But the new constructor has no description of its own, so it cannot reproduce again. Von Neumann therefore added a second machine $$B$$, a copier that duplicates any description without reading it, and a control unit $$C$$ that runs the steps in order: first let $$A$$ build a new machine from the description, then let $$B$$ copy the description, then attach the copy to the new machine. Writing the whole system as $$A + B + C$$, the cycle is

$$(A + B + C) + D(A + B + C) \rightarrow (A + B + C) + D(A + B + C)$$

and the offspring is a complete, reproducing copy of the parent.

The key insight is that the description is used in two quite different ways. During construction it is **interpreted**, read as instructions for building something. During copying it is **duplicated**, treated as an uninterpreted string of symbols. This double use is what breaks the regress: the description never has to describe itself, because it is copied rather than rebuilt. In the vocabulary of this chapter, the description is used once and mentioned once, exactly as in a quine.

## The parallel with DNA

Biology turned out to have the same architecture. DNA is copied during replication, and it is interpreted during gene expression, when its sequence is transcribed into RNA and translated into proteins. The same molecule plays both roles. Von Neumann worked out his scheme in 1948–49, several years before James Watson and Francis Crick published the double-helix structure in 1953, and long before the genetic code was cracked in the 1960s. The inherited description corresponds to the **genotype**, the constructed machine to the **phenotype**, and the phenotype contains the machinery (polymerases, ribosomes and the rest) that copies and reads the genotype. The loop closes across generations.

This also clarifies what "self-reproducing" means. No organism or machine builds its present self from nothing. An existing parent builds an offspring, so the word describes the continuity of a lineage, not spontaneous self-creation. And no reproducing system is truly self-sufficient. A cell needs nutrients and energy, a factory needs raw materials, and a digital replicator needs hardware. Self-reproduction is always a property of a system together with its environment.

## Borderline cases

Comparing other kinds of copying shows what von Neumann's architecture adds. A crystal grows by adding units that match its existing structure, so a pattern does spread, but there is no separate description and nothing like a genotype–phenotype split. Fire spreads from flame to flame without encoding anything about flames. Both show that self-propagating order can arise from simple physics, but neither supports the kind of heredity that can accumulate complexity. Viruses sit closer to the boundary. They carry a genetic description but use the host cell's machinery to build new viruses. Whether we call them self-reproducing depends on whether "self" is allowed to include the host, which shows that the category is relational.

## Fidelity, mutation and evolution

Reproduction needs reasonable accuracy, or the organisation is lost within a few generations. But perfect accuracy is not required, and it would even be a limitation. If the description can change slightly during copying, offspring can differ, some differences affect how well they reproduce, and heredity, variation and selection together produce evolution. Von Neumann was interested in exactly this. A machine that can only stamp out one fixed copy of itself is a dead end. A universal constructor can build whatever its description specifies, so a mutated description yields a different machine, and the system as a whole has a path towards growing complexity. Separating the construction machinery from the symbolic program makes the architecture programmable.

## Partial replicators and digital organisms

Real machines show how hard full self-reproduction is. A 3D printer reads a digital description and builds a physical object, but it cannot build its own electronics, motors or supply of plastic. The RepRap project, started by Adrian Bowyer at the University of Bath in 2005, designed printers that could print a large share of their own plastic parts, while the rest still had to be bought. Degrees of self-reproduction matter. A laptop cannot reproduce itself at all, yet an industrial civilisation reproduces laptops all the time. The real self-reproducing unit may be far larger than the object we first notice, and where we draw its boundary is partly a conceptual choice.

Artificial-life research studies these questions in software, looking for principles of life that do not depend on carbon chemistry. In Thomas Ray's Tierra system (1991), short machine-code programs copied themselves, mutated and competed for memory and processor time. Without being designed to, the system soon produced "parasites" that used other programs' copying code instead of carrying their own, and then hosts that resisted them. Such experiments show that evolutionary dynamics need only replication, variation and competition, not any particular substrate.

## Pattern across generations

In a reproducing system information is not just stored. A description guides construction, and the structure it builds contains the machinery that preserves and copies the description, so information takes part in a causal cycle. The offspring is not numerically the same as the parent; it is another system sharing an inherited organisation. Identity becomes a matter of lineage rather than of matter, a version of the Ship of Theseus problem stretched over generations: what persists is not the material but the pattern, whether we locate it in the genes, the form or the organisation. A self-reproducing machine is still not automatically alive, since most definitions of life also involve metabolism, self-maintenance and some degree of autonomy. What von Neumann showed is that self-reproduction needs no magic, only an architecture in which description, interpretation, copying, construction and control are kept apart and then joined in a loop. Douglas Hofstadter later built a playful version of this architecture out of strings of letters, which is the subject of the next essay.
