---
title: 'Computation in Living Systems'
date: 2026-01-29
description: "The lac operon, noisy gene networks, neurons, immune selection, ants and slime moulds show computation in life, and where calling DNA a program fails."
permalink: /nature/232-computation-in-living-systems/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 232
tags:
   - biological-information
   - information-processing
   - computation
---

A bacterium swimming in a drop of water senses the chemicals around it, weighs several signals at once, switches genes on and off, repairs damage to its DNA and eventually divides. These processes look strikingly computational. But calling life a computer can either clarify biology or flatten it into a slogan. The question worth asking is a precise one: in what sense, if any, do living systems compute, and where does the comparison stop being useful?

## Logic in the Cell

A cell is a physical system with internal states, inputs, outputs and feedback loops, and its state changes through chemical reactions. That alone resembles computation, but resemblance is cheap; a stone heating in the sun also has inputs and changing states. The case becomes stronger when we look at how cells handle signals. A receptor on the cell surface binds a molecule, which triggers a cascade of protein modifications inside. The cascade can activate enzymes, change which genes are read or alter metabolism. Information about the environment is turned into internal action, often with amplification at each step.

The classic example is the **lac operon** of the gut bacterium *Escherichia coli*, described by François Jacob and Jacques Monod in 1961, work that earned them a share of the 1965 Nobel Prize. The operon is a group of genes for digesting lactose. They are switched on strongly only when lactose is present and glucose, the bacterium's preferred food, is scarce. Lactose removes a repressor protein from the DNA, while low glucose allows an activator protein to bind. In logical terms the cell computes something close to

$$
A \land \neg B
$$

with A standing for "lactose present" and B for "glucose present". The analogy is not just poetic; it can be measured and modelled precisely.

Genes regulate other genes, so cells contain whole **gene regulatory networks** of activation, repression and feedback. Such networks can implement switches that flip between two stable states, oscillators that keep time and memory-like states that persist after a signal has gone. Negative feedback stabilizes a quantity; positive feedback creates switching and amplification. Biologists sometimes model these networks with Boolean variables, each gene simply ON or OFF, and such models can reveal the logic of a network. But concentrations in a real cell vary continuously, and reaction rates depend on binding strengths and kinetics, so differential equations often describe them better. Biological computation is frequently closer to analog than digital.

It is also noisy. A single cell may contain only a handful of copies of a particular regulatory protein, so random molecular collisions matter. In 2002 Michael Elowitz and colleagues showed this directly by putting two copies of the same gene, tagged with different fluorescent colours, into *E. coli*: genetically identical cells glowed in visibly different mixtures. Cells must work despite such fluctuations, and they do so through redundancy, averaging and feedback rather than exact digital states. Homeostasis, which keeps body temperature, pH and blood glucose within viable ranges, is control computation built into physiology. It resembles fault-tolerant engineering, except that evolution, not an engineer, produced it.

## Neurons, Immunity and Collective Behaviour

Nervous systems are the obvious case of biological computation. Neurons receive signals, integrate them and fire spikes, and networks of neurons turn sensory input into perception, memory and action. Even so, neural computation differs from conventional software. Information can be carried by firing rate, by the precise timing of spikes or by patterns across whole populations, and there is no single universal neural code. Behaviour also depends on the body and the world: walking relies on neural control, but also on the mechanics of the legs, gravity and feedback from the ground, so part of the work is done by physical dynamics. This is sometimes called [morphological computation](/nature/233-natural-computation/).

The immune system is a different kind of computer, with no centre at all. It detects molecular patterns, distinguishes threats from the body's own tissue, remembers earlier infections and adapts. According to the clonal selection theory proposed by Frank Macfarlane Burnet in 1957, the body produces an enormous variety of immune cells with different receptors, and those that happen to recognize an invader are selected and multiplied. The process looks less like running a program and more like a fast, internal version of evolution by selection.

Collective behaviour shows computation spread across many individuals. Ants follow local rules and leave pheromone trails that work as shared memory; the colony as a whole finds short paths to food and chooses new nest sites. The slime mould *Physarum polycephalum*, a single-celled organism, grows networks of tubes between food sources. In a well-known 2010 experiment, Atsushi Tero and colleagues placed oat flakes in the positions of cities around Tokyo, and the mould grew a network similar in efficiency and resilience to the real railway system. Nobody would say the mould runs software, yet it carries out problem-solving dynamics that engineers have since turned into routing algorithms.

Development is perhaps the most impressive case. A single fertilized egg becomes a structured body as cells respond to chemical gradients, to their neighbours, to mechanical forces and to their own genetic state. Earlier in this series morphogenesis appeared as self-organized pattern formation; the computational view adds a specific question: what local rules and signals produce the global shape?

## Where the Metaphor Strains

DNA is often called a program, and the comparison is useful because the genome contains sequence-based instructions. But DNA does not execute itself. It needs ribosomes, enzymes, membranes, regulatory networks and a suitable environment. In a computer, machine code needs hardware; in a cell, the "hardware" that reads the genome is itself inherited, built from earlier instructions, and is passed on along with the DNA in the egg. A genome is not a standalone software file, and what a gene "means" depends on the whole system around it.

Biological information is also stored in more than DNA: in chemical marks on chromosomes that change gene activity, in the strengths of synapses, in populations of memory cells of the immune system and in the structure of tissues. And all this processing costs energy. Cells maintain states far from thermodynamic equilibrium by constantly using food. In 1961 Rolf Landauer showed that erasing one bit of information must release at least a small, fixed amount of heat; living systems work far above this limit, but information processing and energy remain physically linked. DNA replication, for example, uses proofreading and repair enzymes to bring the error rate down to roughly one mistake per billion bases copied, an impressive feat of error correction that also has a metabolic price.

Evolution, too, can be modelled computationally, and evolutionary algorithms imitate it, but the analogy has [limits](/nature/233-natural-computation/). Biological fitness is not a fixed objective chosen in advance. It depends on environment, competitors and history, and the landscape changes as organisms change it. Learning, which alters an organism during its lifetime, and evolution, which alters populations over generations, both adapt, but on different timescales and through different mechanisms.

The deepest worry is that if all life computes simply because all life changes, then "computation" explains nothing. Some philosophers argue that a chemical network can transform states causally without representing anything at all. A safer, mechanistic approach calls a biological system computational only when we can identify structured states, transition rules, a functional mapping from inputs to outputs and the causal organization that supports it. This keeps the concept useful because it does not apply to every reaction automatically.

Synthetic biology tests the idea by building such systems on purpose. In January 2000 the journal *Nature* published two landmark designs: a genetic toggle switch by Timothy Gardner, Charles Cantor and James Collins, and the "repressilator", a three-gene oscillator, by Michael Elowitz and Stanislas Leibler. Since then researchers have engineered cells with AND, OR and NOT gates, counters and simple memories. Cells can be programmed, but only in limited senses and with plenty of noise.

An organism also grows, repairs itself, reproduces, metabolizes and evolves, and no conventional computer does all of these. Living systems really do contain computational structure: states, transformations, memory, feedback and control, in circuits that can be identified and even rebuilt. The value of the computational view lies in finding those specific structures, not in the claim that life simply is computation. Biology is one example of a broader idea, that computation can arise from chemistry, physics and collective behaviour, which is the subject of natural computation.
