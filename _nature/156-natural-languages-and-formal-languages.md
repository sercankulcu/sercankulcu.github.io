---
title: 'Natural Languages and Formal Languages'
date: 2025-11-14
description: "Natural languages grow and lean on listeners, while formal ones are designed and explicit, a contrast traced through Backus-Naur Form and the Chomsky hierarchy."
permalink: /nature/156-natural-languages-and-formal-languages/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 156
tags:
   - language
   - formal-languages
   - grammar
   - programming-languages
   - logic
---

English and Turkish are languages. Python is called a programming language, and predicate logic is called a formal language. All of these systems use symbols and rules for combining them, so it is tempting to treat them as members of one family. But they are different kinds of thing, and the differences explain a great deal about why computers find human language hard and why humans find formal notation tiring.

## Grown and Designed

Natural languages such as English, Turkish, Japanese and Arabic arose historically in human communities. Nobody designed them from the beginning. No committee sat down and wrote English grammar from scratch; the grammar books came centuries after the language and describe what speakers already do. Natural languages also never stop changing. Words drift in meaning, pronunciation shifts, and grammatical endings wear away, mostly without anyone deciding it.

A formal language is the opposite. It is specified mathematically: an alphabet of symbols, a set of formation rules, and the set of strings those rules allow. The formulas of a logical calculus, the strings matched by a regular expression and the syntactically correct programs of a programming language are all formal languages in this sense. They can change too, but the change is explicit. Python 3 was announced, documented and released in 2008, and programs written for Python 2 had to be updated deliberately. The nearest thing in a natural language is a reform like the Turkish one, which changed the alphabet by law in 1928 and, from 1932 on, replaced thousands of Arabic and Persian words with new or revived Turkish ones. Even that worked on a language people already spoke. Its basic grammar was left largely alone, and speakers decided over the years which of the new words would live.

Both kinds of language have grammar, and both can generate infinitely many valid expressions. The difference is not generativity. It is that natural grammar has to be inferred from the behaviour of speakers, while formal grammar is written down before anyone uses it. That is why formal languages are so much easier to analyse mathematically.

## How Much Is Left to the Listener

The deepest practical difference concerns ambiguity and context. Chomsky's well-known example "Flying planes can be dangerous" can mean that piloting planes is dangerous or that planes in the air are dangerous. A human reader rarely notices the problem, because the surrounding conversation settles it. Likewise "Put it there" is a complete instruction between two people standing in a kitchen, even though it names neither the object nor the place. Natural language can stay short because a human interpreter fills the gaps with shared knowledge about reference, intention and situation.

Formal languages cannot count on such an interpreter, so they move the information into explicit rules. A logical formula or a program must be interpretable exactly enough to support proof, computation and verification, and an unresolved ambiguity there is a failure, not a nuance. Context is not eliminated completely, since a variable name still depends on its scope, but it is formalised and kept small.

The same difference shows up in how errors are handled. "Yesterday me go shop" is not standard English, yet any listener understands it. A compiler, by contrast, usually rejects a program with one missing bracket. Formal languages draw a sharp line between valid and invalid strings, while grammaticality in natural language is graded: some sentences feel slightly awkward, others strange, others impossible. Natural language also carries pragmatics. A sentence can imply far more than it states, and a listener reads intention behind the words. Formal systems try hard not to depend on anything unstated.

Natural language is also redundant. Agreement endings, function words and predictable patterns repeat information, which helps communication survive noise. Formal notation usually prefers compactness, though programming languages add some redundancy back, through keywords and type declarations, to help human readers. Every design is a trade-off between precision and flexibility.

## Grammars, Machines and the Chomsky Hierarchy

Programming-language syntax is usually described with a notation such as **Backus–Naur Form**. John Backus introduced it to describe ALGOL 58, and Peter Naur used it in the ALGOL 60 report, which made it standard. A rule looks like this:

```text
<expr> ::= <expr> "+" <term> | <term>
```

It says that an expression is either a term, or an expression followed by a plus sign and a term. From such rules a parser can decide exactly which strings fit the grammar and what structure they have.

Formal language theory also asks which machines can recognise which languages. Finite automata recognise the regular languages; pushdown automata, which add a stack, recognise the larger class of context-free languages. In 1956 Noam Chomsky compared kinds of grammar by their expressive power, and in 1959 he set out the four levels now known as the Chomsky hierarchy: regular, context-free, context-sensitive and recursively enumerable. The hierarchy came out of work on human language, but it became one of the foundations of theoretical computer science, compiler construction and parsing.

Human language does not fit neatly into one level. For a long time it was argued whether natural syntax was context-free. Stuart Shieber's 1985 study of Swiss German showed that its cross-serial dependencies, in which several verbs must match several earlier noun phrases in the same order, go beyond context-free grammar. Natural syntax contains complexities that toy grammars do not capture.

## The Middle Ground

Many real systems sit between the two poles. Programming languages are formal in their syntax but human in their use: programmers rely on names, comments, conventions and shared intentions, so a program has a machine meaning and a human meaning at the same time. Some languages use English-like keywords such as `if`, `while` and `return`, but this surface resemblance does not make them natural languages; their syntax and semantics remain fully constrained.

Logic goes further in the other direction. Symbols such as

$$
\forall,\ \exists,\ \land,\ \lor
$$

are given precise rules, and logic gives up most of the richness of ordinary speech to gain clarity. Mathematics mixes both layers. A proof contains prose, equations and diagrams, and it needs rigorous notation and human explanation together.

Other domains try to make natural language behave more formally. Aircraft maintenance manuals are often written in ASD Simplified Technical English, a **controlled natural language** with a restricted vocabulary and short sentences, so that readers whose first language is not English are less likely to misread an instruction. Legal writing aims at precision too, yet it remains natural language: courts still have to interpret it in the light of precedent, context and institutional practice. Translation between natural languages must preserve meaning, tone and cultural implication, not just substitute symbols. A compiler translating source code into intermediate representation and machine code can be exact, because the semantics on both sides are defined.

## Precision Does Not Remove Interpretation

It would be wrong to conclude that formal languages need no interpretation. Exact syntax does not make a string meaningful on its own. A logical formula needs a model in which it is true or false, and a program needs an execution model that says what its statements do. Formal precision does not abolish interpretation; it writes the interpretation down.

Natural languages, for their part, are not simply sloppy formal languages. They are efficient because human intelligence is part of the communication system. What looks underspecified on paper is often perfectly adequate between people who share a situation. Formal languages put less trust in context and pay for it with rigidity; natural languages spread the work of interpretation across speaker and listener and pay for it with ambiguity. The two differ less in whether they have structure than in how explicit that structure is, how much context they allow, how their semantics is fixed and how they treat error. They are both systems of representation, built, or grown, for different jobs.
