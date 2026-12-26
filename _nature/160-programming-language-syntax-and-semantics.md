---
title: 'Programming Language Syntax and Semantics'
date: 2025-11-18
description: "Parsing, types, scope, three styles of formal semantics and the Ariane 5 failure show that even a well-formed program needs its meaning defined separately."
permalink: /nature/160-programming-language-syntax-and-semantics/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 160
tags:
   - programming-languages
   - syntax
   - semantics
   - computation
   - formal-languages
---

Programming languages are designed languages. They have to be precise enough for a machine to process, and this makes them a good laboratory for a distinction that is blurry in human speech: the difference between **syntax**, the form of an expression, and **semantics**, what it means. A program can be perfectly well formed and still do the wrong thing. Even in a fully formal system, structure and meaning stay separate.

## From Characters to Trees

Syntax specifies which sequences of symbols count as legal programs. In Python,

```text
if x > 0:
    print(x)
```

is valid, while the same lines without the colon produce a syntax error. Checking this is the job of the parser, and it happens in stages.

First, a lexical analyser breaks the source text into **tokens**, the basic units of the language. The line

```text
x = y + 1
```

becomes an identifier, an assignment symbol, another identifier, a plus sign and an integer literal. Next, the parser groups the tokens according to a grammar, usually written in a notation such as Backus–Naur Form, which defines categories like expression, statement, identifier and literal. The result is a tree. For

```text
a + b * c
```

the tree records that multiplication binds more tightly, so the expression is grouped as

```text
a + (b * c)
```

and this grouping determines what the program will compute. Compilers usually simplify the parse tree into an **abstract syntax tree** (AST), which keeps the computational structure and drops punctuation such as brackets and semicolons. At that point the program has become a recursive data structure that other parts of the compiler can analyse.

## Rules Beyond Grammar

Some requirements cannot be expressed in this kind of grammar but can still be checked before the program runs. Has this variable been declared? Are these types compatible? Is this function called with the right number of arguments? Such rules are often called **static semantics**. A **type system** is the main example. It rules out whole classes of nonsensical operations, such as dividing a string by a list, and acts as a guard on meaning. Statically typed languages such as Java check most type constraints at compile time; dynamically typed languages such as Python make many of these decisions at run time. Both give expressions meaning through types. They differ in when the checking happens.

Names are a quieter source of context. A variable's meaning depends on its scope and on the **binding** that connects the name to a value, function, type or memory location. In

```text
x = 10

def f():
    x = 3
```

the two occurrences of `x` refer to different bindings: the assignment inside `f` creates a new local variable and leaves the global one untouched. The symbol is identical, but the environment changes what it denotes. So even formal languages contain context-sensitive interpretation, only the context is defined by explicit rules rather than left to a listener's judgement.

The same is true of operators. The token `+` may mean integer addition, floating-point addition, string concatenation or a user-defined operation. In JavaScript, `1 + 1` gives `2` but `"1" + 1` gives the string `"11"`. The visible symbol is not enough; types and language rules decide.

## Three Ways to Say What a Program Means

Dynamic semantics describes what actually happens when a program runs. What does `x = x + 1` do to the state of the machine, which memory location changes, and what value results? Computer scientists have developed three main styles of answer.

**Operational semantics** defines meaning through execution steps: a statement means, roughly, the sequence of state transitions it causes. Gordon Plotkin's structural operational semantics, set out in 1981, made this approach rigorous, and it is close in spirit to writing an interpreter for an abstract machine.

**Denotational semantics**, developed by Dana Scott and Christopher Strachey around 1970, assigns mathematical objects to program constructs. An expression denotes a value or a function; a command denotes a transformation from one state to another. Meaning becomes a mathematical mapping, which makes it possible to prove that two programs are equivalent.

**Axiomatic semantics** describes meaning through logical assertions about what is true before and after a command. In his 1969 paper "An Axiomatic Basis for Computer Programming," Tony Hoare introduced triples, now usually written in the form

$$
\{P\}\ C\ \{Q\}
$$

meaning that if precondition $$P$$ holds and command $$C$$ executes and terminates, then postcondition $$Q$$ holds afterwards. Here semantics becomes a tool for reasoning about correctness.

Some languages deliberately leave certain operations without any defined meaning. In C, overflowing a signed integer or reading past the end of an array is **undefined behaviour**. This is stronger than a wrong answer: the standard places no requirement at all on what happens, and optimising compilers may assume such situations never occur and transform the code accordingly. A syntactically valid program can therefore have no meaning in the official sense.

## Programs That Act

Programming semantics is also about action. A function definition may look short, yet its meaning can involve control flow, changing state, exceptions and side effects. A command can modify memory, write a file or send a message across a network. Unlike most sentences in a natural language, the meaning of a program includes its effects on the world around it.

Translation between programming representations has to preserve this meaning. A compiler turns source code into an intermediate representation and then into machine code, and an optimiser may rearrange instructions completely, as long as observable behaviour stays the same. Different syntax can carry equivalent semantics. The CompCert C compiler, developed by Xavier Leroy's team, goes as far as a machine-checked mathematical proof that its translation preserves the meaning of the source program. An interpreter, instead of translating, carries out the operational meaning directly, and two interpreters for the same language should agree wherever behaviour is defined.

## Correct Syntax, Wrong Program

Programming languages are far less ambiguous than natural ones because machines cannot infer missing intention the way people do, so the language pushes structure into explicit syntax and formal semantics. But this precision has a limit. A sorting routine that accidentally sorts in descending order is accepted by the parser, passes the type checker and runs without error. Its result simply violates what the programmer wanted.

A well-known real case is the first flight of the Ariane 5 rocket on 4 June 1996. About forty seconds after launch, guidance software reused from Ariane 4 tried to convert a 64-bit floating-point value into a 16-bit integer. The value was larger than Ariane 4 had ever produced, the conversion raised an unhandled exception, and the rocket broke up. The code was syntactically valid and had worked for years; the error lay in an assumption about the world that no longer held.

Compilers can detect syntax errors and many type errors, but not a wrong algorithm, a misunderstood requirement or a false assumption. Correctness only makes sense relative to a **specification**, a statement of what the program is supposed to do, and the specification comes from people. Formal languages remove ambiguity in how a program is executed. They do not remove ambiguity in human goals, and the gap between what we wrote and what we meant remains a human problem.
