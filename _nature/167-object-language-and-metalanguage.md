---
title: 'Object Language and Metalanguage'
date: 2025-11-25
description: "Tarski's T-schema and hierarchy, Gödel's numbering and Lisp's quote and eval show how object language and metalanguage are kept apart and where they fold."
permalink: /nature/167-object-language-and-metalanguage/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 167
tags:
   - metalanguage
   - logic
   - truth
   - self-reference
---

The last two essays introduced the idea that language can talk about the world and can also talk about language. The language under discussion is the **object language**; the language used to discuss it is the **metalanguage**. *Snow is white* belongs to the first level, and *"Snow is white" is true* belongs to the second. When both sentences are in English, the difference is easy to miss, because it lies in what a sentence does, not in its vocabulary. This essay follows the distinction into the places where it does real work: Alfred Tarski's theory of truth, Kurt Gödel's arithmetic of formulas, and the way programming languages handle code as data.

## Syntax, semantics and the T-schema

A metalanguage can describe the form of expressions. "The formula $$P \land Q$$ contains a conjunction" is a statement about syntax: it treats the formula as an object made of symbols and says nothing about whether $$P$$ or $$Q$$ is true. A metalanguage can also assign meanings. The most famous example comes from Tarski's long paper "The Concept of Truth in Formalized Languages", first published in Polish in 1933. Tarski asked what any adequate definition of truth must deliver, and his answer was that it must imply every instance of a simple pattern, now called the **T-schema**:

"Snow is white" is true if and only if snow is white.

On the left, the sentence is mentioned inside quotation marks and the predicate "is true" is applied to it. On the right, the same sentence is used to state a condition about the world. The schema looks almost empty, but it pins down exactly how truth connects a sentence to what the sentence says.

## Why truth needs a hierarchy

Trouble starts when a language contains an unrestricted truth predicate that applies to its own sentences. Then it can form a sentence that says, in effect, "this sentence is not true". Apply the T-schema to it and you get a sentence that is true if and only if it is not true. The boundary between object and meta level has collapsed, and the Liar paradox appears. Tarski called a language that can name its own expressions and apply its own truth predicate to them **semantically closed**, and he concluded that such a language, if it obeys ordinary logic, is inconsistent. A related result, now known as Tarski's undefinability theorem, shows that a sufficiently rich formal language such as arithmetic cannot define its own truth predicate.

His solution was to separate levels. A language $$L_0$$ talks about ordinary objects. A metalanguage $$L_1$$ can name the sentences of $$L_0$$ and say which of them are true. A further metalanguage $$L_2$$ can do the same for $$L_1$$, and so on. No language contains a truth predicate for itself, so the Liar cannot be built. The price is an open-ended tower: each level needs a higher one for its own notion of truth, and there is no final language in the scheme that can speak about truth everywhere at once. Later philosophers, notably Saul Kripke in 1975, proposed theories that let a language contain its own truth predicate in a more limited way, but Tarski's hierarchy remains the standard starting point.

"Meta" is a relative label, not a fixed kind of language. A metalanguage at one stage becomes the object language when we study it from one step higher. The relation is like that between floors of a building: whether a floor counts as "upstairs" depends on where you stand.

## Gödel's internal metalanguage

Formulas can be represented as strings, as trees, or as numbers. Once they are represented, claims about syntax become ordinary mathematical claims. Gödel exploited this in 1931. He gave every symbol, formula and proof of a formal system a code number, so that statements such as "this sequence of formulas is a proof of that formula" turned into statements about numbers. Arithmetic, the object of study, could now express facts about its own formulas and about provability. In effect, the system acquired an internal metalanguage, and that is what made his precise self-referential sentence possible. Gödel's sentence talks about provability rather than truth, which is why it produces incompleteness instead of a contradiction.

## Code as data

Programming languages have their own meta-level tools. A compiler takes a program as input, so the source language is its object language; a debugger inspects the state of a running program; and a reflection system lets code ask questions about code, such as which methods a class has. **Metaprogramming**, writing programs that generate or transform programs, includes macros, code generators and template systems. Here the use–mention distinction stops being a philosophical point and becomes an engineering decision.

Lisp, designed by John McCarthy in 1958, makes the point especially clearly because its programs are written as the same lists it uses for data. The `quote` operator tells the interpreter not to evaluate an expression but to hand it over as a list. `(+ 1 2)` evaluates to 3, while `(quote (+ 1 2))` evaluates to the three-element list itself. The `eval` function reverses the move and runs a list as code. Quoting moves up towards mention; evaluation moves down towards use. Languages that move freely between the levels gain great flexibility, and they also open the door to bugs and security holes when data is evaluated that should only have been stored.

Compilers show how levels can loop back. A compiler for a language can be written in that same language and then compiled by an earlier version of itself, a process called bootstrapping. Reflective and self-modifying programs go further, placing object language and metalanguage inside one running system. At that point careful control of levels is no longer optional.

## Levels everywhere

Natural language mixes levels freely. We say "that statement is false", "this sentence is confusing" and "the word 'word' is a word", and context usually tells us what is meant. Formal logic cannot rely on that kind of rescue. Yet we cannot simply ban self-reference, because it is too useful. Mathematics needs metatheory to study its own proofs, programs need reflection, and people need to reflect on their own thinking. Science has the same structure: a theory describes a system, the philosophy of science analyses theories, and studies of scientific practice analyse how theories are produced. A mind, too, can hold the belief "it is raining", the further belief "I believe that it is raining", and the doubt "I am not sure my belief is justified".

The object–meta distinction lets us separate talking about things from talking about our representations of things, and it protects reasoning from category mistakes. Its weakness is that any system rich enough to represent its own expressions can fold the levels back together. The clearest and oldest example of what happens then, a sentence that denies its own truth, is the Liar paradox, which comes next.
