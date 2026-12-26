---
title: 'What Can Be Computed?'
date: 2026-01-25
description: "The Church-Turing thesis, counting, the halting problem, Rice's theorem, Hilbert's tenth problem, tilings and reductions draw the boundary of the computable."
permalink: /nature/228-what-can-be-computed/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 228
tags:
   - computability
   - turing
   - church
   - undecidability
   - algorithms
---

Computers keep getting faster, memory keeps growing and algorithms keep improving. It is tempting to think that enough engineering will eventually solve every precisely stated problem. Computability theory, born in the 1930s before any electronic computer existed, says no. Some problems are not merely difficult or expensive. They are impossible for any algorithm at all, and this can be proved with the same certainty as a theorem in geometry.

## Many Models, One Boundary

To prove that something cannot be computed, we first need a precise idea of what computing means. A function

$$
f:\mathbb{N}\rightarrow\mathbb{N}
$$

is computable if there is an effective procedure that, for every valid input $$n$$, halts and returns $$f(n)$$. "Effective procedure" is an informal phrase, so in the mid-1930s several people tried to make it exact. Alonzo Church used the lambda calculus, Kurt Gödel and Stephen Kleene used recursive functions, and in 1936 Alan Turing described his abstract machines with a tape, a head and a finite table of rules. Later came register machines and many other models.

The remarkable discovery was that all of these models compute exactly the same class of functions. The **Church–Turing thesis** turns this convergence into a claim: anything that can be computed by an effective mechanical procedure can be computed by a Turing machine. It is called a thesis rather than a theorem because it links an informal idea to a formal one, so it cannot be proved in the usual way. But every serious attempt to define computation since then has landed on the same boundary, which is why the theory is so robust. It also means that the exact machine model does not matter, as long as it has ordinary Turing power.

## Counting Shows the Gap

The first hint that the boundary leaves most things outside comes from a simple count. A real number is **computable** if some algorithm can produce approximations to it with any desired precision. Rational numbers are computable, and so are familiar constants such as $$\sqrt2$$, $$\pi$$ and $$e$$, even though their decimal expansions never end.

But every program is a finite string of symbols, so programs can be listed one after another, and there are only countably many of them. The real numbers, as Georg Cantor showed, are uncountable. So almost all real numbers are uncomputable: no finite program generates their digits. The strange part is that we almost never meet such numbers. The mathematics we can write down occupies a tiny, structured corner of the real line. There are also [explicit examples of uncomputable functions](/nature/230-uncomputable-functions/), but the point here is only that the boundary exists and that most of mathematical reality lies beyond it.

## Problems Without Algorithms

Computability also applies to yes-or-no questions. A set is **decidable** if some algorithm always answers whether a given object belongs to it. "Is this number even?", "Is it prime?" and "Is this propositional formula satisfiable?" are all decidable. A weaker property is being **recognizable** (also called recursively enumerable): if the answer is yes, some program eventually confirms it, but if the answer is no, the program may run forever.

The most famous example is the halting problem: given a program and an input, will the program eventually stop? Turing showed in his 1936 paper that no algorithm can answer this for every case, although it is recognizable, because we can always run the program and wait. This is [the halting problem](/nature/229-the-halting-problem/). The important point here is the meaning of "uncomputable". It does not say that nobody has found an algorithm yet. It says that no such algorithm can exist. An immediate consequence is the **Busy Beaver** function, introduced by Tibor Radó in 1962, which grows faster than every computable function; [it gets its own treatment](/nature/230-uncomputable-functions/) two essays from now.

Once one undecidable problem is known, many others follow. In 1953 Henry Gordon Rice published what is now called **Rice's theorem**: every nontrivial property of the function a program computes is undecidable. "Does this program ever print 0?", "Does it compute a constant function?", "Does it accept every input?" and "Do these two programs compute the same thing?" all fall under it. Syntactic questions, such as whether a program is grammatically valid, are usually easy. Questions about what a program *does* are, in general, impossible. Meaning is computationally harder than form.

## Undecidability Across Mathematics

What makes the theory so striking is that uncomputability is not confined to questions about programs. In 1900 David Hilbert listed twenty-three problems for the coming century. The tenth asked for a method to decide whether any polynomial equation with integer coefficients has an integer solution. In 1970 Yuri Matiyasevich, completing work by Martin Davis, Hilary Putnam and Julia Robinson, proved that no such method exists. A plain question in number theory turned out to be equivalent to the halting problem.

The same thing happened elsewhere. Emil Post found his **correspondence problem** in 1946: given a set of dominoes with a string on the top and a string on the bottom, can you line up copies so that the top and bottom read the same? It is undecidable. Pyotr Novikov in 1955 and William Boone in 1958 showed that the word problem for groups, which asks whether two symbolic expressions name the same element, is undecidable for some finitely presented groups. And in 1966 Robert Berger proved that there is no general method to decide whether a finite set of tile shapes, given matching rules, can tile the infinite plane. A puzzle that looks purely geometric can secretly encode a computer.

The tool behind most of these proofs is **reduction**. If problem A is known to be undecidable, and an algorithm for B could be turned into an algorithm for A, then B must be undecidable too. Formally, a many-one reduction is a computable transformation $$f$$ that maps any instance $$x$$ of A to an instance $$f(x)$$ of B such that

$$
x\in A \iff f(x)\in B
$$

If B were decidable, A would be decidable as well, so B inherits the impossibility. Reductions do more than prove hardness. They reveal hidden structure, showing that a tiling puzzle or a Diophantine equation contains the full power of computation.

## Levels Beyond the Boundary

"Uncomputable" is not one uniform category. Some undecidable problems, like halting, are still recognizable; others, like non-halting, are not even that. Turing himself imagined in 1939 an **oracle machine**, an ordinary machine that can ask a black box for answers it could not compute itself. A machine with an oracle for the halting problem solves more problems, but it has its own halting problem that it cannot solve, and so on upward. Comparing problems by how much they would help each other leads to the **Turing degrees**, while the **arithmetical hierarchy** classifies sets by the number of alternating quantifiers needed to define them. The region beyond computability has a detailed internal structure.

Could physics break out of it? Researchers have proposed models of **hypercomputation** that use infinite time, exotic spacetimes or exact real-number operations. Idealized analog computers that store real numbers with infinite precision can appear to exceed Turing machines. But mathematical models can assume infinite precision, infinite memory and unbounded acceleration, while physical reality may not allow any of them, and no such device has ever been built. Quantum computers, often mentioned in this context, change how fast some problems can be solved, but standard quantum computation computes exactly the same functions as a Turing machine.

## What the Boundary Means

A few misunderstandings are worth clearing up. First, computable does not mean feasible. Factoring a large number is computable, and chess is a finite game, yet the resources needed may be overwhelming; that is the subject of complexity theory, which studies life inside the boundary. Second, undecidability concerns one algorithm handling an infinite family of instances. Any single finite question has an answer that could, in a trivial sense, be written in a lookup table. Third, no increase in speed, memory or parallelism produces a universal decider for an undecidable problem, because the obstacle is logical structure, not resources.

Finally, undecidable does not mean that particular cases are hopeless. Human mathematicians solve individual instances all the time, and formal theories prove many cases. What fails is a single method that covers every case. This is the same landscape that Gödel's incompleteness theorems describe from the side of proof: no fixed effective theory strong enough for arithmetic can settle every arithmetical truth. Computation is enormously powerful, but its limits are mathematically sharp, and the discovery of those limits is one of the field's greatest achievements. The most famous of them, the one Turing used to draw the boundary in the first place, is the halting problem.
