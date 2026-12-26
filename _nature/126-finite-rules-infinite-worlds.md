---
title: 'Finite Rules, Infinite Worlds'
date: 2025-10-15
description: "Finite rules can generate infinite sets, but Cantor's diagonal argument and Turing's computable numbers show most real numbers have no finite description."
permalink: /nature/126-finite-rules-infinite-worlds/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 126
tags:
   - recursion
   - infinity
   - formal-systems
   - generativity
   - complexity
---

Every description we can write is finite. A book has a last page, a program has a last line, and a grammar has a fixed number of rules. Yet finite descriptions can define collections with no upper limit. [The previous essay](/nature/125-what-is-recursion/) showed how recursion works; this one looks at the infinity it produces. What kind of infinity is it, are there different kinds, and can finite rules reach all of them? The last question has a surprising answer.

## Generating Instead of Listing

The natural numbers are the oldest example:

$$
0,1,2,3,\ldots
$$

No finite list contains them all, but one rule is enough: given $$n$$, produce $$n+1$$. Listing every natural number would need infinite space. Saying how to generate them takes a single line. This is the power of a **generative description**: it replaces an infinite list with a short instruction.

The same pattern turns up wherever symbols are combined. The alphabet $$\{0,1\}$$ has only two symbols, but strings over it can have any length:

$$
0,\ 1,\ 00,\ 01,\ 10,\ 11,\ 000,\ldots
$$

A grammar with two rules,

$$
S\rightarrow aS,\qquad S\rightarrow b,
$$

produces the infinite language

$$
b,\ ab,\ aab,\ aaab,\ldots
$$

Balanced parentheses can be nested without limit, as in $$()$$, $$(())$$, $$()()$$ and $$((()))$$. Arithmetic expressions such as $$1+2$$, $$(1+2)\times3$$ and $$((1+2)\times3)-4$$ can contain subexpressions inside subexpressions. Polynomials such as $$1$$, $$x+1$$ and $$x^2+3x+2$$ can have any degree. Set theory starts from the empty set and builds sets of earlier sets, with no final stage. In every case the rules are finite and the collection they define is not, because some rule can be applied to its own output.

A program shows the same thing in action:

```text
while true:
    print("A")
```

The source code is two short lines, and its output has no limit fixed in advance. A physical machine will eventually stop or break, but the computation it describes does not end by itself. The fractals, L-systems and Mandelbrot iterations of the earlier essays are visual versions of this idea, and the essay after next shows how human grammar uses it.

## Potential and Actual Infinity

The counting rule suggests one picture of infinity: a process that can always take one more step. Philosophers call this **potential infinity**. A different picture treats the whole infinite collection as a finished object that exists all at once. This is **actual infinity**.

The distinction goes back to Aristotle. In Book III of the *Physics* he argued that infinity exists only potentially. You can always add another number or divide a line once more, but there is never a completed infinite quantity in the world. For about two thousand years most mathematicians followed him and treated actual infinities with suspicion. Modern mathematics changed its mind. Set theory takes the set of all natural numbers as a single object and reasons about it like any other.

## Cantor and the Sizes of Infinity

The person most responsible for this change was Georg Cantor. In the 1870s he began asking a question that sounds absurd: can one infinite set be larger than another? His tool was pairing. Two sets have the same size if their elements can be matched one to one with nothing left over. An infinite set that can be matched with the natural numbers is called **countable**, because its elements can be arranged in a list, first, second, third, and so on, even if the list never ends.

Many infinite sets turn out to be countable. The integers can be listed as $$0,1,-1,2,-2,\ldots$$. The fractions can be listed too, with some cleverness. So can all finite strings over a finite alphabet: list the strings of length 1, then length 2, then length 3, and every string appears somewhere.

The real numbers are different. In 1891 Cantor published his **diagonal argument**. Suppose someone claims to have a complete list of the real numbers between 0 and 1, written as infinite decimals. Build a new number by changing the first digit of the first number, the second digit of the second number, and so on down the diagonal, using only the digits 4 and 5 so that double spellings such as 0.5 and 0.4999... cause no trouble. The new number differs from every number on the list in at least one place, so the list was not complete after all. No list can ever contain all the real numbers. They are **uncountable**, a strictly larger infinity than the natural numbers.

## More Worlds Than Rules

Put these two results side by side and something striking follows. Every rule, grammar, program or definition we could ever write is a finite string over a finite alphabet. We have just seen that such strings are countable. So there are only countably many finite descriptions in total. But there are uncountably many real numbers, and uncountably many infinite sets of natural numbers.

For any fixed system of description the conclusion is unavoidable: almost all real numbers have no finite description in it. Alan Turing made a version of this precise in his 1936 paper "On Computable Numbers". He defined a real number as computable if some machine can print its digits one by one, and showed that there are only countably many such machines, which makes the computable numbers a tiny part of the real line. Numbers like $$\sqrt{2}$$ and $$\pi$$ have short generating rules. Most numbers do not; their digits follow no pattern that any finite rule could capture.

This is a useful correction to the theme of this chapter. Finite rules can define infinite worlds, but only some of them. The infinities that rules can reach are the structured ones, the ones with a pattern that can be stated. The rest, which is most of them in Cantor's sense, can be proved to exist but never individually described. Later, information theory will give a related idea: a random sequence is one that cannot be compressed into anything shorter than itself.

## Rules Work by Excluding

One more point keeps "infinite" from sounding like "anything goes". An infinite space of possibilities is not the same as an unlimited one. A grammar generates infinitely many sentences, but it also rules out infinitely many malformed strings. Physical laws allow infinitely many trajectories and forbid infinitely many others. A developmental system can produce a vast number of organisms, yet most imaginable creatures can never arise from it. Rules create their infinite worlds by drawing boundaries, not by removing them.

That is what separates a generative system from a random one. The language of $$S\rightarrow aS,\ S\rightarrow b$$ is infinite, but you can tell immediately whether a string belongs to it. The natural numbers never end, but each one has a definite place. Finite rules give us infinities we can move around in, reason about and prove things about. Cantor showed that beyond them lies a far larger infinity that no rule can reach, and the gap between the two is one of the most surprising facts mathematics has found.
