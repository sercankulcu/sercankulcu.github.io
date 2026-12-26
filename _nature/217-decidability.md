---
title: 'Decidability'
date: 2026-01-14
description: "Decidable and undecidable problems are mapped, from SAT and Presburger arithmetic to the halting problem, Tarski's decidable reals and Rice's theorem."
permalink: /nature/217-decidability/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 217
tags:
   - decidability
   - algorithms
   - logic
   - computability
   - decision-problem
---

A mathematical problem may have a correct answer for every input without there being any algorithm that can always find it. That gap is the subject of **decidability**. A problem is decidable when some mechanical procedure accepts any valid input, always halts, and returns the correct yes-or-no answer. The previous pieces built the tools; here we look at where the line between decidable and undecidable actually falls, and it falls in some unexpected places.

## Decision problems and deciders

A **decision problem** asks a yes-or-no question about each input. Is this integer prime? Is this Boolean formula satisfiable? Does this program halt? Is this first-order formula logically valid? A **decider** is an algorithm that always halts, answering yes for the inputs in the target set and no for the rest. In other words, a set $$A$$ is decidable when its characteristic function

$$
\chi_A(x)=
\begin{cases}
1 & x\in A\\
0 & x\notin A
\end{cases}
$$

is computable by an algorithm that always finishes. Even numbers are the simplest example: compute

$$
n\bmod 2
$$

and answer yes if the remainder is 0. Primality is decidable too, since trial division always terminates, even if it is slow for large numbers.

Decidability says nothing about cost. Boolean satisfiability (SAT) asks whether a propositional formula has a satisfying assignment, and a brute-force algorithm settles it by trying all

$$
2^n
$$

assignments of $$n$$ variables. That may be astronomically slow, and SAT is the classic NP-complete problem, yet it is decidable. Propositional validity is decidable for the same reason: a truth table has finitely many rows. Complexity asks how costly a problem is; computability asks whether it can be solved at all.

## Where logic becomes undecidable

First-order logic is different. Gödel's completeness theorem guarantees that every valid first-order formula has a proof, so systematic proof search recognises the valid formulas. But in 1928 David Hilbert and Wilhelm Ackermann posed the *Entscheidungsproblem*, the "decision problem": find a method that always decides whether a first-order formula is valid. In 1936 Alonzo Church showed that no such method exists, and Alan Turing reached the same conclusion independently by proving that the **halting problem** is unsolvable.

Turing's argument is a diagonal one. Suppose a program

$$
H(P,x)
$$

always correctly answered whether program $$P$$ halts on input $$x$$. Build a new program that takes $$P$$, asks $$H$$ what $$P$$ does on its own code, and then does the opposite: loops forever if $$H$$ says it halts, halts if $$H$$ says it loops. Running this program on its own code produces a contradiction whichever answer $$H$$ gives, so $$H$$ cannot exist. The structure is the same as Cantor's diagonal argument and Gödel's self-referential sentence, which is why the three results are so often taught together.

As [the earlier piece on recursively enumerable sets](/nature/214-recursive-and-recursively-enumerable-sets/) showed, the halting problem and first-order validity are still semi-decidable: a yes can always be confirmed eventually, while a no may never be. The same holds for theoremhood in any effectively axiomatized theory, since we can list all proofs and wait.

There is one important situation in which the waiting must end. Suppose a consistent, effectively axiomatized theory is complete, so that for every sentence $$P$$ it proves either

$$
P
$$

or

$$
\neg P
$$

Then we can search for a proof of $$P$$ and a proof of $$\neg P$$ at the same time, and one of the searches is guaranteed to succeed. Such a theory is decidable. Read backwards, this is a powerful tool: if we can show that a theory is undecidable, it cannot be both complete and effectively axiomatized. This connection is one route to Gödel's first incompleteness theorem.

## Unexpected islands of decidability

Where exactly does undecidability begin in arithmetic? In 1929 Mojżesz Presburger showed that the first-order theory of the natural numbers with addition alone, now called **Presburger arithmetic**, is complete and decidable. Add multiplication, and everything changes: the theory of the natural numbers with both addition and multiplication is undecidable, and no effectively axiomatized consistent theory captures all of its truths. A small increase in expressive power crosses a major boundary.

Mathematical sophistication alone does not cause undecidability, though. Alfred Tarski proved around 1930, and published in 1948, that the first-order theory of real closed fields, which covers the algebra of the real numbers with addition, multiplication and order, is decidable. Since the integers cannot be defined inside it, the halting problem cannot be encoded there. As a consequence, elementary Euclidean geometry, suitably formalised, is decidable too. The reals are in this sense tamer than the integers.

The integers produce undecidability even in very concrete questions. Hilbert's tenth problem asked for an algorithm to decide whether a polynomial equation with integer coefficients has an integer solution. The work of Martin Davis, Hilary Putnam, Julia Robinson and finally Yuri Matiyasevich in 1970 showed that no such algorithm exists. Undecidability is not only about strange self-referential programs; it lives in ordinary-looking equations.

## Living with undecidability

The same limits shape computing. The syntax of a programming language is decidable, since a parser always finishes, but semantic questions about what programs do usually are not. **Rice's theorem**, proved by Henry Rice in his 1951 doctoral work, says that every non-trivial property of the function a program computes, as opposed to its text, is undecidable. Questions about a program's run often share this fate: "Will this variable ever be null here?" cannot be answered perfectly for all programs.

Language designers respond by limiting power. Type systems are usually designed so that type checking is decidable, because a compiler must finish. Type inference in ML-style languages, based on the Hindley–Milner system, always terminates, while full type inference for more expressive systems such as System F is known to be undecidable. Static analysers, verifiers and model checkers use conservative approximations, time limits, restricted languages and heuristics. A problem can be undecidable in general and still tractable in the cases that matter in practice.

None of this shows that humans can decide what machines cannot. If no algorithm decides a problem, people have no guarantee of deciding it either; they also fail, disagree and give up. Undecidability is a limit on uniform effective procedures, not evidence of special human powers.

One last point concerns words. "Undecidable" is used in two related but different senses. A sentence $$P$$ is undecidable in a theory $$T$$, or independent of it, when

$$
T\nvdash P
$$

and

$$
T\nvdash\neg P
$$

That is a property of one sentence relative to one theory. A problem is algorithmically undecidable when no single algorithm answers all of its instances correctly. The halting problem is undecidable in the second sense; the Continuum Hypothesis is undecidable in ZFC in the first.

Decidability asks whether truth in a domain can be turned into a procedure that always stops. For propositional logic, Presburger arithmetic and the real numbers, it can. For first-order logic in general, for full arithmetic and for program behaviour, it cannot, even though the answers to individual questions are perfectly definite. Hilbert's hope for a general decision method failed, but the failure was itself a precise mathematical theorem. To prove that no algorithm exists, someone first had to say exactly what an algorithm is.
