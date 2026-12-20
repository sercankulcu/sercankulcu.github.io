---
title: 'Recursive and Recursively Enumerable Sets'
date: 2026-01-11
description: "Deciding a set differs from recognising its members, shown with primes, the halting set, Hilbert's tenth problem, dovetailing and theorems as an enumerable set."
permalink: /nature/214-recursive-and-recursively-enumerable-sets/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 214
tags:
   - set-theory
   - computability
   - decidability
   - algorithms
---

Some sets are easy to recognise. Given an integer, we can tell whether it is even. Given a string of bytes, we can tell whether it is valid UTF-8. Other sets are stranger: there may be a procedure that eventually confirms membership when the answer is yes, but runs forever when the answer is no. This difference between deciding and merely recognising is the subject of two central ideas in computability theory, recursive sets and recursively enumerable sets.

## Deciding membership

Take a set of natural numbers,

$$
A\subseteq \mathbb{N}
$$

For any number $$n$$ we can ask

$$
n\in A?
$$

so every set is also a yes/no problem. The set has a characteristic function

$$
\chi_A(n)=
\begin{cases}
1 & \text{if } n\in A\\
0 & \text{if } n\notin A
\end{cases}
$$

and the computational question is whether this function is computable. A set is called **recursive**, or **decidable**, if there is an algorithm that halts on every input, answers yes exactly for the members, and answers no exactly for the non-members.

The even numbers,

$$
E=\{n\in\mathbb{N}: n\text{ is even}\}
$$

form a recursive set: divide by 2, or look at the last binary digit, and the procedure always stops. The primes are recursive too. The simplest test checks divisors up to

$$
\sqrt n
$$

and much faster methods exist; in 2002 Agrawal, Kayal and Saxena even found a test that runs in polynomial time. But speed is not what decidability is about. An algorithm that needs longer than the age of the universe still decides its set, as long as it always halts in finite time. Computability asks whether an answer can be reached at all; complexity theory asks how quickly.

## Recognising membership

A set is **recursively enumerable** (also called computably enumerable or semi-decidable) if some algorithm recognises its members: when $$n\in A$$, it eventually halts and says yes; when $$n\notin A$$, it may run forever. A decider always returns yes or no. A recognizer only guarantees a yes for members, and its silence is ambiguous. If it is still running, we cannot tell whether the answer is no or whether it simply has not found the confirmation yet.

There is an equivalent way to see the same idea, which explains the name. A recursively enumerable set is one that some program can list,

$$
a_1,a_2,a_3,\ldots
$$

perhaps in no useful order and with repetitions, so that every member appears sooner or later and no non-member ever appears. "Enumerable" does not mean simple; such a set can have very complex structure. It only means a machine can produce all of its members eventually.

Every recursive set is recursively enumerable, since a decider is in particular a recognizer:

$$
Recursive \subseteq RE
$$

The inclusion is strict, and there is a neat test for the gap. A set $$A$$ is recursive exactly when both $$A$$ and its complement $$\overline A$$ are recursively enumerable. If we have recognizers for both, we run them side by side and wait; one of them must accept, and then we know the answer. Running two possibly endless computations "side by side" is done by **dovetailing**: one step of the first, one step of the second, and repeat, so that neither computation can take all the time. Dovetailing, extended to infinitely many computations, is one of the basic tools of the subject.

## The halting set

The standard example of the gap is the halting set:

$$
K=\{\langle P,x\rangle : P\text{ eventually halts on input }x\}
$$

$$K$$ is recursively enumerable: simulate $$P$$ on $$x$$, and if the simulation halts, accept. If $$P$$ never halts, the simulation never ends, which is allowed for a recognizer. But Turing proved in 1936 that no algorithm decides, for every program and input, whether the program halts. So $$K$$ is recognisable but undecidable. By the complement test, its complement, the set of non-halting pairs, cannot even be recursively enumerable. There is no universal procedure that eventually certifies every computation that runs forever. In the same year Alonzo Church reached a parallel result with his lambda calculus, and together their models made "effective procedure" a precise mathematical notion, so that limits on computation could be proved rather than guessed.

The same pattern appears in Hilbert's Tenth Problem, which asks for a method to decide whether a polynomial equation with integer coefficients has an integer solution. Solvability is recognisable: search through all tuples of integers, and if a solution exists you will find it. But Yuri Matiyasevich completed the work of Martin Davis, Hilary Putnam and Julia Robinson in 1970 by showing that no general decision method exists. A yes can be witnessed by a solution; a no may have no finite witness at all. On a finite domain an exhaustive search ends, but on an infinite domain failing to find something does not prove it is not there.

## Theorems as an enumerable set

Gödel numbering lets us apply all this to logic. Formulas, proofs and theorems become numbers, so sets of syntactic objects become sets of integers, and the same notions extend to relations such as "program $$P$$ halts on input $$x$$".

Three levels then separate clearly. The set of well-formed formulas is recursive: a parser checks a finite string against the grammar and always finishes. The relation "$$p$$ is a valid proof of formula $$f$$" is also decidable for any ordinary effective proof system, because checking each step against the rules is mechanical. But theoremhood asks whether some proof exists:

$$
\exists p\,Proof(p,f)
$$

That existential search makes the set of theorems of an effectively axiomatized theory recursively enumerable. We can list all possible proofs in order and output the last line of each valid one; every theorem eventually appears. Non-theorems are harder. If the theory is undecidable, no algorithm confirms every non-theorem, and a proof search for a formula that is not provable may simply run forever.

This is why a proof works as a certificate. Anyone who claims that a formula is a theorem can hand over a finite proof, and a machine can check it. Nothing guarantees a similar finite certificate for non-theoremhood. The pattern resembles a familiar feature of knowledge in general: positive evidence, a found witness or a written proof, can settle a question, while the absence of evidence may never become conclusive.

Recursive sets are transparent to algorithms, since both membership and non-membership can be settled. Recursively enumerable sets are only half transparent: membership can be confirmed, but non-membership may stay unresolved forever. The difference between "not yet found" and "does not exist" is one of the deepest boundaries in computation, and it will matter in the next piece, where we ask what it means for a theory never to prove both $$P$$ and $$\neg P$$, that is, to be consistent.
