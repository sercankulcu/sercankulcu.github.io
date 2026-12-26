---
title: 'Truth Is Not the Same as Proof'
date: 2025-12-14
description: "Semantic consequence and derivability are kept apart, with soundness, Gödel's completeness theorem, independent statements and Fermat's Last Theorem."
permalink: /nature/186-truth-is-not-the-same-as-proof/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 186
tags:
   - truth
   - proof
   - semantics
   - syntax
   - logic
---

A statement may be true, and a statement may be provable, but these are not the same property. The difference between them is one of the most important distinctions in logic. It is the difference between semantics and syntax: truth concerns what holds in an interpretation or structure, while proof concerns what can be derived inside a formal system by following rules. Much of twentieth-century logic is the story of how these two ideas line up, and where they come apart.

## Two Kinds of Consequence

Take arithmetic interpreted in the ordinary natural numbers $$0,1,2,3,\ldots$$. A statement is true if it correctly describes that structure; $$2+2=4$$ is true there. Truth depends on interpretation. A statement such as "every element has an inverse" is true in the integers under addition and false in the natural numbers, because $$3$$ has no natural-number partner that adds to $$0$$. Until we fix an intended interpretation, truth is relative to a model.

A proof, by contrast, is a sequence of formal expressions produced according to rules. It depends only on the axioms, the inference rules and the formal language. A **model** gives meaning to symbols; a **proof system** gives rules for manipulating them. The branch of logic that studies how the two relate is called metalogic.

Logicians use two different symbols for the two relations. We write

$$
\Gamma \models \varphi
$$

to mean that in every model where all the statements in $$\Gamma$$ are true, $$\varphi$$ is also true. This is semantic consequence. We write

$$
\Gamma \vdash \varphi
$$

to mean that there is a formal proof of $$\varphi$$ from the assumptions $$\Gamma$$. This is syntactic derivability. The two symbols look similar, but one talks about all possible interpretations and the other about strings of symbols and rules.

## Soundness and Completeness

The two relations are connected by two properties that point in opposite directions. A proof system is **sound** if $$\Gamma \vdash \varphi$$ implies $$\Gamma \models \varphi$$: everything provable is semantically valid, so the system never derives a false conclusion from true premises. A system is **complete** if $$\Gamma \models \varphi$$ implies $$\Gamma \vdash \varphi$$: everything that follows semantically can actually be proved.

Classical first-order logic has both properties. In his 1929 doctoral dissertation, Kurt Gödel proved that every semantically valid first-order formula is provable in a suitable proof system. This is **Gödel's completeness theorem**, and it is easily confused with his famous incompleteness theorems of 1931. The names sound contradictory, but they answer different questions. The completeness theorem is about the proof system of first-order logic measured against *all* models. The incompleteness theorems are about particular formal theories, strong enough to express arithmetic, measured against one *intended* model.

That intended model is the standard natural numbers. When mathematicians speak of "arithmetic truth", they usually mean truth there. A theory such as Peano Arithmetic tries to capture those truths with a handful of axioms and one general pattern for producing more, and the natural question is whether it proves every true statement about the numbers. As [a later essay shows](/nature/218-godels-first-incompleteness-theorem/), Gödel proved that it does not.

## When Proof and Truth Come Apart

If a statement cannot be derived from your current axioms, that does not make it false. The axioms may simply be too weak, or the statement may be independent of them, true in some models of the axioms and false in others. The continuum hypothesis is the standard example: Gödel (1940) and Paul Cohen (1963) showed that, if ZFC set theory is consistent, the hypothesis can be neither proved nor refuted from it. This is not ignorance that more cleverness could remove. The axioms themselves leave the question open.

The surprises run in both directions. Can a statement be provable and false? In a sound system, no. But an unsound or inconsistent system can prove falsehoods, so provability alone guarantees truth only if we have reason to trust the system. Can a statement be true and unprovable? For any consistent theory of arithmetic that is rich enough and whose axioms can be listed mechanically, yes, and this is exactly what Gödel's incompleteness theorem establishes. There is a related asymmetry: a theory of arithmetic can express claims about which of its own sentences are provable, but Alfred Tarski showed in the 1930s that it cannot define its own full truth predicate. Provability and truth behave differently even inside the formal language.

Many mathematicians also distinguish truth from *known* proof for a simpler reason. Fermat's Last Theorem was stated in the 1630s and proved by Andrew Wiles only in 1994–95. Most people would say the statement was true all along and that the proof changed our knowledge, not the numbers. Not everyone agrees, though. A Platonist holds that mathematical truths exist independently of any proof. A formalist puts the weight on derivability within formal systems. An intuitionist, in the tradition of Brouwer, ties truth closely to constructive proof: to assert a statement is to have a method for establishing it. Even then, "proof" means a construction, not just any formal derivation. Different logics encode these different philosophies, and the relation between truth and proof remains contested.

## Outside Mathematics

Outside mathematics the distinction is even clearer. "The Earth has one natural satellite" is true because of how the world is, not because it follows from axioms. What supports it is observation. Scientific claims in general are not proved in the mathematical sense; they are supported by observation, experiment and inference, and they remain open to revision. Science uses mathematical proofs inside its theories, but calling an empirical result "proven" hides an important difference.

Software verification shows the same gap in practical form. A program can be formally proved correct with respect to its specification, and still fail in the real world because the specification itself was wrong. A proof guarantees a relation between conclusions and assumptions. It cannot guarantee that the assumptions match reality, and for its symbols to say anything substantive at all, they must be interpreted.

None of this makes proof less valuable. Its great advantage is that it is public: it puts justification on paper where anyone can check it, instead of asking us to trust someone's private intuition, and that is what allows mathematics to build on itself across centuries. Truth asks what is the case; proof asks what follows from these axioms by these rules. The two often align, and soundness and completeness describe when they do. But the possibility that a fixed formal method cannot reach every truth in its intended domain does not show that reasoning is useless. It shows what kind of power formal reasoning has, and where that power stops. Keeping the two ideas apart is the only way to make sense of completeness, incompleteness and decidability, which come later in the series.
