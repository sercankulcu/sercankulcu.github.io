---
title: 'Soundness and Completeness'
date: 2026-01-13
description: "Soundness and completeness link proof and truth; Gödel's completeness theorem and compactness explain why it sits comfortably beside incompleteness."
permalink: /nature/216-soundness-and-completeness/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 216
tags:
   - soundness
   - semantics
   - syntax
   - first-order-logic
---

Formal logic lives in two worlds. One is syntactic: axioms, formulas and proofs, which are finite strings manipulated by rules. The other is semantic: interpretations, models and truth. **Soundness** and **completeness** describe how well these two worlds fit together, and the way they fit explains how Gödel could prove both a completeness theorem and an incompleteness theorem without contradicting himself.

## Proof and consequence

Two symbols carry the distinction. The first,

$$
\Gamma\vdash\varphi
$$

means that $$\varphi$$ can be formally derived from the premises $$\Gamma$$. The second,

$$
\Gamma\models\varphi
$$

means that every model in which all of $$\Gamma$$ is true also makes $$\varphi$$ true. One is about proof; the other is about semantic consequence.

A proof system is **sound** if

$$
\Gamma\vdash\varphi
$$

implies

$$
\Gamma\models\varphi
$$

so that everything provable is semantically valid. An unsound system could take us from true premises to a false conclusion by a proof that looks perfectly correct, and its rules would be worthless. Soundness is usually established rule by rule. Take modus ponens: from

$$
P
$$

and

$$
P\rightarrow Q
$$

infer

$$
Q
$$

If both premises are true in a model, $$Q$$ must be true there as well, so the rule preserves truth. Once we know that every axiom is valid and every rule preserves validity, an induction on the length of derivations shows that every theorem is valid. Reasoning in the metalanguage certifies reasoning in the object language.

A proof system is **complete** if the converse holds:

$$
\Gamma\models\varphi
$$

implies

$$
\Gamma\vdash\varphi
$$

so that no valid consequence escapes the rules. A system can be sound but incomplete, trustworthy but too weak to prove everything it should. It could also prove every valid statement while proving invalid ones too, which makes it useless for reliable reasoning. The ideal is that both hold:

$$
\Gamma\vdash\varphi
\quad\text{iff}\quad
\Gamma\models\varphi
$$

## Gödel's completeness theorem

For propositional logic this ideal is not very surprising, since truth tables give a finite semantics and every tautology can be checked. First-order logic is a different matter. Semantic consequence there quantifies over all models, of every size, infinitely many of them. Yet in his 1929 doctoral dissertation Gödel proved that a standard finite proof calculus captures all of it:

$$
\Gamma\models\varphi
\Rightarrow
\Gamma\vdash\varphi
$$

An infinite range of possible structures is matched by finite derivations.

The theorem has important consequences. If a first-order theory is syntactically consistent, it has a model; otherwise every formula would be semantically entailed, and completeness would make a contradiction provable. It also gives the compactness theorem: if every finite subset of a first-order theory is satisfiable, the whole theory is. Compactness produces surprising models. Add to the axioms of arithmetic a new constant $$c$$ and the sentences "$$c>0$$", "$$c>1$$", "$$c>2$$", and so on. Every finite part of this list is satisfied by ordinary numbers, so the whole list has a model, and in that model $$c$$ is larger than every standard natural number. First-order axioms cannot pin down the standard natural numbers uniquely. Completeness of the logic sits side by side with incompleteness of the theories written in it.

## Completeness and incompleteness

Students often ask how Gödel could prove both completeness and incompleteness. The answer is that the two theorems are about different things.

The completeness theorem is about first-order logic itself: every sentence true in all models of the premises can be proved. The first incompleteness theorem is about particular theories written in that logic: a consistent, effectively axiomatized theory strong enough for basic arithmetic cannot prove or refute every arithmetic sentence. There is no conflict, because a sentence that is true in the standard natural numbers need not be true in every model of the theory. Logical validity means truth in every model; arithmetic truth means truth in one intended structure. A Gödel sentence is true in the standard model but not provable, so by completeness it must be false in some non-standard model.

A simple example shows how much meaning the axioms supply. The sentence

$$
0+0=0
$$

is true in ordinary arithmetic, but it is not a logical truth. In pure first-order logic, "0" is just a constant and "+" just a two-place function symbol. We can interpret them in the natural numbers with "0" naming the number 1 and "+" meaning ordinary addition; the sentence then says $$1+1=1$$, which is false. So the sentence is not valid. It becomes provable only once we add an axiom of arithmetic such as $$x+0=x$$, which constrains what the symbols can mean. The theory, not the logic, makes it true.

The word "complete" itself has two uses here. A *proof calculus* is complete when it proves every valid consequence. A *theory* $$T$$ is called complete when for every sentence $$\varphi$$, either

$$
T\vdash\varphi
$$

or

$$
T\vdash\neg\varphi
$$

Gödel's completeness theorem is about the first notion and his incompleteness theorem about the second. Some writers also speak of a theory being "categorical" or semantically complete when it describes its intended model up to isomorphism, which is yet another idea. Careful logical writing keeps these apart.

Decidability is a separate question again. First-order logic is complete, yet Church and Turing showed in 1936 that first-order validity is undecidable. Every valid formula has a proof, and because proofs can be listed one by one, we can search for a proof of $$\varphi$$. If $$\varphi$$ is valid, completeness guarantees that the search succeeds. If it is not, the search may go on forever. Completeness gives semi-decidability, not a decision procedure.

## Soundness as an engineering choice

These ideas reappear in computing. A proof assistant such as Coq or Lean is built around a small trusted kernel. Large automated tactics can search for proofs in any way they like, but the result must pass through the kernel, which checks every step. This separates creative search from trusted verification. Formal soundness reduces what we have to trust, though it never removes it: we still rely on the kernel's code, the formal rules and the hardware.

Software verification makes the trade-off explicit. A verifier is sound when every program it calls "safe" really has the property being checked. It may still be incomplete, unable to prove some safe programs safe. Many static analyzers deliberately choose soundness and accept false alarms rather than miss real errors; the Astrée analyzer, for example, was used in the early 2000s to show the absence of run-time errors in Airbus flight-control software. Bug-finding tools usually choose the other side, reporting fewer false alarms at the cost of missing some bugs. Metalogical properties become design decisions.

Human reasoning is neither a clean proof calculus nor a complete semantic engine. We use heuristics, analogies and partial models, so soundness and completeness describe ideals rather than how cognition works. And semantics itself needs a metalanguage in which truth for the object language can be defined, which is one reason truth and proof sit at different levels. Tarski's work on truth makes this precise.

Soundness asks whether proof ever goes beyond truth; completeness asks whether truth ever goes beyond proof. For first-order validity, the answer to both is no, and the two worlds match exactly. For rich mathematical theories such as arithmetic, truth in the intended model outruns proof. Even where proof and truth do match, a further question remains: can an algorithm always tell whether a sentence is provable? Completeness does not promise that. It guarantees that a proof exists, not that we will know when to stop looking for one.
