---
title: 'Propositional Calculus'
date: 2025-12-30
description: "Connectives, truth tables, the material conditional and De Morgan's laws lead to soundness, completeness and decidability, then to SAT and Shannon's circuits."
permalink: /nature/202-propositional-calculus/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 202
tags:
   - first-order-logic
   - semantics
   - inference
   - formal-systems
   - logic
---

Propositional calculus is one of the simplest formal systems in logic, and it gets its simplicity from a deliberate act of ignoring. It treats complete statements as indivisible units. Instead of analysing "Socrates is mortal" into a subject and a predicate, it gives the whole sentence a single letter, $$P$$, and stops there. Whatever the sentence is about no longer matters. What matters is only whether it is true or false, and how it combines with other sentences.

Letters such as $$P,\ Q,\ R$$ are the propositional variables. Each one receives a truth value, true or false, and the system then studies what happens when these values are joined by connectives. That is the whole game, and it turns out to be surprisingly rich.

## The connectives

There are five standard connectives, and all of them are truth-functional: the truth value of the compound depends only on the truth values of its parts. Negation, written $$\neg P$$, reverses the value: if $$P$$ is true, $$\neg P$$ is false, and the other way round. Conjunction, $$P \land Q$$, is true only when both parts are true, which matches ordinary "and" quite well. Disjunction, $$P \lor Q$$, is inclusive in classical logic: it is true when $$P$$ is true, when $$Q$$ is true, or when both are. The biconditional, $$P \leftrightarrow Q$$, is true when the two sides have the same truth value, and reads as "P if and only if Q".

The conditional, $$P \rightarrow Q$$, is the one that causes trouble. Classical logic defines it as the **material conditional**: it is false in exactly one case, when $$P$$ is true and $$Q$$ is false, and true in every other case. In everyday speech, "if P, then Q" usually suggests that P causes Q, or is relevant to it, or comes before it. The material conditional asks for none of this. "If the Moon is made of cheese, then 2 + 2 = 4" comes out true, because the second part is true. Worse, whenever $$P$$ is false the whole conditional is true no matter what $$Q$$ says. Logicians call this a **vacuous truth**. The definition is not a mistake; it is a choice to fix the truth conditions cleanly and leave conversational meaning to other tools.

## Truth tables and what they reveal

Because every connective is truth-functional, we can list all the possible cases. A **truth table** does exactly this. For conjunction:

| P | Q | $$P \land Q$$ |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | F |

With truth tables, formulas fall into three kinds. A **tautology** is true under every assignment; $$P \lor \neg P$$, the law of excluded middle, is the classic example. A **contradiction** is false under every assignment, such as $$P \land \neg P$$. A **contingent** formula is true under some assignments and false under others, which is the case for most formulas that say something about the world.

Two formulas are logically equivalent when they agree on every row. A truth table quickly shows that $$P \rightarrow Q$$ is equivalent to $$\neg P \lor Q$$, which is another way of seeing why a false antecedent makes the conditional true. De Morgan's laws are perhaps the most useful equivalences of all:

$$
\neg(P \land Q) \equiv \neg P \lor \neg Q
$$

$$
\neg(P \lor Q) \equiv \neg P \land \neg Q
$$

Anyone who has rewritten a condition in a program has used them. Classical logic also has double negation, $$\neg\neg P \equiv P$$, although some nonclassical systems, such as intuitionistic logic, reject this law. The rules of a formal system depend on which logic we choose.

Truth tables also justify the basic rules of inference. Modus ponens takes $$P$$ and $$P \rightarrow Q$$ and concludes $$Q$$. Modus tollens takes $$P \rightarrow Q$$ and $$\neg Q$$ and concludes $$\neg P$$. In both cases, a check of the four rows shows that no assignment makes the premises true and the conclusion false.

## Proof, truth and decidability

There is a second way to present the same logic. Instead of truth tables, we can choose a few axioms and inference rules, and call a formula a theorem if it can be derived from them step by step. This is the syntactic view: it manipulates symbols without asking what they mean. Truth tables give the semantic view: they say what a formula means in terms of truth values. The interesting question is whether the two views agree.

For propositional logic they agree completely. A proof system is **sound** if every provable formula is a tautology, so that proofs never lead us to something false. It is **complete** if every tautology is provable, so that nothing true escapes the rules. Standard propositional proof systems have both properties; Emil Post proved completeness for the system of *Principia Mathematica* in his 1920 doctoral thesis. Syntax captures semantics exactly.

Propositional validity is also **decidable**. Given any finite formula, we can build its truth table and check every row, and the procedure always stops with a yes or a no. Stopping, however, is not the same as stopping quickly. A formula with $$n$$ independent variables has a truth table with

$$
2^n
$$

rows. Twenty variables give about a million rows; two hundred give more rows than any computer could ever check. Decidable does not mean easy.

This gap between "solvable in principle" and "solvable in practice" is the subject of the **Boolean satisfiability problem**, SAT: is there some assignment that makes a given formula true? In 1971 Stephen Cook proved that SAT is NP-complete, the first problem shown to have this property (Leonid Levin reached a similar result independently in the Soviet Union). Every problem in NP can be translated into SAT, so a fast general method for SAT would give fast methods for scheduling, planning, circuit design and much else. Nobody has found one, and most researchers believe none exists. In practice, modern SAT solvers handle huge industrial formulas from hardware and software verification remarkably well, which is a strange position: a problem believed to be hard in the worst case and routinely solved in real cases.

## From logic to circuits

George Boole had already treated logic as algebra in the 1840s and 1850s, with 1 and 0 standing for true and false and the connectives behaving like operations. In 1937 Claude Shannon, then a master's student at MIT, showed that this algebra describes networks of electrical switches. After that, the connection became physical. An AND gate implements conjunction, an OR gate disjunction, a NOT gate negation. Every processor is, at bottom, a very large network of such gates realised in silicon, with some of them connected in loops so that they can store values.

The parallel goes further. Complex circuits are built from a few simple gates, just as complex formulas are built from a few connectives. A small set of rules, applied again and again, produces structures of almost any size, a theme that keeps returning in the study of recursion and computation.

## What it cannot say

The same simplicity that makes propositional logic tractable also limits it. It cannot express "All humans are mortal" in any useful way; it can only give the whole sentence a letter. It has no way to talk about individuals, their properties, or the words "all" and "some", so it cannot see why "All humans are mortal" and "Socrates is a human" together imply "Socrates is mortal". To analyse sentences from the inside we need predicate calculus.

That step has a cost. As formal languages become more expressive, they lose some of the pleasant properties described here: predicate logic keeps completeness but loses decidability. Propositional calculus sits at the safe end of this trade-off. It is a part of logic where every question of validity can be settled by explicit symbolic rules that a machine can follow, and that success is exactly what makes us want to push the same method further.
