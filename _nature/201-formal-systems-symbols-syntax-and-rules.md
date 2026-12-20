---
title: 'Formal Systems: Symbols, Syntax, and Rules'
date: 2025-12-29
description: "Alphabets, formation rules, axioms and inference rules define formal systems, and Hofstadter's MIU puzzle shows reasoning about a system from outside it."
permalink: /nature/201-formal-systems-symbols-syntax-and-rules/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 201
tags:
   - formal-systems
   - syntax
   - axioms
   - inference
   - metalogic
---

A formal system is a world built from rules. It has symbols, rules for forming expressions from them, starting statements, and rules for deriving new statements from old ones. Once these are fixed, reasoning becomes mechanical, at least in principle. The system no longer asks what the author meant. It asks only two questions: is this string well formed, and can it be derived? This part of the series is about such systems, what they can do, and what they cannot.

Why formalize at all? Natural language is flexible, but it is also ambiguous, dependent on context and often incomplete. A sentence like "every student read a book" can mean one book for all or a different book for each. Formal systems remove most of that ambiguity. They give up expressive richness in exchange for precision, and that exchange turned out to be worth a great deal.

## Building Blocks

A formal system begins with an **alphabet**, a specified set of symbols, for example

$$
\{0,1,+,=,(,)\}
$$

The symbols need not mean anything. They are marks governed by rules. Combined in sequence, they form **strings**, and the system needs a syntax to tell legal strings from illegal ones. A legal expression is usually called a **well-formed formula**. In propositional logic,

$$
P \rightarrow Q
$$

is well formed, while

$$
\rightarrow P Q )
$$

is not.

**Formation rules** say how legal expressions are built. A typical rule says that if P and Q are formulas, then

$$
(P \land Q)
$$

is also a formula. Because rules like this can be applied to their own results, a finite list of rules generates infinitely many expressions. The important point is that all of this happens at the level of form. The rules check shapes, not meanings; meaning can be added later. This separation of **syntax** from **semantics** is the foundation of everything that follows.

Some well-formed formulas are chosen as **axioms**, the starting points. For example,

$$
P \rightarrow (Q \rightarrow P)
$$

is an axiom schema in a standard calculus for propositional logic. An **axiom schema** is a pattern: any formulas may be substituted for P and Q, so one line of notation describes an infinite family of axioms. Different systems choose different axioms.

**Inference rules** say how to derive new formulas. The classic one is modus ponens: from

$$
P
$$

and

$$
P \rightarrow Q
$$

infer

$$
Q
$$

The rule is purely structural. It looks at the shapes of two lines and produces a third. A **derivation** is a finite sequence of formulas in which each line is an axiom, an assumption, or the result of applying a rule to earlier lines. A **theorem** is a formula that can be derived from the axioms alone, with no further assumptions. It belongs to the system because a legal derivation of it exists, whether or not anyone has found it.

At this level, proof is symbol manipulation. A proof checker needs no philosophical understanding, only the ability to check syntax and rule applications. Someone who has no idea what the symbols mean can still follow the rules correctly, and the derivations remain valid. This is why formal systems do not depend on what carries them out: a person with pencil and paper, a mechanical device and a computer all produce the same theorems. In this respect a formal system resembles a game like chess, with legal positions, legal moves and a starting position, except that it may be designed to represent mathematics. It is also why modern proof assistants such as Lean and Coq can check long mathematical proofs line by line.

## A Toy System: MIU

Douglas Hofstadter's book *Gödel, Escher, Bach* (1979) opens with a small formal system that shows all of this in miniature. Its alphabet has three letters, M, I and U. There is one axiom, the string MI. There are four rules, where x and y stand for any strings:

1. If a string ends in I, you may add a U at the end: xI becomes xIU.
2. From Mx you may produce Mxx, doubling everything after the M.
3. Three I's in a row, III, may be replaced by a U.
4. Two U's in a row, UU, may be deleted.

Starting from MI, you can derive MII, then MIIII, then MUI, and so on. Hofstadter's puzzle asks: can you derive MU?

People who try usually spend a long time producing strings and never reach it. The answer comes from stepping outside the system. Count the I's. The axiom has one. Rules 1 and 4 do not change the count; rule 2 doubles it; rule 3 reduces it by three. Starting from 1, doubling and subtracting three can never produce a multiple of three, because if a number is not divisible by 3, neither is twice it, nor that number minus 3. But MU has zero I's, and zero is a multiple of three. So MU is not a theorem.

The puzzle shows two different activities. Working inside the system means applying rules to strings. Reasoning about the system means proving something about all possible derivations at once, here with a simple invariant. The second kind of reasoning is not a move in the game; it is a statement about the game. Simple rules can raise surprisingly hard questions, and answering them may require looking at the system from above.

## Meaning, Models and Metalogic

A formal system can be given an interpretation. If we decide that

$$
P
$$

means "it is raining", formulas acquire truth conditions. A **model** assigns meanings to the non-logical symbols and so determines which formulas are true. The same syntax can have many models, which separates two questions: what can be proved in the system, and what is true under a given interpretation. The best results in logic connect the two. A system is **sound** if everything it proves is true in every model, and **complete**, in one sense of the word, if every formula true in every model can be proved. Gödel proved in 1929 that first-order logic is complete in this sense.

The word "complete" has a second meaning that must be kept apart from the first: a theory is complete if, for every statement in its language, it proves either the statement or its negation. Gödel's famous incompleteness theorem of 1931 is about this second sense. A system is **consistent** if it never derives both

$$
P
$$

and

$$
\neg P
$$

for the same proposition; in classical logic an inconsistent system proves everything and so says nothing. A system is **decidable** if some algorithm can determine, for any formula, whether it is a theorem. Propositional logic is decidable, since truth tables settle every case. First-order logic is not, as Alonzo Church and Alan Turing showed independently in 1936.

Questions like these belong to the **metatheory**. We can reason inside a formal system, or we can study it from outside, and **metalogic** is the study of formal systems themselves. The move is the same as the one from an object language to a metalanguage: the system manipulates strings, and metalogic makes claims about those manipulations. The MIU invariant was a tiny example of a metatheorem.

## Hilbert's Program and the Road to Gödel

Mathematics itself can be encoded in formal systems. Arithmetic can be written with symbols and axioms, and proofs become finite strings. Once proofs are symbolic objects, mathematics can, in principle, talk about mathematical proofs. This is the doorway to Gödel.

In the 1920s David Hilbert proposed a program to secure the foundations of mathematics after the paradoxes of set theory had shaken them. Mathematics would be fully formalized, and the resulting systems would be proved consistent using only "finitary" methods, simple reasoning about finite strings that no one could doubt. Hilbert also hoped for completeness and for a decision procedure for mathematical truth. His optimism is captured in the words he spoke in a radio address in Königsberg in 1930: "We must know. We will know." On the day before, at a conference in the same city, the young Kurt Gödel had briefly announced the first of the results that would show the program could not succeed as Hilbert intended.

How strong a system is matters here. Some formal systems are weak and can express only simple relations. Others are strong enough to represent arithmetic, and once a system can represent arithmetic it can encode statements about its own strings, and therefore about its own proofs. Expressive power brings the possibility of self-reference, and with it the limits that Gödel and Turing found. One question the coming pieces will ask is whether such a system can prove its own consistency.

Formal systems are now everywhere. Programming languages are defined by a syntax and a semantics, and compilers and interpreters implement them; a computer is a natural home for a formal system. Automated theorem provers search through derivations, and symbolic AI grew directly from the hope that reasoning could be formalized, before statistical methods joined it. Yet a formal system remains a representation. Its theorems are consequences of its axioms and rules, and whether it describes anything real depends on how it is interpreted, the old point that the map is not the territory. Fixing the rules creates a space of expressions and derivations that can be explored like a mathematical universe, and the most interesting question about such a universe is what it can say about itself. Before reaching that question, the series looks more closely at the simplest of the major formal languages, propositional calculus.
