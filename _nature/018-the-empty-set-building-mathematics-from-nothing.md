---
title: 'The Empty Set: Building Mathematics from Nothing'
date: 2025-06-29
description: "Through extensionality and vacuous truth, the essay shows how von Neumann built the natural numbers from the empty set, and why null and empty differ in code."
permalink: /nature/018-the-empty-set-building-mathematics-from-nothing/
chapter: 2
chapter_title: 'Nothing'
order: 18
tags:
   - set-theory
   - mathematics
   - foundations
   - zero
---

The empty set contains nothing, but it is not nothing. This is one of the cleanest examples of how mathematics formalises absence. The empty set is written $$\varnothing$$, or sometimes $$\{\}$$, and it has no elements. Yet it can itself be an element of another set, be compared with other sets, appear in proofs and sit inside larger constructions. From this apparently minimal object, mathematicians have built surprisingly rich structures, including the natural numbers.

The difference between "nothing" and "an empty collection" is familiar from daily life. "There is no box" and "there is a box with nothing in it" are different statements: in the second case you can pick up the box, label it and put it on a shelf. Set theory makes the same distinction. "No set exists" and "the empty set exists" are different claims. The empty set is a collection with zero members, a mathematical object whose defining feature is that it has no elements.

## One Empty Set, Many Strange Truths

There is only one empty set. Suppose there were two, $$A$$ and $$B$$. In standard set theory two sets are equal when they have exactly the same elements; this is the principle of extensionality. $$A$$ and $$B$$ have exactly the same elements, namely none, so they are equal. A set is determined entirely by its members, and once membership is empty, nothing is left to tell two empty sets apart.

The number of elements of a set is its **cardinality**, and for the empty set

$$|\varnothing| = 0$$

This links the empty set closely to zero: zero measures the size of the empty set. They are still different things in ordinary mathematics. One is a set and the other is a number, and they can be connected formally without being identical.

A more surprising theorem says that

$$\varnothing \subseteq A$$

for every set $$A$$. To say that the empty set is a subset of $$A$$ means that every element of the empty set is also an element of $$A$$. Since the empty set has no elements, there is nothing that could break this condition, so the statement is true. This is called **vacuous truth**. The sentence "every dragon in this room is wearing a hat" is, in formal logic, true if there are no dragons in the room, because no dragon provides a counterexample. It feels odd because everyday speech usually suggests that the dragons exist, but logic separates the universal claim ("all dragons here wear hats") from the existential one ("there are dragons here").

Vacuous truth is not a trick. It lets definitions and theorems work uniformly. Without it, every statement about "all elements" of a collection would need a special exception for the empty case, and mathematics would fill up with awkward clauses. Formal systems gain power by handling boundary cases consistently, and absence is built into the rules instead of being treated as an exception.

## Building the Numbers

The **power set** of a set is the set of all its subsets. The empty set has exactly one subset, itself, so

$$\mathcal{P}(\varnothing) = \{\varnothing\}$$

The two sides look similar but are very different. $$\varnothing$$ has zero elements, while $$\{\varnothing\}$$ has one element, the empty set. An empty bag and a bag containing an empty bag are not the same thing. Keep nesting and the pattern grows:

$$\varnothing$$

$$\{\varnothing\}$$

$$\{\varnothing, \{\varnothing\}\}$$

The first has 0 elements, the second 1, the third 2. Structure appears without any physical objects, just by organising sets in relation to one another.

This leads to one of the most elegant constructions in the foundations of mathematics, published by John von Neumann in 1923. He defined

$$0 = \varnothing$$

$$1 = \{0\} = \{\varnothing\}$$

$$2 = \{0,1\}$$

$$3 = \{0,1,2\}$$

and so on, so that each natural number is the set of all smaller natural numbers. A pleasant consequence is that the number $$n$$ is a set with exactly $$n$$ elements, and "less than" becomes simply "is an element of."

Why represent 3 as a set containing 0, 1 and 2? Nobody suggests that children should think of three apples as nested sets. The aim is logical unity. Foundational mathematics tries to build complex concepts from a small number of basic ones. If numbers can be represented as sets, arithmetic can be placed inside set theory, and its operations and relations can be constructed step by step. From the empty set and a few set-forming operations one can go on to build ordered pairs, relations, functions, the integers, the rationals, the real numbers and much of ordinary mathematics.

It would be misleading, though, to say that mathematics is built "from nothing." The construction already assumes logical rules, axioms, operations and definitions. In the Zermelo–Fraenkel axioms, the standard foundation developed from Ernst Zermelo's system of 1908, the existence of the empty set is either stated directly as an axiom or derived from the other axioms, depending on the presentation. Once one empty set exists, extensionality makes it unique. Even emptiness lives inside an axiomatic framework, and that framework is not nothing.

## Kinds of Absence in Practice

The empty set is not only foundational decoration; it turns up constantly. The intersection of two sets with no common members is empty. An equation may have an empty solution set, as $$x^2 = -1$$ does among the real numbers. A graph may have no edges, a formal language may contain no strings with some property, a database query may return no rows, and an algorithm often starts by creating an empty list and filling it.

These everyday cases show why it matters to keep different kinds of absence apart. An empty collection is a valid collection with zero elements, while an undefined value may have no meaningful value at all. A query that returns zero rows is different from a query that failed. Computer science makes this concrete with several related but distinct objects:

- `0`: a numerical value,
- `""`: an empty string,
- `[]`: an empty sequence in many languages,
- `∅`: an empty set,
- `null`: often a marker for a missing or absent reference.

They can all look like forms of "nothing," but they behave differently: you can take the length of `""` and get 0, while asking for the length of `null` usually crashes the program. Confusing them is a classic source of bugs. Tony Hoare, who introduced the null reference in the ALGOL W language in 1965, later called it his "billion-dollar mistake." There is no single working concept of nothing; absence comes in types.

The empty set also brings back a question postponed earlier in this chapter: what does it mean for a mathematical object to exist? The empty set is not located in space and has no mass, yet within a formal theory we can prove that it exists under the axioms. This is a different sense of existence from physical existence, and later posts will look at mathematical realism, formal systems and proof in more depth. For now it is enough to see that what counts as existing depends partly on the domain we are talking about.

This chapter has now moved from metaphysical nothingness to two precise mathematical notions, zero and the empty set. Neither is nothing, and both formalise absence. The next post returns to physics and to a more concrete question. If we remove all the matter from a region of space, classical intuition says we are left with a vacuum. Modern physics complicates that picture at once, since an empty region may still contain spacetime, fields and the possibility of new particles, so we have to ask whether empty space is really empty.
