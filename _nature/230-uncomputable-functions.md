---
title: 'Uncomputable Functions'
date: 2026-01-27
description: "Counting and diagonal arguments show uncomputable functions exist, with the halting function, the Busy Beaver and Chaitin's Omega as explicit examples."
permalink: /nature/230-uncomputable-functions/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 230
tags:
   - undecidability
   - computability
   - self-reference
   - turing
---

A computable function has an algorithm: give it an input, and the algorithm eventually returns the correct output. An **uncomputable function** has no such algorithm. Not a slow one, not one we have failed to find, but none at all within the standard model of computation. The earlier essays showed that such limits exist; this one looks at the functions themselves, how we know they exist, what explicit examples look like, and what can still be known about them.

## Counting and the Diagonal

The quickest proof is a count. Every program has a finite description, and finite strings over a finite alphabet can be listed:

$$
P_1,P_2,P_3,\ldots
$$

Each program computes at most one function, so there are only countably many computable functions. Now consider all functions

$$
\mathbb{N}\rightarrow\{0,1\}
$$

Each one corresponds to an infinite sequence of bits, and the set of such sequences is uncountable. So most functions from natural numbers to bits are uncomputable. The same count applies to real numbers: a few, like $$\sqrt2$$, $$\pi$$ and $$e$$, can be approximated by programs, but almost all cannot.

The counting argument is powerful, but it does not point to any particular function. To get an explicit one, we can use Cantor's diagonal idea directly. Suppose we list the computable binary functions:

$$
f_1,f_2,f_3,\ldots
$$

and define

$$
g(n)=1-f_n(n)
$$

Then $$g$$ differs from each $$f_n$$ at input $$n$$, so $$g$$ is not on the list. The construction does not search randomly outside the list; it builds a function that is guaranteed to disagree with each listed function at one chosen position. Cantor used this structure for the real numbers, and Gödel and Turing adapted it to self-reference.

The most natural explicit example is the halting function from [the previous essay](/nature/229-the-halting-problem/):

$$
H(P,x)=
\begin{cases}
1 & P\text{ halts on }x\\
0 & P\text{ does not halt on }x
\end{cases}
$$

If $$H$$ were computable, the halting problem would be decidable, so $$H$$ is uncomputable. Notice that $$H$$ is a perfectly well-defined *total* function: every program either halts or does not, so $$H$$ has a definite value for every input. What is missing is not the value but a method of finding it. This is the central lesson of the subject. Mathematical definition is broader than algorithmic access, and "definable" does not mean "algorithmically generable".

## Busy Beaver

The most vivid uncomputable function is the **Busy Beaver**, introduced by the Hungarian mathematician Tibor Radó in 1962. Consider all Turing machines with $$n$$ states and two tape symbols, started on a blank tape. Some of them run forever; among those that eventually halt, find the one that runs longest. The number of steps it takes is

$$
BB(n)
$$

(Radó also defined a version that counts the 1s left on the tape; the conventions differ, but the behaviour is the same.)

The argument that $$BB$$ is uncomputable is short. Suppose we could compute $$BB(n)$$. Then for any $$n$$-state machine, we could simulate it for $$BB(n)$$ steps. If it has not halted by then, it never will, because no halting $$n$$-state machine runs longer. That would decide the halting problem on a blank tape, which is also undecidable. So $$BB$$ cannot be computable.

A stronger statement follows: for every computable function $$f$$, eventually

$$
BB(n)>f(n)
$$

Busy Beaver outgrows polynomials, exponentials, towers of exponentials and every other computable growth rate. Its growth is not just very fast; it lies on the far side of the computability boundary.

What makes the function so instructive is that its first few values are known. With the step-count convention, $$BB(1)=1$$, $$BB(2)=6$$, $$BB(3)=21$$ and $$BB(4)=107$$; the last was settled by Allen Brady in 1983. The fifth value resisted for decades. In 1989 Heiner Marxen and Jürgen Buntrock found a five-state machine that halts after 47,176,870 steps, and in 2024 an online collaboration called the Busy Beaver Challenge announced a computer-checked proof that no five-state machine that halts runs longer, so $$BB(5)=47{,}176{,}870$$. Proving this meant classifying many millions of machines, some of which needed individual, hand-made arguments. The sixth value is far beyond reach: some six-state machines behave like unsolved problems in number theory of the Collatz type.

There is also a limit from the side of logic. In 2016 Adam Yedidia and Scott Aaronson constructed a Turing machine with 7,910 states that presumably runs forever, although the standard axioms of set theory (ZFC) cannot prove it, assuming those axioms are consistent. So ZFC cannot determine the value of $$BB(7910)$$, and later work has lowered that number to a few hundred states. An uncomputable function can therefore have specific values that are provable, a frontier where values are found only with great effort, and beyond that values that our usual axioms cannot determine. What fails is a single algorithm for all of them.

## Chaitin's Omega

Another famous uncomputable object is **Chaitin's constant**, introduced by Gregory Chaitin in 1975 and usually written

$$
\Omega
$$

Fix a universal machine whose valid programs are "prefix-free", meaning no program is the beginning of another. Feed it random bits, one coin flip at a time, until it has read a complete program; $$\Omega$$ is the probability that this program halts. It is a real number between 0 and 1, perfectly well defined, yet uncomputable.

$$\Omega$$ packs halting information extremely densely. Knowing its first $$n$$ bits would let us decide the halting of every program up to $$n$$ bits long. Its digits are also algorithmically random: no program much shorter than $$n$$ bits can produce the first $$n$$ digits. Here uncomputability meets information theory. The exact value of $$\Omega$$ depends on the chosen universal machine, so there is no single constant with machine-independent digits, but the phenomenon is the same for every choice.

## Understanding Without Computing

Uncomputable does not mean incomprehensible. We know that Busy Beaver is defined, that it is uncomputable, that it dominates every computable function, and we know its first five values. We know that $$\Omega$$ is random and lies between 0 and 1. Computability theory works with these objects precisely and proves things about them, even though no program can produce all their values. It also studies partial functions, those computed by programs that fail to halt on some inputs, because non-termination is itself a basic feature of computation.

Nor is there a simple final escape. An oracle that answered halting questions would let us compute $$H$$ and $$BB$$, but relative to that stronger machine a new halting problem appears. The **Turing jump** formalizes this step from a problem to its harder halting problem, and repeating it produces an endless hierarchy of uncomputability. Uncomputable functions also turn up far from computer science: in number theory, as Hilbert's tenth problem showed; in tilings; in group theory; and in dynamical systems that are rich enough to simulate a computer.

The last point has consequences for physics. If a physical system can encode universal computation, some questions about its long-term behaviour become undecidable, so even perfect knowledge of its local laws need not give a general method of prediction. The reverse question is whether nature could *compute* an uncomputable function. Some mathematical models of physics use exact real numbers that carry infinitely much information, but a device would need to prepare, preserve and measure infinite precision, which seems impossible in practice, and there is no accepted evidence of such hypercomputation.

Uncomputable functions show that mathematical possibility is much larger than algorithmic procedure. There are precise input-output relations that no general program can follow, and computation occupies a vast but bounded region inside them. Most everyday computer science lives well inside that region, where the question changes from whether something can be computed to whether it can be computed efficiently. That is the subject of computational complexity.
