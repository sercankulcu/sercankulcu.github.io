---
title: 'Infinite Complexity from a Tiny Equation'
date: 2025-10-12
description: "Kolmogorov complexity and Wolfram's computational irreducibility show how a one-line rule can be short to state, rich in detail and hard to predict."
permalink: /nature/123-infinite-complexity-from-a-tiny-equation/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 123
tags:
   - complexity
   - iteration
   - mandelbrot-set
   - recursion
   - computation
---

The equation fits on one line:

$$
z_{n+1}=z_n^2+c
$$

The image it defines has no end. Zoom into the edge of the Mandelbrot set and new spirals, filaments and miniature copies keep appearing, however deep you go. [The previous essay](/nature/122-the-mandelbrot-set/) described what the set looks like. This one asks a different question: what does it mean to say that a one-line rule "contains" so much? The answer involves three ideas that are easy to confuse: how long a description is, how much detail it produces, and how much work it takes to find out what it produces.

## Short Description, Endless Detail

One way to measure the complexity of an object is to ask for the length of the shortest program that can produce it. This is the idea of **algorithmic information**, developed independently in the 1960s by Ray Solomonoff, Andrey Kolmogorov and Gregory Chaitin, and usually called Kolmogorov complexity. A string of a million zeros has a tiny description ("print 0 a million times"). A truly random string of a million digits has no description much shorter than the string itself.

By this measure the Mandelbrot set is a simple object. A program of a dozen lines can generate it, and the instruction "draw the points whose orbit of zero stays bounded" is far shorter than any stored image of it. Yet the output looks wildly irregular. So geometric detail and description length are not the same thing. An object can have infinitely many features and still be highly compressible, because one rule produces all of them.

This also shows that complexity is not the same as randomness. Every point of the Mandelbrot set is fixed by exact arithmetic; nothing in it is left to chance. Still, the boundary looks as tangled as a random scribble. An irregular appearance does not prove a random origin. Deterministic rules with feedback can produce it, and the feedback here is plain to see: each output $$z_n$$ becomes the next input, so the system keeps working on its own results.

Notice also where the infinity lives. A point belongs to the set if its orbit stays bounded forever. That word "forever" is part of the definition, and no computer can check it directly. The exact object is defined by an infinite condition, while every picture we make is a finite test of it.

## Easy to Run, Hard to Foresee

Knowing the rule does not mean knowing its consequences. To decide whether one particular point near the boundary escapes, there is often nothing better to do than iterate, perhaps for many thousands of steps. Writing down the law takes seconds; working out what it does may take hours of computation.

Stephen Wolfram gave this situation a name in the 1980s, and later a central place in his book *A New Kind of Science* (2002): **computational irreducibility**. For some systems, he argued, no shortcut exists. The only way to know the state after a million steps is to compute all the steps in between. Whether a given system is irreducible in this strict sense is usually hard to prove, but the idea captures something real about the Mandelbrot set and about chaotic systems in general. One step of the rule is trivial. The long-term outcome can still be practically impossible to predict without running it.

This is the same split we met with chaos. A system can be easy to run and hard to foresee. Generation and prediction are different tasks, and a small description guarantees only the first.

## Simple Laws, Complicated World

The question reaches well beyond fractals. Physics has a long record of finding compact laws: Newton's laws of motion, Maxwell's four equations of electromagnetism, Einstein's field equations. If the laws are this short, why is the world so complicated? Why do we have mountains, storms, forests and cities rather than something plain?

The Mandelbrot set offers part of an answer. A law does not have to list every mountain or every organism. It specifies how states change. The details come from three other sources: the starting state (in the Mandelbrot set, the choice of $$c$$ plays this role), sensitivity to small differences, and long repetition. Roughly, complexity comes from law plus state plus iteration. [Recursion](/nature/125-what-is-recursion/) adds a fourth ingredient, structure within structure, and higher levels of organisation such as molecules, cells and societies can build on each other. None of this requires the fundamental rules to grow more complicated.

There is a limit to this hope, and it should be stated clearly. The fact that some complicated things have short generators does not mean all of them do. Most long strings have no short description at all. Whether our universe is closer to the Mandelbrot set or to a random string is not something the mathematics can decide for us; that is a question for physics.

## Is the Detail Already There?

A philosophical puzzle remains. Before anyone computed a particular spiral deep in the boundary, did it exist? A mathematical realist says yes: the computation revealed a structure that was already part of mathematics. A formalist says the spiral is a consequence of the rule inside a formal system, and nothing more. Both agree on the practical point. The computer did not invent the spiral, and no programmer chose its shape. The definition fixed it, and the computation unfolded it.

That practical point changed how mathematics is done. In the 1980s researchers could see structures in the Mandelbrot set before they could prove anything about them. Pictures raised questions, the most famous being whether the set is connected, and proofs followed. Computation became a partner in discovery rather than only a tool for checking.

Human minds are finite, and they can still write down definitions of objects that no finite mind can survey. We can understand the rule completely and never finish exploring what it implies. The Mandelbrot set makes that gap visible on a screen: the whole cause is in front of us in one line, and the effects keep going past the edge of every image we can draw.
