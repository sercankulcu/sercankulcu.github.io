---
title: 'Automated Reasoning and Theorem Proving'
date: 2026-03-20
description: "Resolution, SAT and SMT solvers and proof assistants like Coq and Lean show that single inferences are easy but finding a proof is a hard search problem."
permalink: /nature/282-automated-reasoning-and-theorem-proving/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 282
tags:
   - theorem-proving
   - logic
   - artificial-intelligence
   - proof
---

If reasoning follows formal rules, perhaps a machine can carry it out. The idea is older than modern artificial intelligence, going back at least to Leibniz's dream of settling arguments by calculation, but computers made it practical. **Automated reasoning** asks whether machines can derive valid conclusions from formal knowledge, and **automated theorem proving** applies this question to mathematics and logic. A formal proof consists of symbols, axioms and inference rules, and a machine can manipulate symbols exactly, so theorem proving looks like a natural computational task. The interesting part is discovering why it is still so hard.

## Rules Are Easy, Search Is Hard

A single inference step is trivial for a computer. If we know $$P$$ and $$P\rightarrow Q$$, modus ponens gives $$Q$$, and a program can apply this rule mechanically. The real challenge is finding a useful sequence of steps among an enormous number of possibilities. A theorem may have many derivations, but most sequences of rule applications lead nowhere, and the prover must keep deciding which rule to apply, to which expression, and in what order. Theorem proving is therefore, above all, a search problem.

Two basic strategies organise this search. **Forward chaining** starts from known facts and keeps applying rules to derive new ones: from the fact A and the rules A → B and B → C, it derives B and then C. **Backward chaining** starts from the goal. If we want C and know B → C, we ask whether B can be established, and continue backwards from there. This goal-directed style is the basis of logic programming. In Prolog a program is written as logical relationships, and running it means searching for a proof. A small knowledge base might contain Parent(Alice, Bob), Parent(Bob, Carol) and a rule saying that a parent of a parent is a grandparent; asking whether Grandparent(Alice, Carol) holds starts a proof search that succeeds.

Rules with variables need one more ingredient. **Unification** finds a substitution that makes two symbolic expressions match. The expressions $$Human(x)$$ and $$Human(Socrates)$$ unify with $$x=Socrates$$. Applying this substitution to the rule

$$
Human(x)\rightarrow Mortal(x)
$$

gives

$$
Human(Socrates)\rightarrow Mortal(Socrates),
$$

and the familiar syllogism follows.

## Resolution and Its Limits

In 1965 John Alan Robinson introduced **resolution**, a single inference rule powerful enough to drive a complete theorem prover. It works on clauses, which are disjunctions of literals. From $$P\lor Q$$ and $$\neg P\lor R$$, resolution on $$P$$ gives

$$
Q\lor R,
$$

because the complementary literals cancel. To use it, first-order formulas are converted into clause form: implications are eliminated, negations are pushed inwards, variables are renamed apart, existential variables are replaced by new constants or functions (Skolemization, which preserves satisfiability), and the result is put into conjunctive normal form.

Most resolution provers work by contradiction. To prove a statement $$T$$, they add $$\neg T$$ to the premises and try to derive the empty clause. Resolution is refutation complete for first-order logic: if a set of clauses is unsatisfiable, a systematic search will eventually derive a contradiction. This is a deep result, but completeness says nothing about efficiency. The number of possible steps grows explosively, so the central engineering problem is proof guidance: choosing promising clauses, useful substitutions and likely lemmas. Modern first-order provers such as E, Vampire and SPASS owe much of their strength to clever strategies of this kind.

There is also a harder limit. Church and Turing showed in 1936 that first-order validity is undecidable, and it is only semi-decidable: if a statement is valid, a systematic search will eventually find a proof, but if it is not, the search may run forever. Gödel's incompleteness theorems add that no consistent formal system that is rich enough for arithmetic, and whose axioms a machine could list, can prove every true arithmetic statement. Automated reasoning cannot escape these results of computability theory.

The search problem was visible from the very beginning. The Logic Theorist, written by Allen Newell, Herbert Simon and Cliff Shaw in 1956, proved 38 of the first 52 theorems in chapter 2 of Whitehead and Russell's *Principia Mathematica* by treating proof as heuristic search. The same group went on to build the General Problem Solver, hoping that a general search mechanism could handle many intellectual tasks. It soon became clear that domain knowledge mattered as much as generic search, a lesson that led to [expert systems](/nature/283-expert-systems/).

## SAT and SMT Solvers

A surprising success story is propositional satisfiability. A SAT solver decides whether a Boolean formula has an assignment of true and false values that makes it true. SAT was the first problem shown to be NP-complete (Cook, 1971), so no efficient general algorithm is known, yet modern solvers routinely handle industrial instances with millions of variables. Their ancestor is the Davis–Putnam–Logemann–Loveland procedure (DPLL, 1962), which combines branching on a variable, propagation of consequences and backtracking. Its key step is **unit propagation**: if all the literals of a clause but one are already false, the remaining one must be true, and fixing it often triggers a chain of further forced assignments.

The big leap came in the late 1990s with **conflict-driven clause learning** (CDCL), used in solvers such as GRASP and Chaff. When the solver reaches a contradiction, it analyses the cause and adds a new clause that rules out the same combination of choices in the future, so it learns from its mistakes. **Satisfiability Modulo Theories** (SMT) extends this approach with theories such as integer arithmetic, arrays and bit vectors. SMT solvers like Z3 are now a standard part of hardware and software verification.

## Proof Assistants and Machine-Checked Mathematics

Full automation is attractive, but difficult mathematics usually needs new concepts and changes of representation that search procedures rarely invent on their own. A **proof assistant** such as Coq, Lean or Isabelle divides the work: the human supplies lemmas, strategies and abstractions, and the machine checks every formal detail. Many of these systems rest on the Curry–Howard correspondence, in which propositions correspond to types and proofs to programs. Checking a proof then means checking that a program has the required type, and constructing a proof can produce a working program.

Machine checking does not remove all trust. We still rely on the hardware, the compiler and the proof checker itself, but a small trusted kernel reduces the part that must be believed without checking to a few thousand lines. Within that limit, confidence can be exceptionally high, because the machine does not get tired and does not skip a line.

Two cases show both the power and the philosophical discomfort. Kenneth Appel and Wolfgang Haken's 1976 proof of the Four Colour Theorem depended on a computer checking a large number of configurations, and many mathematicians asked whether a proof that no human could read in full really counted. Georges Gonthier and colleagues later formalised the theorem in Coq, completing the work in 2005. Thomas Hales's 1998 proof of the Kepler conjecture on sphere packing also relied heavily on computation; when referees could not fully certify it, Hales led the Flyspeck project, which completed a formal verification in 2014. Large parts of algebra, number theory and topology have since been formalised, and the process often exposes assumptions that informal proofs leave hidden.

These cases separate two things we usually treat as one. A machine can verify a proof with millions of steps, but correctness is not the same as insight into why a theorem is true. Mathematicians rarely search straight from axioms to theorems. They invent intermediate results and new definitions, and a good lemma compresses the search in the same way a good representation does. Provers do sometimes find proofs humans did not expect, as when the EQP prover settled the Robbins problem in 1996, which raises the question of whether proof search can count as a kind of creativity.

## Learning Meets Logic

Recent systems use machine learning to guide proof search: neural networks predict which lemmas are likely to be useful or which tactic to try next. Large language models can also propose proof steps and formal code, but generated text is not automatically correct. The productive pattern is to let a model generate candidate proofs and a formal checker verify them, separating creative search from rigorous checking. Learning supplies the heuristics; logic supplies the guarantee.

Automated reasoning also reaches beyond mathematics, into planning, diagnosis, database queries and program verification. Classical theorem proving is monotonic, though: adding premises never removes a conclusion. Everyday reasoning often has to retract conclusions and cope with uncertainty, so it needs nonmonotonic logics and probabilistic inference as well as deduction.

The lesson of the field is that parts of rational thought can be mechanised with remarkable precision, yet the hard problem is rarely a single inference. It is choosing the representation, the lemma and the direction of search. Formal logic can guarantee that a proof is correct, but finding a proof worth checking still depends on the kind of judgement that humans, and increasingly learned systems, have to supply.
