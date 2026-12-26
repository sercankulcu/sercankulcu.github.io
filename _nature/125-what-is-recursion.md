---
title: 'What Is Recursion?'
date: 2025-10-14
description: "Recursion is defined by a base case and a recursive case, shown with factorials, lists and trees, and set apart from iteration and self-reference."
permalink: /nature/125-what-is-recursion/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 125
tags:
   - recursion
   - mathematics
   - computation
   - self-reference
---

A tree has branches, and the branches have smaller branches. A family tree lists parents, whose own histories list parents. A recursive function solves a problem by calling a smaller version of itself. All three follow the same idea. **Recursion** is the construction of a structure or a process in terms of simpler instances of the same kind. The L-systems, the Mandelbrot iteration and the biomorphs of the previous essays all depended on it. This essay looks at the idea itself: what a recursive definition is made of, why it is not circular, and how it differs from several ideas it is often confused with.

## Base Case and Recursive Case

Every working recursive definition has two parts. The **base case** is a simplest case that is answered directly and stops the process. The **recursive case** is a rule that reduces any other case to one or more smaller cases of the same kind.

The standard example is the factorial. Written out, it is

$$
n!=n(n-1)(n-2)\cdots1 .
$$

Defined recursively, it becomes

$$
0!=1,\qquad n!=n\cdot(n-1)!\quad\text{for } n>0 .
$$

The second line uses the factorial to define the factorial, which at first looks like cheating. It is not, because the argument gets smaller each time: $$4!$$ asks for $$3!$$, which asks for $$2!$$, and so on down to $$0!$$, which is simply 1. The chain $$n,\ n-1,\ n-2,\ \ldots,\ 0$$ must end, because the natural numbers cannot decrease forever.

Mathematicians call such a definition **well-founded**: every chain of "smaller" cases reaches the bottom in finitely many steps. A circular definition goes round and round at the same level. A recursive one goes down a staircase that has a floor. Remove the floor, by forgetting the base case, and the process never ends. In a real computer that shows up as a program that runs forever or crashes with a stack overflow, a mechanism a later essay looks at in detail.

The Fibonacci numbers show that the recursive case may need more than one smaller instance:

$$
F_0=0,\qquad F_1=1,\qquad F_n=F_{n-1}+F_{n-2}.
$$

Here there are two base cases, because each new term reaches back two steps.

## Recursion Follows Structure

Recursion is not only about numbers. Often the "smaller instance" is a part of the object. A linked list, one of the most ordinary structures in programming, is defined this way: a list is either empty, or an element followed by another list. A binary tree is either empty, or a node with two smaller trees under it. A set of strings can be defined by saying that the empty string belongs to it, and that if $$w$$ belongs, so does $$aw$$; two short rules produce infinitely many members.

When an object is built like this, the natural way to process it is to follow the same shape. To add up a list, add the first element to the sum of the rest. To count the nodes of a tree, count the root and then count each subtree. To evaluate an arithmetic expression, evaluate its subexpressions first. This is called **structural recursion**: the algorithm mirrors the way the data was constructed. Russian nesting dolls give the everyday picture. To find the smallest doll, open the outer one and do the same thing to whatever is inside, until there is nothing left to open.

Fractals are the geometric version. A Sierpiński triangle consists of three smaller Sierpiński triangles, and the Koch curve replaces each segment with a smaller copy of the generating pattern. Recursion can also run through two definitions at once. Zero is even and not odd; after that, a number is even if the number before it is odd, and odd if the number before it is even. Both base cases are needed:

$$
\text{even}(0)=\text{true},\qquad \text{odd}(0)=\text{false},
$$

$$
\text{even}(n)=\text{odd}(n-1),\qquad \text{odd}(n)=\text{even}(n-1)\qquad\text{for } n>0 .
$$

Asking whether 3 is odd starts a short relay: $$\text{odd}(3)$$ hands over to $$\text{even}(2)$$, then to $$\text{odd}(1)$$, then to $$\text{even}(0)$$, which is true by definition, so 3 is odd. Asking whether 1 is even takes a single step, to $$\text{odd}(0)$$, which is false. If the line $$\text{odd}(0)=\text{false}$$ were left out, that second question would have no answer. The condition $$n>0$$ matters too, since it prevents the recursive lines from being applied to zero itself. Without it, the rules could pass $$\text{odd}(0)$$ on to $$\text{even}(-1)$$ and keep going downward forever. This **mutual recursion** shows that recursion does not require a function to call itself directly. It only requires a chain of references in which every path, not just some of them, reaches a base case.

## What Recursion Is Not

Several neighbouring ideas are easy to mix up with recursion, and separating them makes each one clearer.

Recursion is not the same as **iteration**. A loop that multiplies $$1\times2\times3\times\cdots\times n$$ computes the factorial without any self-reference. Many recursive procedures can be rewritten as loops, and the reverse is also true. The difference is in how the problem is described. Iteration repeats a step; recursion defines a whole by its parts. For problems that are naturally nested, such as trees, expressions or sentences, the recursive description is usually the clearer one.

Recursion is not the same as **self-similarity**. Recursive processes often produce shapes that look alike at different scales, as fractals do. But a recursive sorting algorithm produces a sorted list, which looks like nothing at all, and a coastline can look self-similar without any recursive rule behind it. Self-similarity describes an appearance; recursion describes a way of building.

Recursion is also not the same as **self-reference**. In recursion, a process applies to smaller or earlier versions of itself. In self-reference, a statement or object refers to itself as a whole. The factorial is recursive. "This sentence is false" is self-referential, and it has no base case to fall back on. Its truth depends only on itself, and because it denies its own truth, it turns into a paradox. Self-reference will become a major topic later in the series, when it leads to the limits of logic.

Finally, recursion has a twin in proof. **Mathematical induction** proves that a statement holds for every natural number by proving a base case and then showing that each case implies the next. The structure is the same as a recursive definition. Recursion builds an infinite family of objects; induction proves things about all of them. Two essays from now we will see how closely the two are tied.

## Why the Idea Matters

The power of recursion is compression. Instead of listing every element of a large structure, we state how one level produces the next and where the process stops. A few lines can describe a tree of any size, a sentence of any length, or a curve with detail at every scale. That is why recursion appears in grammar, in data structures, in fractal geometry, and, more loosely, in the branching of plants and the nested phrases of music. The coming essays look at each of these, and at how often the word is used for things that only resemble recursion.

Compression has a price, though. Knowing a recursive rule is not the same as knowing all its consequences. The rule for the Mandelbrot set is one line long and its boundary is still being explored. A recursive definition tells us exactly how to build something, step by step. It does not tell us in advance what we will find when we do.
