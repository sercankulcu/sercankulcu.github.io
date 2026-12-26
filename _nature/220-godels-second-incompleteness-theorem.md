---
title: "Gödel's Second Incompleteness Theorem"
date: 2026-01-17
description: "Consistency becomes an arithmetic sentence that a strong theory cannot prove of itself, with Löb's theorem, Gentzen's proof and Hilbert's program."
permalink: /nature/220-godels-second-incompleteness-theorem/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 220
tags:
   - godel
   - incompleteness
   - consistency
   - self-reference
   - formal-systems
---

Gödel's first incompleteness theorem says that a sufficiently strong, effectively axiomatized, consistent formal theory cannot decide every arithmetic statement. Some sentences are neither provable nor refutable inside it. The second theorem, announced in the same 1931 paper, asks a sharper question. Can such a theory prove a sentence that says, in effect, "I am consistent"? Under the standard conditions, the answer is no.

## Consistency as an Arithmetic Statement

The first step is to see that consistency can be said inside arithmetic at all. Because formulas and proofs can be coded by Gödel numbers, a theory $$T$$ can contain a formula $$Proof_T(x,y)$$ meaning "$$x$$ codes a $$T$$-proof of the formula with code $$y$$." From this we get a provability predicate, $$Prov_T(y)$$, which says that some such $$x$$ exists. Checking whether a string of symbols is a correct proof is a mechanical task, and arithmetic is strong enough to describe mechanical tasks, so nothing mysterious is happening here.

Now pick any obvious contradiction, such as $$0=1$$. A theory is consistent exactly when it does not prove it, so the consistency statement can be written as

$$
Con(T)\equiv \neg Prov_T(\ulcorner 0=1\urcorner)
$$

In words: $$T$$ does not prove $$0=1$$. Consistency is no longer only an external, philosophical property of the theory. It has become one more arithmetic sentence in the theory's own language, and we can ask whether the theory proves it.

It helps to keep provability and truth apart. $$Prov_T(\ulcorner P\urcorner)$$ means "there is a $$T$$-proof of $$P$$," not "$$P$$ is true." The whole structure of incompleteness depends on that gap; if the two were the same, there would be nothing to be incomplete about.

## The Theorem and a Sketch of Why It Holds

Stated roughly, the second theorem says: if $$T$$ is consistent, effectively axiomatized, and strong enough to formalize a modest amount of arithmetic, then

$$
T\nvdash Con(T)
$$

The theory cannot prove its own consistency with its own resources.

The idea of the proof reuses the first theorem. Gödel's sentence $$G$$ says, roughly, "I am not provable in $$T$$." The first theorem shows that if $$T$$ is consistent, $$T$$ does not prove $$G$$. The key observation is that this argument is itself elementary enough to be carried out inside $$T$$. So $$T$$ can prove

$$
Con(T)\rightarrow G
$$

If $$T$$ could also prove $$Con(T)$$, it would then prove $$G$$, which the first theorem rules out. Hence $$T$$ cannot prove $$Con(T)$$.

This is only a sketch. Making "the argument can be carried out inside $$T$$" precise takes real work. Hilbert and Bernays did it in the second volume of their *Grundlagen der Mathematik* (1939), and Löb later simplified it into what are now called the derivability conditions. These say that the provability predicate behaves sensibly: if $$T$$ proves $$P$$, it proves that $$P$$ is provable; provability respects modus ponens; and $$T$$ can see the first fact about itself. The natural ways of coding proofs satisfy them. Artificial ones, such as the provability predicate built from Rosser's 1936 trick, need not, and for a "consistency" statement written that way the theorem can fail. The conditions say what a formula must do to deserve to be read as "provable".

A close relative is Löb's theorem (1955): if $$T$$ proves

$$
Prov_T(\ulcorner P\urcorner)\rightarrow P
$$

then $$T$$ already proves $$P$$. In other words, a theory can only assert "if I prove $$P$$, then $$P$$" for sentences it can already prove outright. A general reflection principle ("whatever I prove is true") expresses trust in $$T$$ from the outside, but $$T$$ cannot adopt it about itself without proving everything. The second theorem is the special case where $$P$$ is $$0=1$$.

## What the Theorem Does Not Say

The result is often stretched. It does not say that $$T$$ is inconsistent, that nobody can know $$T$$ is consistent, or that mathematical proof is circular. It says only that one particular kind of self-certification cannot be carried out inside $$T$$.

It also does not prevent a different theory from proving $$T$$'s consistency. The best-known example is Gerhard Gentzen's 1936 proof that Peano Arithmetic is consistent. Gentzen used transfinite induction up to the ordinal $$\varepsilon_0$$, a principle that Peano Arithmetic cannot prove on its own. The rest of his reasoning was more elementary than Peano Arithmetic, so his system is not simply a stronger one: it is weaker in most respects and goes further in one. This is exactly the kind of move the theorem allows: the consistency of a theory is shown by stepping outside it.

But then the question returns for the stronger theory. If $$T_1$$ proves $$Con(T_0)$$, it still cannot prove $$Con(T_1)$$, provided it meets the conditions. A stronger $$T_2$$ may prove $$Con(T_1)$$, and so on. No theory in this ladder reaches a final, self-validating top step. Consistency proofs are therefore relative: they show that if a stronger framework is reliable, a weaker one is consistent. That does not create certainty from nothing, but it makes the dependencies between foundations precise.

## Hilbert's Program and the Trusted Base

The theorem hit Hilbert's program directly. Hilbert hoped to formalize mathematics and then prove its consistency using only "finitary" reasoning, a small and secure part of arithmetic. If even a strong theory cannot prove its own consistency, a weak finitary fragment of it cannot prove the consistency of all of mathematics. In 1931 Gödel himself left open the possibility that some finitary proof might not be expressible in the formal system, but most logicians came to see the original program as finished. Mathematics did not collapse as a result, but its foundations turned out to be layered rather than absolute.

Software engineers know a version of this situation. A program verifier or proof assistant can check other proofs, and parts of it can even be verified, but some assumptions always stay outside: the small proof kernel, the compiler that builds it, the hardware that runs it. Each verification step moves trust to a smaller base; it never removes the base. The analogy is loose, and so is the popular one that a mind cannot fully certify its own rationality. Gödel's result is a theorem about formal systems that meet precise conditions, not about psychology or software.

What the theorem does show, in its own exact terms, is the limit of formal self-knowledge. A strong theory can encode its own syntax, talk about its own proofs, and reason about what it can and cannot prove. Yet if it is consistent, a proof of that consistency is the one guarantee it cannot give itself. Gödel was not the only one to find a limit of this kind: Church and Tarski found related boundaries for decision procedures and for truth.
