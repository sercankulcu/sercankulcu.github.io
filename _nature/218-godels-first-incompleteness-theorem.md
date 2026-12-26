---
title: "Gödel's First Incompleteness Theorem"
date: 2026-01-15
description: "Gödel's first incompleteness theorem is stated with its hypotheses, sketched through the diagonal sentence and illustrated by Goodstein's theorem."
permalink: /nature/218-godels-first-incompleteness-theorem/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 218
tags:
   - godel
   - incompleteness
   - arithmetic
   - provability
   - formal-systems
---

In 1931 Kurt Gödel, then a young logician at the University of Vienna, published a paper titled "On Formally Undecidable Propositions of *Principia Mathematica* and Related Systems I". Very roughly, it proved that any consistent, effectively axiomatized formal system strong enough to express basic arithmetic contains statements it can neither prove nor refute. The result changed how we understand the limits of formal reasoning, and it is also one of the most misquoted theorems in mathematics. So it helps to begin with what it does not say. It does not say that mathematics is unreliable, that nothing can be proved, that truth is unknowable, that computers are useless, or that humans are automatically superior to machines. It says something precise about a particular class of formal systems.

## The hypotheses

Three conditions define that class. First, the system must be strong enough to represent a certain amount of arithmetic; a weak theory called Robinson arithmetic is already enough, and Peano Arithmetic and ZFC are far more than enough. Second, it must be effectively axiomatized: its axioms and rules are given in a way that allows proofs to be checked, and listed, by a mechanical procedure. Third, it must satisfy a suitable consistency condition.

Arithmetic matters because it can encode finite sequences, and therefore formulas, proofs and computations. This is the job of Gödel numbering. Every symbol, every formula and every proof receives a number, and a relation such as "$$p$$ is a valid proof of formula $$q$$" becomes an arithmetic relation between numbers. Inside the theory we can then define a formula

$$
Prov(x)
$$

meaning, informally, "the sentence with Gödel number $$x$$ is provable in this theory". The theory can now talk, in code, about its own proofs.

## The argument

The diagonal lemma provides a sentence $$G$$ such that

$$
T\vdash G\leftrightarrow \neg Prov(\ulcorner G\urcorner)
$$

Informally, $$G$$ says: **$$G$$ is not provable in $$T$$**. As [an earlier piece described](/nature/210-godel-numbering/), this is self-reference by encoding, not by any mysterious power of words.

Suppose that

$$
T\vdash G
$$

Then there really is a formal proof of $$G$$, and since checking a proof is a simple arithmetic computation, $$T$$ can verify that this particular number codes a proof of $$G$$. So $$T$$ proves $$Prov(\ulcorner G\urcorner)$$. But because $$T$$ also proves $$G$$, it proves $$\neg Prov(\ulcorner G\urcorner)$$. A consistent theory cannot do both, so

$$
T\nvdash G
$$

Now look at what $$G$$ says: that it is not provable in $$T$$. We have just shown, reasoning from outside the system and assuming its consistency, that this is the case. So $$G$$ is true in the standard natural numbers.

This is why $$G$$ is not a version of the liar paradox. The liar sentence, "This sentence is false", is false if true and true if false. Gödel's sentence says "This sentence is not provable", and because truth and provability are different properties, the argument ends not in paradox but in incompleteness.

For full incompleteness we also need $$T$$ not to prove the negation. Gödel's original proof established

$$
T\nvdash \neg G
$$

under a stronger hypothesis called **$$\omega$$-consistency**, which roughly forbids a theory from proving "some number has property $$P$$" while also proving, for each particular number, that it lacks $$P$$. In 1936 J. Barkley Rosser found a cleverer sentence, roughly "if I am provable, then my negation has a shorter proof", for which ordinary consistency is enough. That is why modern statements use plain consistency. In its standard modern form, the theorem says that any consistent, effectively axiomatized theory $$T$$ strong enough to represent a suitable amount of arithmetic is incomplete: there is a sentence $$G$$ with

$$
T\nvdash G
$$

and

$$
T\nvdash\neg G
$$

## What "incomplete" means

"Incomplete" here describes a theory that leaves some sentence undecided. It does not mean that the proof calculus of first-order logic is incomplete; Gödel's own completeness theorem of 1929 remains true. The completeness theorem says every logical consequence of a set of axioms has a proof. The incompleteness theorem says a particular arithmetic theory does not have every arithmetic truth among its consequences. Different targets, no contradiction.

The two theorems together explain why first-order arithmetic has non-standard models. If $$T$$ decides neither $$G$$ nor its negation, then both

$$
T+G
$$

and

$$
T+\neg G
$$

are consistent, and by the completeness theorem each has a model. When we call $$G$$ "true", we mean true in the standard model

$$
\mathbb{N}=\{0,1,2,\ldots\}
$$

while some non-standard models of $$T$$ satisfy $$\neg G$$. The axioms do not pin down one intended structure, and truth always has to be tied to an interpretation.

Can we simply add $$G$$? Yes: the theory

$$
T'=T+G
$$

proves $$G$$ trivially. But $$T'$$ is still effectively axiomatized, consistent and strong enough, so it has its own undecided sentence $$G'$$. We can strengthen theories again and again, but no consistent, effectively axiomatized, sufficiently strong theory captures every truth of standard arithmetic. The set of all sentences true in $$\mathbb{N}$$, called true arithmetic, is complete, since for each sentence either it or its negation is true. But true arithmetic is not effectively axiomatizable. Completeness can be bought only by giving up the mechanical checkability of proofs.

This is a structural ceiling on mechanization, and it is not a matter of human ignorance. The undecided sentence is not one for which "nobody has found a proof yet"; relative to $$T$$ there is no proof, and that is a theorem about the system. At the same time unprovability is always relative: a sentence unprovable in $$T$$ may be provable in a stronger theory $$U$$, so the right question is always "unprovable from which axioms?"

## Natural examples

Gödel's sentence is artificial, built for the purpose. Later mathematics found natural statements independent of familiar axiom systems. Gödel himself (1938) and Paul Cohen (1963) together showed that the Continuum Hypothesis is independent of ZFC, although by methods quite different from the incompleteness proof. Other examples involve combinatorial principles and statements about large cardinals.

Within arithmetic, the most striking example is Goodstein's theorem. In 1944 Reuben Goodstein defined sequences by a simple rule: write a number in "hereditary" base 2, with even the exponents written in base 2; replace every 2 by 3 and subtract 1; write the result in hereditary base 3, replace every 3 by 4 and subtract 1; and so on. Starting from 3, the sequence goes 3, 3, 3, 2, 1, 0. Starting from 4, the numbers grow enormously for an astronomically long time. Goodstein proved that every such sequence nevertheless reaches 0. In 1982 Laurie Kirby and Jeff Paris showed that this true statement cannot be proved in Peano Arithmetic; its proof needs transfinite induction up to the ordinal $$\varepsilon_0$$, which lies beyond Peano Arithmetic. A few years earlier, in 1977, Jeff Paris and Leo Harrington had found a variant of Ramsey's theorem with the same property. These results showed that unprovability is not limited to self-referential curiosities.

## Minds, machines and inexhaustibility

Does Gödel show that mathematics is inexhaustible? In one clear sense, yes: any fixed effective, sufficiently strong, consistent theory can be extended by truths it cannot prove. But the theorem is formal and conditional, and should not be turned into mysticism.

The same caution applies to the familiar argument that humans can see that $$G$$ is true, and so humans are not machines. The reasoning is too quick. To infer that $$G$$ is true, we must assume that $$T$$ is consistent, and humans have no infallible way of establishing that for complicated theories. Nor is a machine confined to one theory forever. It can be programmed to add axioms, move to stronger systems and reason about other systems from outside. Gödel limits each fixed effective system; he does not freeze all computation into one theory.

The theorem is also constructive in spirit. Gödel did not merely show that some truth must be missing. Given a suitable theory $$T$$, his method produces a specific sentence tied to $$T$$'s own provability. The architecture is always the same: formalize arithmetic, encode syntax as numbers, represent proof inside the theory, diagonalize to obtain self-reference, and read off the limit. A system can be precise, consistent, mechanically checkable and mathematically powerful, and still fail to decide every arithmetic statement it can express. The limit comes from the system's strength, its ability to describe itself, not from any weakness. The slogan most often attached to this result, "true but unprovable", raises questions of its own: true in which model, unprovable in which theory, and how do we know? Without answers to them the slogan says less than it seems to, while the theorem says exactly what it means.
