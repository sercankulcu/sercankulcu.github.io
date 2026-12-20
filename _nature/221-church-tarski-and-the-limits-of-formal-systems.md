---
title: 'Church, Tarski, and the Limits of Formal Systems'
date: 2026-01-18
description: "Church on deciding, Tarski on defining truth and Gödel on proving are kept apart as three distinct limits, linked by a shared diagonal method."
permalink: /nature/221-church-tarski-and-the-limits-of-formal-systems/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 221
tags:
   - church
   - logic
   - undecidability
   - truth
   - limits
---

Gödel showed that sufficiently strong formal theories are incomplete. Incompleteness, however, is only one kind of limit. In the same few years of the 1930s, two other results changed the picture. Alonzo Church showed that not every formal question can be decided mechanically, and Alfred Tarski showed that a rich enough language cannot define its own truth. It is worth keeping the three apart, because they are often blurred into one vague claim about "the limits of logic."

Put briefly, Gödel limits what an effective theory can **prove**, Church limits what an algorithm can **decide**, and Tarski limits how **truth** can be defined inside a language. One concerns proof, one computation, one meaning. The results are connected, and the proofs share a family resemblance, but they are not the same theorem told three times.

## Church and the Decision Problem

In 1928 Hilbert and Ackermann posed the *Entscheidungsproblem*: is there a mechanical procedure that takes any formula of first-order logic and decides, in finitely many steps, whether it is logically valid? In 1936 Church answered no, and Alan Turing reached the same answer independently a few months later.

This can look strange at first, because first-order logic is complete. Gödel proved in 1929 that every valid first-order formula has a proof. So why not simply list all possible proofs, one after another, until a proof of the formula appears? The trouble is the other side. If the formula is valid, the search eventually stops. If it is not valid, the search may run forever, and at no point can we tell whether a proof is still coming or will never come. Completeness gives a procedure that *recognizes* validity, not one that always *decides* it.

To prove that no procedure exists at all, Church first needed a precise definition of "procedure." He used his lambda calculus and showed that no lambda-definable function solves the problem. Turing used his machines and the halting problem. The two models turned out to compute exactly the same functions, and this agreement between quite different formalisms is a large part of the evidence for the Church–Turing thesis: that these models capture everything we would intuitively call an effective method. Before 1936, "mechanical method" was an informal idea, and one could only fail to find an algorithm. Afterwards it was possible to prove that none exists.

## Tarski and Truth

Tarski took up a different and older troublemaker: truth. His starting point was the T-schema, the idea that

"Snow is white" is true if and only if snow is white.

In a formal language with a truth predicate, this becomes

$$
True(\ulcorner P\urcorner)\leftrightarrow P
$$

for each sentence $$P$$. The question is whether a language like arithmetic can contain a formula $$True(x)$$ that satisfies this for *all* of its own sentences.

Tarski's theorem (1933, published in German in 1936) says it cannot. The reason is the Liar paradox in formal dress. Using the same diagonal method as Gödel, one can build a sentence $$L$$ that says "$$L$$ is not true." Plug $$L$$ into the T-schema and you get $$L$$ true if and only if $$L$$ is not true, a contradiction. So the set of true sentences of arithmetic cannot be defined within arithmetic.

Tarski's way out was a hierarchy. An object language $$L_0$$ cannot define its own truth, but a richer metalanguage $$L_1$$ can define truth for $$L_0$$, a still richer $$L_2$$ can define truth for $$L_1$$, and so on. Natural languages such as English do not respect this separation. We can say "This English sentence is false," and that freedom is exactly what makes the Liar possible. Formal languages avoid the paradox by giving up that kind of closure. So Tarski does not deny truth; he gives rigorous definitions of it, but always from one level up.

## Provability and Truth Pull Apart

Set beside Gödel, Tarski's theorem sharpens an important contrast. Gödel works with a *provability* predicate, and provability can be expressed inside arithmetic, because checking a proof is a mechanical matter. Truth cannot. For an effectively axiomatized theory the theorems can be listed one by one by a machine, so the theorem set is computably (recursively) enumerable. The set of all true sentences of arithmetic is not. If it were, we could take it as the theorem set of a complete, consistent, effective theory, and Gödel's first theorem says no such theory exists. Arithmetic truth outruns anything a machine can list.

This is a useful way to see all three results as one triangle. Church: no general decider for first-order validity. Gödel: no complete, consistent, effective theory of sufficiently strong arithmetic. Tarski: no full internal definition of arithmetic truth. In each case something tries to represent itself at its own level, and the boundary between object and meta, or syntax and semantics, refuses to collapse.

## Power, Control, and Misreadings

None of this means formal logic is weak. Only a powerful system can express and prove such limits about itself; a ruler that measures its own length is not broken but calibrated. Weaker systems often escape the limits altogether. Propositional logic is decidable, and so is Presburger arithmetic (Mojżesz Presburger, 1929), which has addition but no multiplication. The limits appear only once a system can express enough arithmetic to talk about its own syntax.

That trade-off between expressive power and control shows up well beyond logic. Type systems block certain kinds of self-application in much the way Tarski's hierarchy blocks a language from talking about its own truth. Database query languages without general recursion can promise that every query terminates and can be optimized; adding unrestricted recursion buys power and loses those guarantees. Program verifiers cannot decide every interesting property of arbitrary programs, so practical tools restrict the language, the specifications, or the kind of analysis they perform. In each case success comes from deliberately limited expressiveness.

The theorems are also easy to overstate. Church does not say logical questions are undecidable; many classes of them are decidable, and no single algorithm handles all of them. Gödel does not make proof futile; most mathematics is proved in the usual way, and the theorem says only that no fixed effective system captures all arithmetic truth. Tarski does not abolish truth. What the three results show together is that we cannot have everything at once: a system that is expressive, complete, consistent, decidable, self-verifying and semantically closed. Formalization started as a project of control, an effort to make reasoning precise and mechanical. Its surprising outcome was that the sharper the tools became, the more exactly they could map their own edges. How far that map extends beyond formal systems, to science or human thought, is a much harder question.
