---
title: Google Claims Quantum Supremacy With Sycamore
excerpt: "Google's 2019 quantum supremacy claim with the 53-qubit Sycamore, IBM's objection about classical simulation, and what the experiment did and did not show."
date: 2019-10-23
permalink: /posts/2019/10/google-claims-quantum-supremacy-with-sycamore/
tags:
  - hardware
  - science
  - computing-history
---

Google published a paper in Nature today, October 23, 2019, claiming that its 53-qubit Sycamore processor has achieved "quantum supremacy": it finished a calculation in about 200 seconds that, by Google's estimate, would take the world's fastest supercomputer around 10,000 years. The result is not a complete surprise. A draft of the paper appeared briefly on a NASA website on September 20 (NASA is one of Google's research partners), and it has been discussed widely since then.

## What Sycamore actually did

Sycamore is a chip of superconducting qubits, cooled to a few hundredths of a degree above absolute zero. It was built with 54 qubits, but one did not work, so the experiment used 53.

The task is called random circuit sampling. The researchers apply a random sequence of quantum gates to the qubits and then measure all of them, which gives a string of 53 bits. They repeat this a million times. Because of quantum interference, some bit strings come out more often than others, and the pattern depends on the exact circuit. Checking that the chip produces the right pattern is easy for small circuits and becomes very hard for a classical computer as the circuit grows. The full quantum state of 53 qubits is described by 2^53 numbers, about 9 quadrillion. Storing them all in double precision would take around 144 petabytes, far more memory than any computer has.

Google compared this with Summit at Oak Ridge National Laboratory, currently the fastest supercomputer, rated at about 200 petaflops. Since Summit cannot hold the full state in memory, Google estimated the time for a slower method that trades memory for computation, and arrived at 10,000 years.

## IBM's objection

IBM, which builds quantum computers of its own, published a reply on the evening of October 21, two days before the paper. Its researchers argued that the estimate was far too pessimistic. Summit also has a very large amount of disk storage. If the state vector is kept on disk and the simulation is organised carefully, IBM says the same task would take about two and a half days, and with far higher fidelity than the chip, whose total fidelity Google estimated at about 0.2 percent.

Two and a half days is still much slower than 200 seconds, so Sycamore remains faster. But the difference between "10,000 years" and "a weekend" matters. It shows that the boundary of supremacy depends on which classical algorithm you compare against, and classical algorithms keep improving too. IBM has not run its method, so for now it is an estimate against an estimate.

## What it shows and what it does not

The term "quantum supremacy" comes from John Preskill of Caltech, who proposed it in 2012 for the point where a quantum device does something no classical computer can do in practice. Many researchers prefer "quantum advantage", partly because the word supremacy sounds too absolute. IBM prefers to measure progress with its own "quantum volume" metric, which combines the number of qubits with their error rates and connectivity.

Random circuit sampling has no practical use. It was chosen because it is hard for classical computers and possible for a small, noisy quantum chip. Useful applications, such as breaking RSA with Shor's algorithm or simulating molecules for chemistry, need error-corrected qubits, and probably thousands or millions of physical qubits rather than 53. Sycamore does not bring those any closer in a direct way.

What it does show is that a programmable quantum chip can be controlled precisely enough, with low enough error rates, to reach a regime where classical simulation becomes very expensive. That was not obvious a few years ago. Some sceptics argued that noise would always make quantum devices easy to simulate.

## My view

I think the result is real and important, but the headline is bigger than the science. "Supremacy" on a task designed to favour the quantum chip is a milestone for physicists and engineers, not a sign that quantum computers are about to replace anything. The IBM debate is healthy: it forces both sides to be precise about what was compared. I would like to see the experiment repeated with more qubits and lower errors. Then the classical estimates will become hard to argue about.

## Afterwards

Between 2021 and 2024, classical simulation improvements by Chinese researchers using distributed GPU simulation further eroded the margin of classical intractability for the specific Sycamore circuit, though Google's hardware improved simultaneously. In the following years, the Sycamore result accelerated investment in quantum computing research, hardware, and cloud services from IBM Quantum, Google Quantum AI, IonQ, Quantinuum, and others.

**Sources:** [Quantum Supremacy Using a Programmable Superconducting Processor (Google Research Blog)](https://research.google/blog/quantum-supremacy-using-a-programmable-superconducting-processor/), [On "Quantum Supremacy" (IBM Quantum Blog)](https://www.ibm.com/quantum/blog/on-quantum-supremacy)
