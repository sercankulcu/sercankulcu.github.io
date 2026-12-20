---
title: 'Gödel Numbering'
date: 2026-01-07
description: "Gödel's 1931 coding gives symbols, formulas and proofs prime-power numbers, so syntax and proof checking become relations between numbers."
permalink: /nature/210-godel-numbering/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 210
tags:
   - godel-numbering
   - encoding
   - self-reference
   - arithmetic
   - metalogic
---

How can arithmetic talk about formulas? Formulas are strings of symbols; numbers are numbers. They seem to belong to different worlds. Kurt Gödel's answer, in his 1931 paper "On Formally Undecidable Propositions of *Principia Mathematica* and Related Systems I", was simple in principle: **give every finite symbolic object a natural number**, in a way that a mechanical procedure can compute and undo. Then statements about syntax can be translated into statements about arithmetic. This is **Gödel numbering**, and this piece looks at how the coding actually works, using Gödel's own scheme and a small worked example.

## Numbering symbols and strings

The first step is to give each symbol of the formal language its own number. Gödel's system, which he called P, was a version of the logic of *Principia Mathematica* with the Peano axioms added. It had only seven basic constant signs, and he numbered them with odd numbers: `0` got 1, the successor sign `f` got 3, negation 5, "or" 7, the universal quantifier 9, and the left and right parentheses 11 and 13. Variables got powers of primes larger than 13, so that the supply of codes would never run out. The exact choice does not matter. Any assignment works as long as different symbols get different codes and both directions can be computed mechanically.

A formula is a sequence of symbols, so the second step is to code a sequence

$$
a_1,a_2,\ldots,a_n
$$

as a single number. Gödel used the primes

$$
2,3,5,7,11,\ldots
$$

as positions, and the symbol codes as exponents:

$$
2^{a_1}3^{a_2}5^{a_3}\cdots p_n^{a_n}
$$

The first prime carries the first symbol, the second prime the second symbol, and so on. Because every number has exactly one factorisation into primes, the sequence can always be read back.

A tiny example shows the idea. Let the codes be A for 1, B for 2 and C for 3. The string ABC then becomes

$$
2^1\cdot3^2\cdot5^3
$$

which is 2250. To decode, divide 2250 by 2 as often as possible (once), then by 3 (twice), then by 5 (three times), and the exponents 1, 2, 3 give back A, B, C.

With a toy code for arithmetic, say `0` for 1, `S` for 2, `+` for 3 and `=` for 4, the true formula `S0=S0` becomes $$2^2 \cdot 3^1 \cdot 5^4 \cdot 7^2 \cdot 11^1$$, which is 4,042,500. Real formulas give much larger numbers, and proofs give larger numbers still, because a proof is a sequence of formulas and is coded by the same method a second time: the exponents are now the Gödel numbers of whole formulas. Nobody ever writes these numbers down. What matters is that they exist and that the coding and decoding are mechanical. Many other encodings would serve equally well, such as writing the symbol codes as digits in a large base, and modern textbooks often use these instead.

## Syntax becomes arithmetic

Once every formula has a number, syntactic questions become questions about numbers. "Is $$x$$ the Gödel number of a well-formed formula?" can be answered by factoring $$x$$, reading off the symbols, and checking the grammar. Because each of these steps is mechanical, the whole property corresponds to an arithmetic relation on $$x$$. The same holds for "is $$x$$ the code of an axiom?" and for "does the formula coded by $$z$$ follow from those coded by $$x$$ and $$y$$ by modus ponens?"

Gödel worked this out in detail. His paper defines a chain of 45 functions and relations, each built from earlier ones by simple recursion, so that each is what we now call **primitive recursive**. The chain begins with elementary ideas such as divisibility and primality, moves on to "the $$n$$-th symbol of the string coded by $$x$$" and "$$x$$ codes a formula", and near the end reaches relation 45, "$$x$$ is a proof of the formula $$y$$". Call it, informally,

$$
Proof(x,y)
$$

meaning that $$x$$ codes a valid proof whose last line is the formula with code $$y$$. It is an ordinary relation between two natural numbers, as concrete as "$$x$$ divides $$y$$", only far longer to write out. It is not mysterious; it simply repeats, in arithmetic, the finite checks that a proof checker performs on strings.

The next item in Gödel's list, number 46, is provability, which he called *Bew*, from the German *beweisbar*:

$$
Provable(y)\equiv \exists x\,Proof(x,y)
$$

A formula is provable if some number codes a proof of it. Notice the change in kind. $$Proof(x,y)$$ can be checked mechanically for given numbers. $$Provable(y)$$ adds an unbounded search, "there exists some $$x$$", and that is why provability is only semi-decidable: if a proof exists we will find it, but if none exists the search never ends.

## Why this changes everything

Before Gödel numbering, "the formula $$F$$ is provable" is a metamathematical statement. It talks about the formal system from outside, in a metalanguage. After the coding, the system itself contains a formula, $$Provable$$ applied to the numeral for the code of $$F$$, that says the corresponding thing about numbers. Arithmetic can now express claims such as "this number codes a formula", "this number codes a proof" and "the formula with this code has no proof". It can describe its own machinery.

Two points need care. First, a formula is not a number; it is coded by one, in the same way that a book is not its catalogue number. The coding is a bridge between the object language and the metalanguage, not a merger of the two, but a reliable bridge is enough for formal reasoning. Second, nothing special was added to arithmetic to make this possible. Ordinary addition and multiplication are strong enough to express the primitive recursive relations that describe syntax and proof checking. The broader technique is called the **arithmetisation of syntax**, and it is one of the great conceptual moves in logic.

The same idea runs through computer science. In 1936 Turing coded each of his machines as a number, its "description number", and built a universal machine that takes such a description together with an input and simulates the described machine. Every stored-program computer follows this design: programs are data that other programs read, compile and run. Quines, programs that print their own source code, which appeared earlier in this series, rely on the same principle. Descriptions can describe descriptions.

## Toward self-reference

Coding gives arithmetic the means to talk about formulas, including, in principle, itself. A formula does not need to contain its own text, which would be impossible for a finite string; it can mention its own Gödel number instead. What remains is to construct such a formula, and the tool for this is **diagonalisation**: a formula with one free variable is given its own code as input. The result is the **diagonal lemma**, which says that for a suitable formula $$F(x)$$ there is a sentence $$G$$ such that

$$
G \leftrightarrow F(\ulcorner G\urcorner)
$$

is provable in the system, where

$$
\ulcorner G\urcorner
$$

stands for the numeral of the Gödel number of $$G$$. Taking $$F(x)$$ to be "$$x$$ is not provable" gives a sentence that says, in effect, that it is not provable in the system. It resembles the liar sentence, "this sentence is false", but it speaks about provability rather than truth, and under the assumption of consistency it leads not to a contradiction but to incompleteness. How the diagonal construction actually works is the subject of the next piece. Everything in it depends on the plain, mechanical coding described here, which turns symbols, formulas and proofs into numbers that arithmetic can reason about.
