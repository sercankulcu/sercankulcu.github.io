---
title: 'How Statements Become Numbers'
date: 2026-01-08
description: "Because arithmetic can represent substitution and proof checking, the diagonal lemma, modelled on Quine's sentence, yields a sentence saying it is unprovable."
permalink: /nature/211-how-statements-become-numbers/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 211
tags:
   - godel-numbering
   - encoding
   - arithmetic
   - syntax
   - self-reference
---

A mathematical statement looks like language, and a natural number looks like a quantity. [The previous piece](/nature/210-godel-numbering/) showed how Gödel bridged the two: each symbol gets a code, a formula becomes a sequence of codes, and the sequence is packed into one number. This piece takes the next step. Having numbers for statements is not yet enough for a statement to talk about itself. For that, arithmetic must be able to carry out operations on formulas, above all substitution, and a formula must be built that receives its own number as input. That construction, the diagonal lemma, is the real engine of Gödel's theorem.

## A quick reminder of the coding

With toy codes such as `0` for 1, `S` for 2, `+` for 3 and `=` for 4, the formula

$$
S0+S0=SS0
$$

becomes the sequence of codes 2, 1, 3, 2, 1, 4, 2, 2, 1, and a sequence with codes

$$
a_1,a_2,\ldots,a_n
$$

is stored as

$$
2^{a_1}3^{a_2}5^{a_3}\cdots p_n^{a_n}
$$

The exponent of 2 gives the first symbol, the exponent of 3 the second, and so on, so the number works like a serialisation format: one number holds an ordered structure, and unique factorisation guarantees that it can be unpacked. A proof, as a list of formulas, is coded again in the same way. The number **encodes** the statement; it is not the statement itself, just as a book is not its ISBN and a program is not its file hash. But the code is precise enough to reason with.

## Operations on formulas, done in arithmetic

The important fact is not that codes exist but that the formal system can compute with them. Given a candidate code, a mechanical procedure can ask four questions:

1. Does the number decode to a finite sequence of formulas?
2. Is each formula well formed?
3. Is each line an axiom or a legal consequence of earlier lines?
4. Is the last line the target formula?

Each question is answered by a finite check, and each check corresponds to a **primitive recursive** relation on numbers, a relation built up by simple recursion from basic arithmetic. A theory such as Peano Arithmetic can represent every primitive recursive relation by one of its own formulas: whenever the relation holds between particular numbers, the theory proves that it does, and whenever it fails, the theory proves that it fails. This is the step the previous piece took for granted, and it is the hard technical work in Gödel's paper. The result is the relation

$$
Proof(x,y)
$$

meaning that $$x$$ codes a valid proof of the formula with Gödel number $$y$$, and from it the provability predicate

$$
Prov(y)\equiv \exists x\,Proof(x,y)
$$

which says that some coded proof of $$y$$ exists. A statement about proofs, which used to belong to the metalanguage, is now a formula of arithmetic.

Variables have codes too, so **substitution** can be represented the same way. "The result of replacing the variable $$x$$ in the formula with code $$y$$ by the numeral for $$z$$" is a mechanical operation on strings, hence a primitive recursive function on codes. Suppose a formula $$F$$ has Gödel number 527381. Arithmetic has a numeral for 527381, so the formal language can mention $$F$$ by writing that numeral. This is quotation by number. Natural language marks a quoted sentence with quotation marks, as in "Snow is white"; arithmetic names a formula by writing down its code.

## The diagonal trick

Now take a formula

$$
A(x)
$$

with one free variable, and substitute into $$x$$ the numeral for the code of $$A$$ itself. The formula is applied to its own description. Define the **diagonal function**: given the code of a one-variable formula, it returns the code of the sentence obtained by substituting that very code into the formula. Since this is substitution plus coding, it is primitive recursive, and the system can represent it.

The philosopher W. V. O. Quine gave a version of the trick in plain English:

"Yields falsehood when preceded by its quotation" yields falsehood when preceded by its quotation.

The sentence never says "this sentence". It describes an operation, preceding a phrase with its own quotation, and then applies the operation to that same phrase. The result of the operation is the whole sentence, so the sentence ends up talking about itself, and claiming that it is false. Hofstadter later called this operation "quining". Formal arithmetic has no magic pronoun "this", but it has exactly this kind of operation in the diagonal function.

With it we can prove the **diagonal lemma**: for any formula $$F(x)$$ with one free variable, there is a sentence $$G$$ such that

$$
G \leftrightarrow F(\ulcorner G\urcorner)
$$

is provable, where

$$
\ulcorner G\urcorner
$$

denotes the numeral for the Gödel number of $$G$$. The proof is short once the machinery is in place. Let $$A(x)$$ be the formula "$$F$$ holds of the diagonal of $$x$$", that is, of the code obtained by substituting $$x$$ into the formula coded by $$x$$. Let $$n$$ be the Gödel number of $$A$$, and let $$G$$ be $$A$$ with the numeral for $$n$$ substituted, so $$G$$ says that $$F$$ holds of the diagonal of $$n$$. But the diagonal of $$n$$ is, by definition, the code of $$A$$ with $$n$$ substituted, which is the code of $$G$$. So $$G$$ says that $$F$$ holds of its own code, and because the system can compute the diagonal function, it can prove this equivalence. Quine's sentence has exactly the same shape: $$A$$ is the quoted phrase, and $$G$$ is the phrase preceded by its quotation.

The lemma is a fixed-point theorem. Earlier pieces in the series met fixed points in dynamical systems, in quines and in the lambda calculus's Y combinator, where a function is made to receive itself. Here the same pattern appears in logic: for every property $$F$$ that the language can express, some sentence is equivalent to the claim that it has that property.

## The Gödel sentence

Now choose $$F(x)$$ to be "$$x$$ is not provable", that is, $$\neg Prov(x)$$. The diagonal lemma gives a sentence $$G$$ with

$$
G \leftrightarrow \neg Prov(\ulcorner G\urcorner)
$$

Informally, $$G$$ says of itself, "I am not provable."

Compare the liar sentence, "this sentence is false". The liar has no consistent truth value, which is why it is a paradox. The Gödel sentence speaks about provability instead of truth, and that difference turns a paradox into a theorem. Suppose the system proved $$G$$. Then a particular number would code that proof, the system would prove that this number codes a proof of $$G$$, and so it would prove $$Prov(\ulcorner G\urcorner)$$. But by the equivalence above, proving $$G$$ also means proving $$\neg Prov(\ulcorner G\urcorner)$$. The system would contradict itself. So if the system is consistent, $$G$$ is not provable, and since that is exactly what $$G$$ says, $$G$$ is true. A statement can be true and unprovable, and the gap between truth and provability is what keeps the argument from collapsing into paradox.

Showing that the negation of $$G$$ is not provable either needs a little more. Gödel assumed a stronger condition he called ω-consistency; in 1936 J. Barkley Rosser modified the sentence so that plain consistency is enough. Either way, the system leaves a statement undecided, and that is the first incompleteness theorem.

Gödel numbering itself is the easy part of this story. The deeper achievement is that the formal system can represent the coding, substitution and proof-checking operations internally, so that it does not merely have codes attached from outside but can reason about them. A universal computer does the same when it takes a program description as data and runs it, and modern software does it constantly when it serialises objects into byte strings, compiles source code into machine code, or signs and hashes files. What looks familiar today because computers made representation everywhere was, in 1931, a shocking discovery: once statements become numbers, arithmetic can say "this formula is not provable" about itself, and mean it.
