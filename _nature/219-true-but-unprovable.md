---
title: 'True but Unprovable'
date: 2026-01-16
description: "True but unprovable is unpacked as true in the standard model yet not derivable in a named theory, with non-standard models and natural examples."
permalink: /nature/219-true-but-unprovable/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 219
tags:
   - truth
   - provability
   - godel
   - arithmetic
   - metamathematics
---

Few phrases in logic are as famous as **true but unprovable**, and few are as easy to misunderstand. Gödel's incompleteness theorem does not reveal mysterious truths floating beyond all reason. It shows that truth and provability are defined by different things: truth by a structure, provability by a theory. To understand the phrase, we always have to ask two questions. True where? And unprovable from what?

## True where, unprovable from what

A formal sentence has meaning only relative to an interpretation. For arithmetic, the intended structure is the standard natural numbers,

$$
\mathbb{N}=\{0,1,2,3,\ldots\}
$$

and when logicians call a Gödel sentence true, they mean true in this standard model. Provability, on the other hand, is relative to a set of axioms and rules of inference. A sentence may be unprovable in Peano Arithmetic and provable in a stronger theory, so the word "unprovable" without a named system is itself incomplete.

The two notions are written differently. Semantic truth is

$$
\mathbb{N}\models G
$$

and formal provability is

$$
T\vdash G
$$

Gödel showed that, for sufficiently strong effective theories $$T$$, these can come apart. For such a theory we construct a sentence $$G$$ with

$$
G\leftrightarrow \neg Prov_T(\ulcorner G\urcorner)
$$

so that $$G$$ says, in effect, "$$G$$ has no proof in $$T$$". If $$T$$ is consistent, $$G$$ is not provable in $$T$$, and that is exactly what $$G$$ asserts, so $$G$$ is true in $$\mathbb{N}$$.

$$T$$ itself cannot carry out this last step. We carry it out from outside, reasoning about $$T$$'s axioms, its rules and, crucially, its consistency. This is not cheating; it is a change of level. A metatheory can establish facts that the object theory cannot.

## Climbing the ladder

Suppose a stronger theory $$U$$ proves

$$
Con(T)
$$

together with enough metamathematics about $$T$$. Then $$U$$ can prove $$G$$. So $$G$$ is not beyond mathematics; it is beyond $$T$$. We can picture a ladder: a theory

$$
T_0
$$

then a stronger

$$
T_1
$$

then

$$
T_2
$$

and so on. Each rung may settle statements that the lower rungs left open, but each suitable effective consistent theory has new undecidable statements of its own, and there is no final rung.

One might try to avoid all this by defining truth as "provable in $$T$$". Incompleteness would then disappear by definition, but we would no longer be talking about truth in the natural numbers, only about theoremhood. The distinction is real, not verbal.

## What philosophies make of it

How one reads the gap depends on one's philosophy of mathematics. A **Platonist**, as Gödel himself was, holds that mathematical truths exist independently of our proof systems. On this view, the theorem shows that each formal system captures only part of a larger mathematical reality, and a proof reveals a fact rather than creating it. Many mathematicians find this attractive, but it is an interpretation, not part of Gödel's theorem.

A strict **formalist** may resist talk of an independent realm of mathematical truth and treat theoremhood within systems as primary. Even so, model theory still gives a precise distinction between derivability and satisfaction in a structure, and that mathematics does not depend on philosophical taste. An **intuitionist**, following L. E. J. Brouwer, ties truth closely to constructive proof, so "true but unprovable" has to be reinterpreted carefully: for an intuitionist, what we have is a sentence that a particular formal system cannot prove, but which may still be established by other constructive means. The formal theorem does not settle these debates on its own.

There is also a subtle question about the standard model itself. How do we specify "the" natural numbers from outside? First-order axioms cannot characterise them up to isomorphism, so our grasp of the intended interpretation rests on understanding that goes beyond any single first-order theory. Formalization never completely removes interpretation.

## Non-standard models

Peano Arithmetic has non-standard models, and a Gödel sentence that is true in the standard model is false in some of them. How can that be? A non-standard model contains extra "numbers" beyond all the ordinary ones. In a model where $$G$$ fails, one of these numbers is something the model regards as the code of a proof of $$G$$. From inside the model it looks like a finite proof. From outside, it has non-standard length and corresponds to no proof anyone could ever write down. Non-standard models show how delicate the boundary between syntax and semantics can be: "finite" inside a model and "finite" in our sense are not the same.

This also clarifies the popular claim that "we can see $$G$$ is true even though the system cannot." For the standard Gödel sentence, the inference needs the consistency of $$T$$, and nothing less. If $$T$$ were secretly inconsistent, it would prove $$G$$ along with everything else, and the reasoning would collapse. For a simple theory we may have excellent grounds for believing consistency; for a large, complicated one we may not. Consistency should also not be blurred with soundness, the stronger claim that all theorems of $$T$$ are true in $$\mathbb{N}$$. Some arguments about Gödel sentences quietly rely on soundness, and the theory $$T+\neg Con(T)$$ shows the difference: if $$T$$ is consistent, this theory is consistent too, yet it proves a false arithmetic statement.

## Natural examples and false analogies

Incompleteness matters most because it reaches natural mathematics. A statement need not mention Gödel numbers, proofs or self-reference to be unprovable in a theory. Goodstein's theorem, discussed in the previous piece, is a statement about ordinary finite numbers that is true but unprovable in Peano Arithmetic. The Paris–Harrington theorem, a strengthened form of the finite Ramsey theorem, is another such statement, true in $$\mathbb{N}$$ and unprovable in Peano Arithmetic.

The Continuum Hypothesis is a different case. It is independent of ZFC, assuming ZFC is consistent, but calling it "true but unprovable" would be misleading. Both it and its negation are compatible with the axioms, and whether it is true depends on what further set-theoretic principles one accepts, a question set theorists still debate. Independence alone never tells us which side is true. For arithmetic, with a fixed standard model, every sentence has a determinate truth value; for set theory, the intended model is itself contested.

The parallel postulate gives a useful analogy. It cannot be proved from Euclid's other axioms. Add it, and you get Euclidean geometry; replace it, and you get non-Euclidean geometry. The postulate is not "unprovable" in any absolute sense; its status is relative to an axiom system. In the same way every mathematical theorem is derived from assumptions. Usually the assumptions are so standard that we leave them unstated, but in foundations they must be made visible. Machine-checked proofs follow the same rule: a theorem verified in a proof assistant is proved relative to its formal definitions, any imported axioms and the trusted kernel.

Several other confusions are worth naming. In science, "unprovable" means something else entirely: empirical claims are supported by evidence, not derived from axioms, and Gödel's theorem says nothing about experimental uncertainty. Unprovable in $$T$$ also does not mean unknowable, since the sentence may be provable in a stronger theory, established in the metatheory, or accepted for other mathematical reasons. It does not mean meaningless, since an undecided arithmetic sentence can have a perfectly clear meaning. And it does not mean random or arbitrary; such a sentence can have a fixed truth value in the intended model, even though the axioms do not determine it.

## The price of effectiveness

There is a complete set of arithmetic sentences: all those true in $$\mathbb{N}$$. If we abandon effectiveness, we can simply take all of them as axioms, and the theory is complete. But then no algorithm can list the axioms, and we no longer have the mechanical formal system that Hilbert hoped for. The real trade-off is between complete truth and effective axiomatization, and Gödel shows that we cannot have both.

Every formal theory draws a boundary around what it can prove. Stronger axioms move the boundary, but no fixed effective system of the relevant kind removes it. "True but unprovable" should therefore always be expanded into something like *true in a specified intended structure, but not derivable in a specified formal theory*. The longer phrase is less dramatic and much more accurate, and Gödel's achievement lies in exactly that precision. The next piece turns from what a theory can prove about numbers to what it can prove about itself, in Gödel's second incompleteness theorem.
