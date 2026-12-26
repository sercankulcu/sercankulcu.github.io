---
title: 'Can Mathematics Be Mechanized?'
date: 2026-01-04
description: "From Leibniz's calculemus to Hilbert's decision problem, the dream of mechanical mathematics meets Gödel, Church and Turing, while proof assistants thrive."
permalink: /nature/207-can-mathematics-be-mechanized/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 207
tags:
   - computation
   - mathematics
   - decision-problem
   - theorem-proving
   - foundations
---

A mathematical proof is supposed to follow rules. Each step must be justified by an axiom, a definition or an earlier result, and a careful reader should be able to check every step without any special insight. If checking can be made mechanical, a tempting question follows: could the whole of mathematics be mechanical? Could there be a procedure that takes any mathematical statement, decides whether it is true, and produces a proof when it is? This dream shaped logic in the twentieth century, and the way it failed turned out to be more interesting than success would have been.

It helps to be precise about what "mechanical" means. A process is mechanical if it follows explicit, finite rules and never needs creative judgement at any step. Long division is mechanical. Checking a fully formal proof is mechanical. Finding a proof in the first place is a different matter, and most of the story is about the gap between these two.

## From Leibniz to Hilbert

The dream is older than computers. In the 1670s and 1680s Gottfried Wilhelm Leibniz imagined a universal symbolic language, a *characteristica universalis*, together with a calculus of reasoning. If ideas were written in such a language, he argued, disputes could be settled the way accountants settle a sum: the parties would sit down and say "let us calculate" (*calculemus*). Leibniz never built this language, but he set the goal.

The tools arrived in the nineteenth century. In 1847 and 1854 George Boole turned logical relations into algebraic operations, so that some reasoning really could be done by calculation. In 1879 Gottlob Frege published his *Begriffsschrift*, the first formal language precise enough to express mathematical arguments completely, with quantifiers and explicit rules of inference. Frege hoped to show that arithmetic is nothing but logic. The contradiction in Frege's system that Bertrand Russell reported to him in 1902 damaged that hope, and Russell and Alfred North Whitehead then tried to rebuild the project in *Principia Mathematica* (1910–1913). Their work showed both the power and the cost of complete formalisation: the proposition that $$1 + 1 = 2$$ is only proved in the second volume, after hundreds of pages.

David Hilbert gave the dream its sharpest form. In the 1920s he proposed that mathematics be written as formal systems, and that these systems be shown to have three properties. They should be **consistent**, never proving both

$$
P
$$

and

$$
\neg P
$$

for any statement, since an inconsistent system proves everything. They should be **complete**, so that for every statement $$P$$ either $$P$$ or $$\neg P$$ is provable. And they should be **decidable**: there should be an algorithm that, given any statement, tells us which side is provable. Hilbert wanted these properties established by "finitary" reasoning that nobody could doubt. In their 1928 textbook, Hilbert and Wilhelm Ackermann stated the core of the third goal as the **Entscheidungsproblem**, the decision problem: is there an algorithm that decides whether any given first-order formula is logically valid? Hilbert expected the answer to be yes. In his 1930 retirement address in Königsberg he declared that there are no unsolvable problems: "We must know, we will know."

## How the dream failed

The answer came in two blows. The first was Kurt Gödel's incompleteness theorem, announced in Königsberg in 1930, the day before Hilbert's address, and published in 1931. Gödel showed that any consistent formal system strong enough to express basic arithmetic leaves some arithmetic statements undecided: neither the statement nor its negation can be proved. His second theorem added that such a system cannot prove its own consistency. Completeness was impossible, and the hoped-for finitary consistency proof was in serious trouble.

The second blow fell on decidability. In 1936 Alonzo Church, using his lambda calculus, and Alan Turing, using the abstract machines that now carry his name, independently showed that the Entscheidungsproblem has no solution. No algorithm decides validity for all first-order formulas. Turing's route is the more intuitive one. He first showed that no machine can decide, for every machine and input, whether that machine eventually halts. He then showed that a decision procedure for logic would solve this halting problem, so it cannot exist.

Church's and Turing's models looked completely different, but they turned out to define exactly the same class of computable functions, and so did Gödel's and Herbrand's general recursive functions. This agreement supports the **Church–Turing thesis**: anything that can be computed by an effective, step-by-step procedure can be computed by a Turing machine. The thesis is not a theorem, since "effective procedure" is an informal idea, but once we accept it, undecidability results become limits on mechanical procedure as such, not just on one particular formalism.

Incompleteness and undecidability are related but different. Incompleteness says that a particular formal system misses some truths. Undecidability says that no algorithm solves every instance of a certain kind of problem. Both limit mechanisation. Something survives the wreck, though. In most formal systems the proofs can be listed one by one: proof 1, proof 2, proof 3, and so on. If a statement has a proof, a machine that checks the list will eventually find it. If the statement has no proof, the machine runs forever, and watching it run does not tell us whether it is about to succeed or will never succeed. Theoremhood is therefore **semi-decidable**: "yes" answers can always be confirmed, "no" answers not always.

## What machines actually do

None of this means that machines cannot do mathematics. They do a great deal of it, and the amount has grown steadily. In 1956 Allen Newell, Herbert Simon and Cliff Shaw's Logic Theorist proved 38 of the first 52 theorems in the second chapter of *Principia Mathematica*. In 1996 William McCune's program EQP settled the Robbins conjecture, a question in Boolean algebra that had been open since the 1930s. Modern automated provers combine heuristic search, rewriting, unification and SAT and SMT solvers. SAT solvers decide propositional satisfiability; SMT solvers extend them to theories such as integer arithmetic, arrays and bit-vectors, and they check large parts of today's hardware and software. Computer algebra systems differentiate, integrate and simplify expressions that no human would want to handle by hand. Each of these tools is powerful inside its own domain, and none is a universal decision procedure.

Some famous proofs depend on computers. In 1976 Kenneth Appel and Wolfgang Haken proved the Four Colour Theorem by reducing it to almost two thousand configurations checked by machine. Many mathematicians were uneasy: can we accept a proof that no person can inspect line by line? The unease faded when Georges Gonthier verified the whole proof in the Coq proof assistant in 2005. Thomas Hales's 1998 proof of the Kepler conjecture on sphere packing went the same way: the referees could not fully check the computer part, so Hales led the Flyspeck project, which completed a formal proof in 2014.

Proof assistants such as Lean, Coq and Isabelle reverse the usual division of labour. A human supplies the structure of the argument, and the machine checks every detail. In 2022 the Liquid Tensor Experiment formalised a difficult result of Peter Scholze in Lean, at his own request, because he was not sure the argument was correct. The same techniques are used in engineering: the CompCert compiler and the seL4 operating-system kernel come with machine-checked proofs that they behave as specified. In both settings mechanisation changes the work itself. When a machine handles the bookkeeping and routine checking, people can work at a higher level of abstraction.

## Discovery and its limits

Checking a proof and finding one are still different activities. A mathematician also chooses definitions, invents lemmas, notices analogies and sometimes changes the question. Recent AI systems have started to do some of this. In 2024 Google DeepMind's AlphaProof, which writes proofs in Lean, together with the geometry system AlphaGeometry 2, reached silver-medal level on International Mathematical Olympiad problems, and in 2025 systems from Google DeepMind and OpenAI reached gold-medal level, working in natural language. Such results show that search over proofs, guided by learned patterns, can go much further than many people expected.

They do not touch the theorems of Gödel, Church and Turing. Those theorems are not claims about current engineering; they say that no fixed procedure, however clever, can decide every first-order statement or capture every arithmetic truth. Whether creativity can be mechanised is a separate question from whether a universal decision procedure exists, and the second has a definite answer. The boundary is not between human mathematics and machine mathematics. It runs between what fixed procedures can capture and what they cannot, and both people and machines work on the near side of it.

What makes this story unusual is that formal reasoning was used to prove limits on formal reasoning. Gödel managed it by working inside a concrete formal language, in which arithmetic becomes nothing but strings and rules for rewriting them.
