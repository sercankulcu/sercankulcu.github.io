---
title: "Berry's Paradox"
excerpt: "Berry's Paradox, the 'smallest number not describable in fewer than twenty words', and how it connects to Godel's theorems and Kolmogorov complexity."
date: 2012-02-16
permalink: /posts/2012/02/the-berry-s-paradox/
tags:
  - mathematics
  - paradox
---

Berry's Paradox lives in the uncomfortable space between language and mathematics, where ordinary words meet formal definitions and produce results neither can handle alone.

Bertrand Russell, who was the first to discuss it in print, credited it to G. G. Berry, a junior librarian at the Bodleian Library in Oxford. Russell wrote about it in 1906 and again in his 1908 paper "Mathematical Logic as Based on the Theory of Types," where he used it, alongside the liar and his own set paradox, as evidence that careless self-reference leads to contradiction.

<img width="200" height="143" alt="berry paradox" src="/images/posts/the-berry-s-paradox.webp" style="float: left; margin-right: 10px;" />

The standard form: consider "the smallest positive integer that cannot be described in fewer than twenty words." Count the words: *the-smallest-positive-integer-that-cannot-be-described-in-fewer-than-twenty-words* is thirteen words. So the sentence is itself a description of a number, in fewer than twenty words, that claims to be indescribable in fewer than twenty words.

It seems at first that such a number must exist. There are only finitely many English phrases shorter than twenty words, so they can describe only finitely many numbers, and there are infinitely many positive integers. Some numbers must be left over, and among those there is a smallest one. But the moment we name it with the phrase above, it is no longer left over. If the definition succeeds, it refutes itself.

## Why the contradiction appears

The problem is the word "described." It sounds precise. In practice it hides several decisions:

- Described in which language? English, French, a formal notation?
- By whose reading? Does "the successor of the number of days in a year" describe 366, or 367 in a leap year?
- Are synonymous descriptions the same description?
- Can a description contain references to other descriptions, including itself?

Natural language is flexible enough that "describable in fewer than twenty words" is not a well-defined property. The phrase that names the paradoxical number uses the word "described" while it is itself one of the descriptions being counted. Any attempt to fix the meaning of "described" inside the same language runs into the same circle.

## From paradox to theorem

The interesting thing about Berry's Paradox is that, once the word "described" is made precise, the contradiction turns into a proof.

The usual link people draw is with Gödel's 1931 incompleteness theorems, but Gödel's construction is closer to the liar paradox than to Berry's. Gödel numbered the formulas of arithmetic so that arithmetic could talk about its own statements, and then built a sentence that says, in effect, "this sentence is not provable." That is the liar's "this sentence is false" with truth replaced by provability. Gödel himself mentioned the liar and Richard's paradox, a close cousin of Berry's, as the inspiration.

Berry's version was used for incompleteness later. In 1989 George Boolos published a short new proof of Gödel's first incompleteness theorem built directly on Berry's paradox. He replaced "described in fewer than twenty words" with "defined by a formula of arithmetic with fewer than k symbols", which is a precise notion, and showed that a consistent theory cannot prove all true statements of that kind.

The other place where Berry reappears is Kolmogorov complexity, developed independently in the 1960s by Kolmogorov, Chaitin and Solomonoff. Here a "description" of a string or number means a computer program that prints it, and its complexity is the length of the shortest such program. This is the precise version of "described in fewer than n words." In the 1970s Chaitin used it to prove a Berry-style result: for any consistent formal system there is a fixed bound L such that the system cannot prove that any particular string has complexity greater than L, even though almost all strings do. The reason is the paradox again. If the system could prove such statements, a short program could search through its proofs and print the first string proved to be complex, and that short program would itself be a short description of a supposedly complex string.

## What it means in practice

In computer science and formal methods, we remove the ambiguity that makes Berry's Paradox possible by defining things with explicit syntax and semantics. A formal language specifies exactly what counts as a valid expression and exactly what it means. Once that is done, the paradox does not disappear; it becomes a limit on what the formal system can prove about itself.

Natural language is harder to control. Words look precise while their meanings shift with context. To me, Berry's Paradox is a sharp reminder of that: a sentence that appears to make a specific mathematical claim but depends on a word that cannot carry the weight. The sentence looks like a programming statement. Run it and you get a runtime error.

**Sources:** [Berry paradox (Wikipedia)](https://en.wikipedia.org/wiki/Berry_paradox), [Berry Paradox (MathWorld)](https://mathworld.wolfram.com/BerryParadox.html), [The Berry Paradox, G. J. Chaitin (arXiv)](https://arxiv.org/abs/chao-dyn/9406002)
