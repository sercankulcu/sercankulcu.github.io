---
title: 'Consistency'
date: 2026-01-12
description: "Explosion, relative consistency proofs from Beltrami to Gentzen and Gödel's second theorem show what consistency guarantees and what it does not."
permalink: /nature/215-consistency/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 215
tags:
   - consistency
   - formal-systems
   - contradiction
   - foundations
   - metamathematics
---

A formal system is useful only if its conclusions do not collapse into chaos. The most basic requirement for avoiding that collapse is **consistency**: a consistent system does not prove both a statement and its negation. The idea sounds simple, but asking how we could ever know that a system is consistent leads straight to one of Gödel's deepest results.

## What consistency rules out

A theory $$T$$ is syntactically consistent if there is no sentence $$P$$ for which both

$$
T\vdash P
$$

and

$$
T\vdash \neg P
$$

hold. The reason this matters is explosion. In classical logic, once a theory proves both

$$
P
$$

and

$$
\neg P
$$

every formula whatsoever becomes derivable. The theory is then **trivial**: it proves

$$
2+2=4
$$

and equally

$$
2+2=5
$$

and proof no longer distinguishes anything from anything. For ordinary classical systems, consistency is therefore equivalent to "not every sentence is provable", or to the unprovability of one fixed contradiction such as

$$
0=1
$$

though the exact formulation depends on the system.

Consistency is a property of a theory, not a statement inside it, so it belongs naturally to metamathematics. But Gödel numbering lets us encode such claims in arithmetic, and that is what makes the second incompleteness theorem possible.

There is also a semantic side. A set of sentences is satisfiable if some model makes all of them true. If a first-order theory has a model, it cannot prove a contradiction with a sound proof system, because a contradiction cannot be true in that model; a model is evidence of consistency. Gödel's completeness theorem of 1929 gives the converse for first-order logic: every syntactically consistent set of sentences has a model. For first-order theories, consistency and model existence are the same thing seen from two sides.

## Borrowed trust

Can we prove the consistency of arithmetic from principles nobody could doubt? That was the aim of David Hilbert's program in the 1920s, which hoped to secure mathematics with "finitary" reasoning about finite strings of symbols. The difficulty is that any consistency proof is carried out in some background system, and then we can ask why we should trust that system.

In practice, mathematics mostly proves **relative consistency**: if theory $$A$$ is consistent, then so is theory $$B$$,

$$
Con(A)\rightarrow Con(B)
$$

The usual method is to build a model of $$B$$ inside $$A$$. A contradiction in $$B$$ would then translate into a contradiction in $$A$$. Trust is transferred, not created from nothing.

Geometry provided the first famous case. In 1868 Eugenio Beltrami gave a model of hyperbolic geometry inside Euclidean geometry, and models by Felix Klein and Henri Poincaré followed. If non-Euclidean geometry contained a contradiction, so would Euclidean geometry. Set theory offers a modern example. Gödel showed in 1938 that if ZFC is consistent, it stays consistent when the Continuum Hypothesis is added, and Paul Cohen showed in 1963 that the same holds when its negation is added. Independence results are relative consistency results.

A stronger theory can often prove the consistency of a weaker one. Gerhard Gentzen proved the consistency of Peano Arithmetic in 1936 using transfinite induction up to the ordinal $$\varepsilon_0$$, a principle that Peano Arithmetic itself cannot prove. Comparing theories by which consistency statements they can prove gives a hierarchy of strength. In set theory, large cardinal axioms form such a ladder: each stronger axiom proves the consistency of theories lower down. Foundations do not rest on one flat layer.

## A theory vouching for itself

The surprising question is whether a sufficiently strong consistent theory can prove "I am consistent". Gödel's second incompleteness theorem says that, under standard conditions, it cannot. For a suitable effectively axiomatized consistent theory $$T$$ strong enough to represent arithmetic,

$$
T\nvdash Con(T)
$$

where $$Con(T)$$ is the arithmetic sentence expressing that no proof of a contradiction exists in $$T$$. The details matter, since $$Con(T)$$ must be formalised in a natural way for the theorem to hold.

This is not the claim that consistency can never be established. A stronger system can prove the consistency of a weaker one, as Gentzen's proof shows, and mathematicians can reason about formal systems from outside. What Gödel rules out is a system fully certifying itself with only its own resources. Hilbert's hope of securing all of mathematics from below by finitary means could not succeed in its original form, and foundational programs had to become more modest.

The history of the hypotheses also matters when reading older accounts. Gödel's original first incompleteness theorem assumed **$$\omega$$-consistency**, a stronger condition than plain consistency. Rosser showed in 1936 that plain consistency is enough. Logical results are sensitive to their assumptions, and slogans tend to drop them.

## Consistent is not the same as true

Consistency only prevents direct contradiction. Soundness, the property that everything a theory proves is true in its intended interpretation, is much stronger, and a theory can be perfectly consistent while describing the wrong structure.

There is a clean example in arithmetic itself. Let $$T$$ be Peano Arithmetic plus the axiom $$\neg Con(PA)$$, which says that Peano Arithmetic proves a contradiction. If Peano Arithmetic is consistent, then by the second incompleteness theorem it does not prove $$Con(PA)$$, so adding $$\neg Con(PA)$$ cannot create a contradiction. The new theory is consistent. Yet it proves a false statement about the natural numbers, namely that some number codes a proof of $$0=1$$ in Peano Arithmetic. Its models are non-standard ones, containing "numbers" beyond the ordinary ones that play the role of this imaginary proof. Outside mathematics the point is more familiar: a theory about the physical world can be internally consistent and still empirically false.

Consistency and completeness are also independent. A theory can be consistent but incomplete, as every sufficiently strong arithmetic theory is. An inconsistent theory is complete in a trivial way, since it proves every sentence. Some theories of weak domains, such as the arithmetic of addition alone, are both consistent and complete. For theories strong enough to handle multiplication too, Gödel shows that the two properties cannot be combined in an effectively axiomatized system.

## Contradictions in practice

The same idea has practical counterparts. A software specification that says both "output must always be encrypted" and "output must never be encrypted" permits no implementation, and formal methods tools can detect such inconsistent requirements before anyone writes code. Databases often contain conflicting records, and classical reasoning from all of them at once would derive anything. Practical systems therefore tolerate local inconsistency instead of letting it spread. Paraconsistent logics take this seriously as logic: they reject explosion and allow some contradictions without the whole theory becoming trivial. In such systems consistency is still desirable, but it is not a precondition for useful inference.

In classical mathematics, though, consistency remains the minimum condition for reliability: a system must not defeat itself by deriving incompatible claims. Every argument for it rests on some logic, some metatheory and some assumptions, so there is no view from nowhere. Trust can be transferred, compared and strengthened, but it cannot be detached from all premises, and Gödel shows that a strong enough system cannot supply the final premise for itself. The next piece turns to the two other links between proof and truth, soundness and completeness.
