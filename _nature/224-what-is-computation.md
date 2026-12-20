---
title: 'What Is Computation?'
date: 2026-01-21
description: "Turing machines and the Church-Turing thesis define computation, and the claim that a wall could run any program shows why implementation needs causal links."
permalink: /nature/224-what-is-computation/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 224
tags:
   - computation
   - computer-science
   - information-processing
   - turing
   - philosophy-of-computation
---

A laptop computes, and so does a calculator. Does a brain compute? A cell? The universe? People answer these questions with confidence in both directions, often without saying what they mean by **computation**. The word is familiar from daily life, where it means doing arithmetic: adding numbers, multiplying matrices, evaluating formulas. Computer science uses a broader idea, and once we broaden it, a real difficulty appears. This essay is about that difficulty: what separates computation from mere change.

At the simplest level, computation transforms an input into an output according to rules, realizing some function $$f(x)=y$$. But a falling rock also goes from one state to another according to physical law. Did it compute where it would land? If every physical transformation counts as computation, the word explains nothing. We need constraints, and there are two places to look for them: the formal definition of computation and the physical relation of implementing one.

## The Formal Side

Theoretical computer science defines computation without any reference to physics. Alan Turing's 1936 machine has a finite set of control states, a tape that is unbounded in the mathematical model, a head that reads and writes one symbol at a time, and a table of transition rules. At any moment the whole computation is described by its configuration: the current state, the tape contents and the head position. A rule maps each configuration to the next one, so a computation is simply the sequence of configurations the rules produce. Despite this simplicity, the machine can carry out any algorithm we know how to write.

Within this formal picture several kinds of computation can be distinguished. A deterministic machine has at most one next move, so the program and input fix the whole run. A nondeterministic machine may have several possible next moves; this is not physical randomness but a formal way of describing branching, and it is central to complexity theory and the P versus NP question. A probabilistic algorithm makes random choices with specified probabilities, so the same input can produce different runs. Quantum computers work with superposition, interference and entanglement. They are not known to compute any function a Turing machine cannot, but for some problems, such as factoring with Shor's algorithm, they may be dramatically faster.

It also helps to separate three things that are often merged. A **program** is a static description, like a recipe. An **algorithm** is the abstract procedure the program expresses, and it can be written in many languages. A **computation** is a particular run, an event that unfolds in time on a particular input. One algorithm yields many computations.

A function is **computable** if some effective procedure halts with the correct output on every valid input. The remarkable fact is that very different attempts to define "effective procedure" agree. Turing machines, Church's lambda calculus, the partial recursive functions of Gödel and Kleene, and register machines all compute exactly the same functions. This convergence supports the **Church–Turing thesis**: every effectively calculable function is Turing-computable. It is not a theorem, because "effectively calculable" is an informal notion, but no accepted algorithmic method has ever been found that goes beyond it. A stronger physical version claims that every physically realizable process can be simulated by a Turing machine. That is an empirical claim about nature, and it is less secure, though no known physical device does better.

## The Implementation Problem

Every real computer is physical, built from electrons, photons and heat flows. The same computation can be carried out by silicon chips, electromechanical relays, mechanical gears or, at least in principle, biological tissue, so computation looks substrate-independent at the abstract level. Bits are also interpreted: the same pattern may be an integer, a character or an instruction, depending on how the rest of the system uses it. At one level a CPU manipulates bit patterns as pure syntax; at another, those bits are numbers, images and commands.

This flexibility creates a serious problem. In *Representation and Reality* (1988), Hilary Putnam argued that, with a sufficiently clever mapping from physical states to computational states, any ordinary open physical system can be said to implement any finite automaton. John Searle made the same point more vividly, saying that under some description the wall behind him implemented the WordStar word processor. If that is right, "computation" becomes another word for "change."

The usual reply, developed by David Chalmers among others, is that implementation needs more than a mapping that happens to match one actual run. The physical system must reproduce the causal structure of the computation: if the input had been different, the physical states would have changed in the way the transition rules say. A real computer meets this test, because its internal states cause later states in a structured, reliable way. A wall does not. On this view a computer is not just a system we can describe computationally, but one whose physical causes are organized like the rules of the machine. The same test separates computation from information. A book contains information, but it does not transform anything by itself; computation needs dynamics.

The same constraint also applies to the bolder claim that the universe computes its own evolution. That idea is illuminating if physical law really has a computational structure we can state. If it means only that physical processes happen, it adds nothing.

## Many Machines, Many Materials

Once the constraints are in place, computation turns out to be wider than digital electronics. Analog computers represent quantities by continuous voltages, shaft rotations or fluid levels, and let the physics carry out the mathematics; Vannevar Bush's differential analyzer at MIT, completed in 1931, solved differential equations with rotating shafts and wheel-and-disc integrators. Neuromorphic chips imitate aspects of neural organization with spikes and event-driven processing. In 1994 Leonard Adleman used strands of DNA in a test tube to solve a small instance of the Hamiltonian path problem on a seven-city graph, showing that molecular reactions can perform computation in parallel. Biologists describe gene regulatory networks and cell signalling as information processing, which is useful as long as the computational structure is specified precisely and does not replace the biological explanation.

The deepest idea in all of this is universality. A universal machine, given an encoded program and its input, can simulate any machine in a broad class. One physical device becomes many machines through software. This depends on treating programs as data that can be read, stored, modified and executed, and here self-reference returns, the same ingredient that drove Gödel's and Turing's limit theorems.

Finally, computation should not be confused with things it is often linked to. A pocket calculator computes but is not intelligent; intelligence involves learning, adaptation and goal-directed action. Ordinary computers compute without, as far as we can tell, any experience; whether some computations could produce consciousness is a separate question that should not be built into the definition. And a processor can manipulate symbols without understanding what they mean. Computation, then, is rule-governed transformation of structured states, realized either formally or by a physical system whose causal organization mirrors those rules. With that constraint the concept can explain something, and without it, it only labels change.
