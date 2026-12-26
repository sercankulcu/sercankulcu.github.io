---
title: 'Quantum Computation'
date: 2026-01-31
description: "Qubits, interference and entanglement explain what Shor's and Grover's algorithms gain and why quantum machines change efficiency, not what is computable."
permalink: /nature/234-quantum-computation/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 234
tags:
   - computation
   - bits
   - information
   - complexity
   - quantum-mechanics
---

Classical computers process bits. Quantum computers process **qubits**. That sounds like a small change of hardware, but it is a change in the mathematics of what a machine's state can be. Quantum states allow superposition, interference and entanglement, and quantum algorithms use these features to organise a computation in ways that have no classical counterpart. The honest story is more interesting than the popular one, because quantum computers are powerful for specific reasons and only for specific problems.

## From Bits to Qubits

A classical bit is either $$0$$ or $$1$$, and a register of n bits holds exactly one bit string at a time. A qubit can be in a state

$$
\lvert\psi\rangle=\alpha\lvert 0\rangle+\beta\lvert 1\rangle
$$

where $$\alpha$$ and $$\beta$$ are complex amplitudes satisfying

$$
\lvert\alpha\rvert^2+\lvert\beta\rvert^2=1
$$

This is a superposition. Popular explanations often say the qubit is "0 and 1 at the same time", which is suggestive but misleading. The qubit is not a hidden pair of classical values waiting to be read. It is a state whose measurement statistics are set by the amplitudes: measured in the computational basis, it gives 0 with probability $$\lvert\alpha\rvert^2$$ and 1 with probability $$\lvert\beta\rvert^2$$. Measurement turns quantum possibilities into a single classical outcome, and after it the superposition is gone.

The key difference from a coin flip is that algorithms work on **amplitudes**, not probabilities. Probabilities are never negative, so they can only add up. Amplitudes are complex numbers, so when two computational paths lead to the same output, their amplitudes can reinforce each other or cancel out. This interference is where quantum advantage usually comes from. A good quantum algorithm is a careful arrangement of paths so that wrong answers cancel and the right answer is amplified.

With more qubits the state space grows quickly. Two qubits have the basis states

$$
\lvert 00\rangle,\ \lvert 01\rangle,\ \lvert 10\rangle,\ \lvert 11\rangle
$$

and a general state is a superposition of all four. For n qubits the state vector has $$2^n$$ complex amplitudes. This is one reason quantum systems are so hard to simulate on classical machines: fifty qubits already need about $$10^{15}$$ amplitudes. But it does not mean a quantum computer evaluates all $$2^n$$ answers and lets us read them out. A measurement of n qubits returns only n classical bits. So the popular picture of a machine that "tries every answer at once" is wrong. The state can spread amplitude over many possibilities, but the algorithm must use interference to push a useful global property into the few bits we can actually observe.

## Entanglement, Gates and the Rules of Quantum Information

Two qubits can be in a state that cannot be written as one state for the first qubit times one state for the second. The standard example is

$$
\frac{\lvert 00\rangle+\lvert 11\rangle}{\sqrt2}
$$

Measure either qubit and you get 0 or 1 at random, but the two results always agree. That much could be imitated by two classical bits set equal in advance. When the qubits are measured in several different bases, however, the correlations go beyond anything a local hidden-variable model can reproduce, and Bell's theorem makes that statement precise. Even so, entanglement cannot be used to send a message faster than light, because each side on its own sees only random results.

Computation proceeds by applying **quantum gates**, which are unitary transformations: the X gate (a quantum NOT), phase gates, the controlled-NOT, and the Hadamard gate, which turns $$\lvert 0\rangle$$ into

$$
\frac{\lvert 0\rangle+\lvert 1\rangle}{\sqrt2}
$$

and so creates a balanced superposition. Hadamard gates at the start of a circuit are the usual way to spread amplitude over many inputs. Because closed quantum evolution is unitary, every gate is reversible. Many classical gates, such as AND, throw information away, but a quantum circuit keeps all its information until the moment of measurement.

Quantum information also obeys rules that classical information does not. The **no-cloning theorem**, proved by Wootters and Zurek and independently by Dieks in 1982, says that an unknown quantum state cannot be copied perfectly, while a classical bit can be duplicated as often as we like. Quantum teleportation, proposed by Bennett and colleagues in 1993, moves an unknown state from one place to another using shared entanglement plus ordinary classical communication. The original is destroyed in the process, so no copy appears, and since the classical message is needed, nothing useful travels faster than light. Together with measurement disturbance and the monogamy of entanglement, these rules show that information is constrained by physical law.

## The Algorithms That Matter

A quantum circuit acting on a superposition does act on many basis states at once in the linear-algebra sense. This "quantum parallelism" is not enough by itself. Useful speedups come from extracting a global property of a function through interference. The early examples were deliberately artificial. The Deutsch–Jozsa algorithm (1992) decides whether a function is constant or balanced with a single query, where a deterministic classical method may need exponentially many. Simon's algorithm (1994) finds a hidden XOR pattern in a function exponentially faster, in query complexity, than any classical randomised method. Neither problem matters in practice, but Simon's idea of finding a hidden period led directly to the most famous result in the field.

In 1994 Peter Shor gave polynomial-time quantum algorithms for integer factoring and discrete logarithms. These two problems underpin RSA and elliptic-curve cryptography, which protect much of today's internet traffic. No polynomial-time classical algorithm for factoring is known, so Shor's result, valid in the ideal circuit model, changed the map of computational complexity and started the move towards post-quantum cryptography.

The second landmark is Lov Grover's search algorithm (1996). Searching an unstructured space of N candidates classically needs $$O(N)$$ queries in the worst case. Grover's algorithm needs about

$$
O(\sqrt N)
$$

oracle queries. This is a quadratic speedup, not an exponential one, but it applies to a very wide range of problems.

This brings us to the most common misconception: that quantum computers make all hard problems easy. No known quantum algorithm solves NP-complete problems efficiently, and Grover's square-root speedup is known to be optimal for unstructured search. The class **BQP** contains the decision problems a quantum computer can solve efficiently with bounded error. It is the quantum analogue of efficient probabilistic computation, and its exact relationship to NP is unknown. Quantum speedup is selective: it depends on problem structure that interference can exploit.

Quantum computers also do not escape the limits of computability. Anything a quantum computer can compute, a classical computer can also compute, only much more slowly, so the ordinary Church–Turing thesis is untouched and no quantum algorithm solves the halting problem. What quantum computing challenges is the **extended** Church–Turing thesis, the claim that any reasonable physical model of computation can be simulated efficiently by a probabilistic classical machine. If Shor's algorithm can be run at scale, and factoring really is hard for classical machines, that strong claim fails. Quantum computing changes how efficiently we can compute, not what is computable at all.

## From Theory to Machines

Richard Feynman argued in 1981 that quantum systems might be best simulated by machines that are themselves quantum, because classical simulation of a general quantum state scales exponentially. Simulating molecules, materials and chemical reactions is still the most natural application, since the computer uses quantum physics as its working substance. Optimisation is also studied, but claims of broad practical advantage there need careful checking, and many proposed algorithms have not shown clear superiority at useful scale.

The main obstacle is fragility. Interaction with the environment causes decoherence, which destroys the delicate phase relations interference depends on. A quantum computer must be coupled to the outside world enough to be programmed and measured, but isolated enough that noise does not overwhelm the computation. Quantum error correction handles this by spreading one logical qubit over many physical qubits in an entangled encoding. Surface codes are the leading approach, and they need many physical qubits for each robust logical one. The **threshold theorem** says, roughly, that arbitrarily long quantum computations are possible in principle if physical error rates stay below a certain threshold and enough correction overhead is available. That theorem is the theoretical foundation of scalable quantum computing. Building the hardware it requires is a large engineering problem.

Researchers distinguish demonstrations that go beyond practical classical simulation, such as Google's 2019 Sycamore experiment, often called "quantum supremacy", from **quantum advantage** on tasks people actually care about. The terms keep shifting, but the real question is whether a quantum machine does something useful better than the best classical alternative. Randomness alone is not the point either: quantum measurement gives true physical randomness, but random outputs do not make a computation intelligent. The structure of the algorithm still does the work.

Some people describe quantum computation in many-worlds terms, as if the computer borrows effort from parallel universes. Other interpretations need no such picture. The algorithms work in the laboratory whichever interpretation one prefers, so the engineering does not settle the metaphysics. What it does show is that the laws of physics decide which resources are available for processing information. A different physical theory allows different computational strategies. Quantum mechanics enlarges what we can compute efficiently while leaving what we can compute at all exactly where Turing put it. If computation depends this closely on physics, it is natural to ask whether the link runs the other way too, and whether the universe itself can be seen as computing.
