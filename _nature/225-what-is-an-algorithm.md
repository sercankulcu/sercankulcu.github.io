---
title: 'What Is an Algorithm?'
date: 2026-01-22
description: "Euclid's gcd method illustrates Knuth's five properties of an algorithm, then randomized, approximate and interactive cases, correctness proofs and social uses."
permalink: /nature/225-what-is-an-algorithm/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 225
tags:
   - algorithms
   - computation
   - verification
   - computer-science
---

An algorithm is a procedure, but not every procedure deserves the name. A recipe that says "cook until ready" relies on the cook's judgment at exactly the point where an algorithm must not. The word itself comes from the name of the ninth-century Baghdad mathematician Muhammad ibn Musa al-Khwarizmi, whose book on calculating with Hindu-Arabic numerals reached Europe in Latin as *Algoritmi de numero Indorum*. For centuries "algorism" simply meant doing arithmetic with those numerals. The modern question is sharper: what exactly must a procedure have to count as an algorithm, and what does that definition leave out?

## Euclid's Example

The best place to start is one of the oldest procedures still in use. In Book VII of the *Elements*, around 300 BC, Euclid describes how to find the greatest common divisor of two numbers. In modern form: given $$a>b$$, replace the pair $$(a,b)$$ with $$(b,a\bmod b)$$, and repeat until the remainder is zero. The last nonzero remainder is the gcd. For $$\gcd(48,18)$$:

$$
48=2\cdot18+12,\qquad 18=1\cdot12+6,\qquad 12=2\cdot6+0
$$

so $$\gcd(48,18)=6$$.

This small example already has every feature that matters. The description is finite, a few lines, yet it works for every pair of positive integers, however large. Each step is definite: dividing and taking a remainder leaves nothing to taste. Each step is effective, something a person with pencil and paper, or a machine, can actually carry out. There is a specified input (two positive integers) and a specified output (their gcd). And it always stops, because the remainders form a strictly decreasing sequence of non-negative integers, which cannot go on forever. Donald Knuth, in the first volume of *The Art of Computer Programming* (1968), listed essentially these five properties: finiteness, definiteness, input, output and effectiveness. That is still the standard textbook answer.

Definiteness and effectiveness do the most work in separating algorithms from other instructions. "Choose a good number" is not algorithmic unless "good" is defined by a test. "Decide whether this arbitrary program will ever halt" sounds precise but is not effective, because Turing proved no procedure can carry it out in general. The Church–Turing thesis gives the boundary its mathematical form: an effective procedure is one a Turing machine can perform.

## Where the Classical Definition Bends

Parts of this classical picture loosen in practice, and the ways they loosen are instructive.

Termination is the first. A procedure that halts on only some inputs computes a partial function, and computability theory studies such procedures freely. An operating system or a web server is not meant to terminate at all; it reacts to an endless stream of events, so the input–process–output picture has to be extended to interactive systems. Whether these count as "algorithms" depends on how narrowly the word is used.

Determinism is the second. A randomized algorithm makes random choices, so one input can lead to different runs. Here a useful distinction appears. A **Las Vegas** algorithm, such as randomized quicksort, always gives the correct answer, and only its running time is random. A **Monte Carlo** algorithm has a bounded running time but may be wrong with some small probability. The Miller–Rabin primality test is a classic case: each round can mistake a composite number for a prime with probability at most $$\frac{1}{4}$$, so running the test $$k$$ times independently pushes the error below $$4^{-k}$$. Randomness can thus affect speed, correctness, or both, and a precise definition says which.

Exactness is the third. For many optimization problems an exact answer is too expensive at useful sizes, so an approximation algorithm guarantees a result within a known factor of the best one; correctness becomes quantitative. A heuristic, such as a greedy guess or a local search, offers no guarantee at all. It is implemented as an algorithm, but it is not an algorithm *for* the problem in the strict sense.

## Correct, and Also Useful

Correctness means meeting a specification, and the specification comes first. For sorting, the input is a list $$[a_1,\ldots,a_n]$$ and the output is the same elements in nondecreasing order. Proofs of correctness usually split the task in two: partial correctness (if the procedure stops, its answer is right) and termination (it does stop); together they give total correctness. The main tool is the loop invariant, a property that stays true on every pass. For a loop that adds up a list, the invariant "after $$k$$ passes, `sum` equals $$a_1+\cdots+a_k$$" gives the final result the moment the loop ends. Recursive algorithms, such as $$n!=n\,(n-1)!$$ with $$0!=1$$, need the same care: each call must move toward the base case, or the recursion never ends.

Correctness is not enough, though. An exponential-time algorithm can be perfectly correct and useless for inputs of realistic size. Complexity theory measures how time and memory grow with input size, in notation such as $$O(n)$$ and $$O(n^2)$$, and asks about the worst case, the average case under some input distribution, or the amortized cost over a sequence of operations. Choices of data structure enter here too: searching an unsorted array and searching a balanced tree are different problems in practice, which is why algorithms and data structures are usually designed together. An algorithm is also more abstract than any program: the same sorting method can be written in C, Python or Java, with all their details of memory and error handling, and still be one algorithm. That abstraction is what allows algorithms to be studied mathematically.

## Procedures in the World

Algorithms are much older than computers. Long division and methods for solving equations were taught for centuries before anyone built a machine. What an algorithm captures is procedural knowledge: not one answer, but a way of getting the answer for an entire infinite class of inputs, compressed into finite instructions. Some algorithms also explain. Euclid's procedure shows why common divisors of $$a$$ and $$b$$ are exactly the common divisors of $$b$$ and the remainder. Others simply produce results quickly without showing why they are right.

The word is often extended to biology, where DNA replication and development follow highly structured mechanisms. That extension is useful when the states, rules and information flow can actually be specified, and only metaphorical otherwise. It is also extended to institutions. Election rules, school admissions and allocation schemes are procedures, and some are algorithms in the strict sense: an extended form of the stable matching method that David Gale and Lloyd Shapley described in 1962 matches medical graduates to residency programmes in the United States.

When algorithms organize social decisions, a new gap opens. An algorithm can be completely correct relative to its specification and still produce unfair results, because the data, the categories and the objective it optimizes were chosen by people. An optimizer finds what its objective asks for, and if the objective is wrong, better optimization can make the outcome worse. Knuth's five conditions tell us whether we have an algorithm. They do not tell us whether its specification was worth meeting, and in practice that is often the harder question.
