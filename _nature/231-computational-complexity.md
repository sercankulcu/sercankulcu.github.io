---
title: 'Computational Complexity'
date: 2026-01-28
description: "Growth rates, P versus NP, NP-completeness, PSPACE, quantum speed-ups and practical tactics show why many computable problems remain out of reach."
permalink: /nature/231-computational-complexity/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 231
tags:
   - complexity
   - computability
   - algorithms
   - limits
---

Computability asks whether a problem can be solved by an algorithm at all. Computational complexity asks a more practical question: how many resources does the solution need? The difference matters because a problem can be perfectly computable and still be effectively impossible at realistic sizes. The previous essays drew the outer boundary of computation. This one looks inside it, where the boundary that matters most in daily life is not between possible and impossible but between fast and hopelessly slow.

## Measuring Growth

The main resources are time and memory, though complexity theory also studies communication, randomness, parallel processors and energy. In each case the question is the same: how does the cost grow as the input grows? Input size has to be measured carefully. If an algorithm receives an integer $$n$$, the relevant size is not $$n$$ itself but the number of bits needed to write it down, which is

$$
\Theta(\log n)
$$

This is why trying every divisor up to $$n$$ counts as a slow factoring method: it is exponential in the length of the number, even though it looks linear in $$n$$.

If an algorithm takes $$T(n)$$ steps on inputs of size $$n$$, we study how $$T(n)$$ grows, using the asymptotic notation that every computer science student learns early. Typical growth rates are

$$
O(n)
$$

$$
O(n\log n)
$$

$$
O(n^2)
$$

$$
O(2^n)
$$

Big-O gives an upper bound. Writing

$$
T(n)=O(n^2)
$$

means that beyond some point the running time grows no faster than a constant multiple of $$n^2$$. The lower-bound counterpart is

$$
\Omega(f(n))
$$

and when upper and lower bounds match we write

$$
\Theta(f(n))
$$

These symbols describe scale, not seconds. At large sizes the growth rate matters far more than constant factors, which is why a better algorithm usually beats a faster machine.

The key dividing line is between polynomial and exponential growth. An algorithm with running time

$$
O(n^k)
$$

for a fixed $$k$$ is called polynomial-time. In 1965 Alan Cobham and Jack Edmonds independently proposed polynomial time as a mathematical model of "efficient", and the idea stuck. It is imperfect, since an algorithm running in $$n^{100}$$ steps is useless in practice, but it has proved remarkably robust. Exponential growth is different in kind. For an algorithm needing

$$
O(2^n)
$$

steps, doubling the input size squares the running time. Suppose a machine checks one billion possibilities per second. For

$$
2^{30}
$$

possibilities, brute force takes about a second. For

$$
2^{100}
$$

it takes around $$4\times10^{13}$$ years, roughly three thousand times the age of the universe. Faster hardware cannot defeat exponential growth; at best it adds a few to the input size we can handle.

## P, NP and the Great Open Question

**P** is the class of decision problems solvable in polynomial time by a deterministic algorithm. It contains shortest paths (Edsger Dijkstra's algorithm dates from 1959), linear programming (shown to be in P by Leonid Khachiyan in 1979) and, since the 2002 result of Manindra Agrawal, Neeraj Kayal and Nitin Saxena, testing whether a number is prime.

**NP** is the class of decision problems whose yes-answers can be *checked* in polynomial time, given a suitable certificate. Sudoku gives the intuition: finding a solution to a large puzzle may be hard, but checking a completed grid is easy. Anything that can be solved quickly can also be checked quickly, so

$$
P\subseteq NP
$$

The famous question is whether the inclusion is strict. Does

$$
P=NP
$$

or

$$
P\neq NP?
$$

Nobody knows. In 2000 the Clay Mathematics Institute made it one of its seven Millennium Prize Problems, with a million-dollar reward. Most researchers believe the classes are different, partly because so many people have tried and failed to find fast algorithms for problems in NP. If they turned out to be equal, every efficiently checkable problem would be efficiently solvable, which would transform optimization, automated theorem search and cryptography, although the exponents and constants of the resulting algorithms would still matter.

The question became sharp because of **NP-completeness**. A problem is NP-complete if it is in NP and every problem in NP can be reduced to it in polynomial time, so it is as hard as anything in the class. In 1971 Stephen Cook proved that Boolean satisfiability (SAT), the question whether a logical formula can be made true, is NP-complete; Leonid Levin found the same result independently in the Soviet Union. So if SAT has a polynomial-time algorithm, then

$$
P=NP
$$

A year later Richard Karp showed that twenty-one other well-known problems are NP-complete, and thousands have been added since. The decision version of the travelling salesperson problem (is there a tour of length at most $$K$$?), Clique (does a graph contain $$k$$ vertices all connected to each other?) and Independent Set ($$k$$ vertices with no edges between them) are all on the list, along with problems in scheduling, packing and puzzles. On the surface these problems look unrelated. Underneath, efficient reductions show that they share one computational core: a fast algorithm for any of them would give fast algorithms for all. This is one of the most surprising unifications in computer science.

The mirror image of NP is **co-NP**, the class of complements of NP problems. For SAT, a satisfying assignment is a short certificate that the answer is yes. For the complementary question, whether a formula is a tautology, no short certificate is known in general. Whether

$$
NP=coNP
$$

is also open, and the question links complexity theory to the study of how long proofs must be.

## A Wider Map

Beyond NP lie classes defined by other resources. **PSPACE** contains problems solvable with polynomial memory, however long they take; many questions about games, such as who wins from a given position in generalized versions of chess or Go, are PSPACE-complete or harder. Memory can be reused while time cannot, so the two resources create different landscapes. **EXPTIME** contains problems solvable in exponential time. Here something is actually known: the time hierarchy theorem of Juris Hartmanis and Richard Stearns (1965) shows that more time really allows more problems to be solved, and in particular

$$
P\neq EXPTIME
$$

The simplified picture is

$$
P\subseteq NP\subseteq PSPACE\subseteq EXPTIME
$$

Since the two ends are different, at least one of the inclusions in between must be strict, but nobody knows which. The map is only partly drawn. The underlying difficulty is proving lower bounds: showing that *no* clever algorithm exists is far harder than finding one, and P versus NP is at heart a lower-bound question.

Randomness and quantum mechanics add further classes. Randomized algorithms define classes such as BPP and RP, and they are often much simpler and faster in practice, though many researchers suspect that randomness does not fundamentally enlarge what can be done efficiently. Quantum computation defines **BQP**. In 1994 Peter Shor showed that an ideal quantum computer could factor integers in polynomial time, which would break the RSA cryptosystem of 1977 and others based on similar problems. This is why standards bodies have begun replacing them; the US National Institute of Standards and Technology published its first post-quantum encryption standards in 2024. Factoring, however, is not known to be NP-complete, and quantum computers are not believed to solve NP-complete problems efficiently. Lov Grover's 1996 search algorithm shows the typical size of a quantum gain for unstructured search: classically a search needs

$$
O(N)
$$

queries, quantumly

$$
O(\sqrt N)
$$

That is a real speed-up, but quadratic, not exponential.

## Hard Problems in Practice

It is important not to confuse "computationally hard" with "uncomputable". An undecidable problem has no algorithm at all. An NP-complete problem has algorithms; the open question is only whether fast ones exist. And worst-case theory does not always predict real performance. Modern SAT solvers routinely handle industrial instances with millions of variables, from chip verification to scheduling, because real inputs have structure that the worst case ignores.

Practitioners use several strategies to work with that structure. Parameterized complexity asks whether the hardness can be confined to a small parameter $$k$$. A problem is fixed-parameter tractable if it can be solved in time roughly

$$
f(k)n^{O(1)}
$$

so that the expensive part depends only on $$k$$, which may be small in practice. Approximation algorithms give up exact optimality in exchange for a guaranteed bound, such as Nicos Christofides's 1976 method, which finds a travelling salesperson tour at most fifty percent longer than the best one when distances obey the triangle inequality. Heuristics give up guarantees altogether for good typical behaviour. Average-case complexity studies expected difficulty under a distribution of inputs, although choosing a realistic distribution is itself hard.

Cryptography turns hardness from an obstacle into a resource. Its basic requirement is an asymmetry: some tasks should be easy with a secret key and hard without it. The security of online banking rests on computational difficulty, not mathematical impossibility. The central notion is the one-way function, easy to compute and hard to invert, but no function has been proved to be one-way; doing so would itself prove that P differs from NP. Modern cryptography depends on well-studied candidates, which makes unproved complexity assumptions part of the infrastructure of society.

Complexity also shapes what we mean by intelligence. Planning, game playing and theorem proving all involve search spaces that grow exponentially. An intelligent system, natural or artificial, is not one that computes everything but one that avoids computing most things. The A* search algorithm of Peter Hart, Nils Nilsson and Bertram Raphael (1968) is a simple example: it uses an estimate of the remaining cost to avoid exploring hopeless paths. Exploiting structure to beat brute force is a large part of what intelligence is.

Finally, complexity sets a limit on science itself. A theory may determine an outcome in principle, but if extracting the prediction needs an astronomical amount of computation, the outcome is not predictable in any practical sense. If natural systems were found to solve, quickly and reliably, problems believed to be classically hard, that would reveal a new computational resource in physics, as quantum mechanics already appears to. Computability separates the possible from the impossible; complexity shows that within the possible, scale creates a second horizon, and a solution that exists mathematically may still be out of reach. The next essay turns from silicon to living cells and asks in what sense they, too, compute.
