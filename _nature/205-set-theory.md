---
title: 'Set Theory'
date: 2026-01-02
description: "Starting from membership and the empty set, set theory builds numbers, compares infinities with Cantor, sets out ZFC and meets the continuum hypothesis."
permalink: /nature/205-set-theory/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 205
tags:
   - set-theory
   - foundations
   - infinity
   - mathematics
---

A set is a collection, and that is almost all there is to say about it at first. Yet this plain idea became the standard foundation of modern mathematics. Numbers, functions, relations, spaces and infinities can all be described as sets, and the whole of ordinary mathematics can be derived from a short list of axioms about them. Set theory also forced mathematicians to face some of the deepest problems in formal thought, from paradoxes to questions that the axioms cannot answer at all.

Everything starts with one relation, membership:

$$
x \in A
$$

meaning that $$x$$ is a member of the set $$A$$. The first principle is **extensionality**: two sets are equal if they have exactly the same members. In symbols, if

$$
\forall x\,(x\in A \leftrightarrow x\in B)
$$

then

$$
A=B
$$

A set is nothing more than its members. It has no order, no colour and no name of its own. The set of even primes and the set containing only the number 2 are the same set.

## Building everything from nothing

The simplest set is the **empty set**, written $$\varnothing$$ or $$\{\}$$, which has no members at all. It may look useless, but in 1923 John von Neumann showed that the natural numbers can be built from it alone:

$$
0=\varnothing
$$

$$
1=\{0\}
$$

$$
2=\{0,1\}
$$

$$
3=\{0,1,2\}
$$

Each number is the set of all smaller numbers, so the number $$n$$ has exactly $$n$$ members, and "$$m$$ is less than $$n$$" simply means $$m \in n$$. From the natural numbers one can go on to build the integers, the rationals and the real numbers, each as sets of earlier objects.

Other mathematical objects follow the same pattern. A set $$A$$ is a **subset** of $$B$$, written $$A\subseteq B$$, if every member of $$A$$ belongs to $$B$$. An ordered pair, which must remember which element comes first, can be coded as $$(a,b) = \{\{a\},\{a,b\}\}$$, a trick due to Kazimierz Kuratowski in 1921. With pairs, a relation between $$A$$ and $$B$$ becomes a set of pairs, $$R\subseteq A\times B$$, and a function becomes a relation in which each input has exactly one output. Groups, graphs and topological spaces are then sets equipped with extra relations or operations. In this sense set theory is a substrate: a single kind of object underneath very different-looking mathematics.

This does not mean that mathematicians believe the number 2 really is the set $$\{\varnothing, \{\varnothing\}\}$$. A representation shows that a foundation is strong enough to model something; it does not settle what that thing is. Set theory is also not the only possible foundation. Type theory and category-theoretic foundations are serious alternatives, and modern proof assistants such as Lean and Coq are built on type theory.

## Sizes of infinity

The **power set** of $$A$$, written $$\mathcal{P}(A)$$, is the set of all its subsets. If $$A$$ is finite with $$n$$ elements, then

$$
\lvert\mathcal{P}(A)\rvert=2^n
$$

Georg Cantor proved something much stronger in 1891: for every set $$A$$, finite or infinite,

$$
\lvert A\rvert<\lvert\mathcal{P}(A)\rvert
$$

The proof is short. Suppose some function $$f$$ matched each element $$a$$ of $$A$$ with a subset $$f(a)$$. Form the set $$D$$ of all elements $$a$$ with $$a \notin f(a)$$. Then $$D$$ differs from every $$f(a)$$ at the element $$a$$ itself, so $$D$$ is missed and $$f$$ cannot reach every subset. Applying the theorem again and again gives an endless ladder of larger and larger infinities.

Two infinite sets have the same size when their elements can be paired off one-to-one. The natural numbers $$\mathbb{N}$$, the integers and, more surprisingly, the rationals all have the same size; they are **countably infinite**. The real numbers are not. Cantor first proved this in 1874, and his later diagonal argument shows that any list of real numbers misses at least one: build a number whose $$n$$-th digit differs from the $$n$$-th digit of the $$n$$-th number on the list. So

$$
\lvert\mathbb{R}\rvert>\lvert\mathbb{N}\rvert
$$

The diagonal idea behind both proofs will return many times in this series, in Gödel's incompleteness theorem and in Turing's halting problem.

## Axioms after the paradox

Early set theory assumed that any property defines a set. Russell's paradox, the set of all sets that are not members of themselves, $$R=\{x\mid x\notin x\}$$, showed that this unrestricted comprehension leads to contradiction, as [the earlier piece on paradoxes](/nature/189-paradoxes/) explained. The lesson for set theory was that not every describable collection can be treated as a set.

Ernst Zermelo's answer, published in 1908, was to replace free set formation with axioms that say exactly how sets may be built. Abraham Fraenkel and Thoralf Skolem strengthened his system in 1922, and the result is **Zermelo–Fraenkel set theory**, or ZF; with the Axiom of Choice added it is called **ZFC**. The main axioms are easy to state:

- **Separation**: from an existing set $$A$$, we may form the subset of members of $$A$$ that satisfy a property. Because we always start inside some set, Russell's collection can never be formed.
- **Pairing**: for any $$a$$ and $$b$$, the set $$\{a,b\}$$ exists.
- **Union**: for a set $$A$$, the set $$\bigcup A$$ of all members of members of $$A$$ exists.
- **Power set**: $$\mathcal{P}(A)$$ exists for every set $$A$$.
- **Infinity**: there is an infinite set. Without this axiom, finite constructions would never produce the natural numbers as one completed whole; infinity enters by decision, not by proof.
- **Replacement**: applying a definable operation to every member of a set gives another set. This was Fraenkel's and Skolem's main addition, and it is needed to build very large sets.
- **Foundation**: there are no infinitely descending membership chains, which in particular rules out $$x\in x$$.

The ZF axioms are themselves formulated in first-order logic. The logic supplies variables, quantifiers and rules of inference; the axioms supply the content. Keeping the two apart matters, because results such as the Löwenheim–Skolem theorem apply to ZFC precisely because it is a first-order theory.

The **Axiom of Choice** says that for any collection of nonempty sets, there is a way to pick one element from each. For finitely many sets this is obvious. For infinitely many it is a real assumption, because the axiom gives no rule for the choice. Zermelo stated it in 1904 to prove that every set can be well-ordered, and within ZF the Axiom of Choice is equivalent to that **Well-Ordering Theorem** and to **Zorn's Lemma**, which algebraists use to show, for example, that every vector space has a basis. It also has strange consequences, of which the Banach–Tarski paradox, discussed earlier in the series, is the most famous: it concerns non-measurable pieces that no physical cutting could produce.

## Questions the axioms cannot answer

Cantor asked whether there is any set larger than $$\mathbb{N}$$ but smaller than $$\mathbb{R}$$, that is, any cardinality strictly between

$$
\lvert\mathbb{N}\rvert
$$

and

$$
\lvert\mathbb{R}\rvert
$$

He believed there was none. This is the **Continuum Hypothesis**, and David Hilbert placed it first on his famous list of problems in 1900. The answer turned out to be that ZFC cannot decide it. In 1938 Kurt Gödel built a model of set theory, the constructible universe, in which the hypothesis is true, showing that it cannot be disproved from ZFC if ZFC is consistent. In 1963 Paul Cohen invented the method of forcing and built models in which it is false, showing that it cannot be proved either. Cohen received the Fields Medal in 1966 for this work.

So a foundation can be strong enough to express a natural question and still be silent about its answer. Set theorists have since studied stronger axioms, especially **large cardinal** axioms that assert the existence of enormous infinite sets. These axioms form a rough hierarchy of strength, and each one settles questions that weaker systems leave open, though none of the standard ones settles the Continuum Hypothesis.

At the other end of the scale, sets are also the everyday language of computing: the possible states of a machine, the strings a grammar accepts, the records in a database. Many questions about formal systems reduce to whether some object belongs to some set, and later in the series we will ask when membership can be decided by an algorithm, which leads to recursive and recursively enumerable sets. Set theory began as a way to speak about collections and became the place where mathematics tests what its own axioms can and cannot reach.
