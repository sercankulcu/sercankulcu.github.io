---
title: "Zeno's Paradox"
excerpt: "Zeno's Dichotomy and Achilles paradoxes, how a convergent geometric series resolves them, and why the philosophical question of motion remains open."
date: 2012-02-18
permalink: /posts/2012/02/the-zeno-s-paradox/
tags:
  - mathematics
  - paradox
---

Achilles runs ten metres in a second and the tortoise, a very athletic one, runs one metre. To make the race fair, the tortoise starts a hundred metres ahead. Everybody knows who will win, and Zeno of Elea, a Greek philosopher of the fifth century BCE, had an argument that it cannot happen.

<img width="200" height="133" alt="zeno paradox" src="/images/posts/the-zeno-s-paradox.webp" style="float: left; margin-right: 10px;" />

Before Achilles can pass the tortoise, he has to reach the place where it started. When he gets there, the tortoise has moved on. He runs to its new place, and it has moved again. The gap becomes smaller and smaller, but each time he arrives, there is another small piece left to run. The list has no end, so, says Zeno, he never catches up.

## Counting the seconds

Let us take a stopwatch and follow the argument exactly as it is told. Achilles needs 10 seconds for the first hundred metres. In that time the tortoise has gone 10 metres, and he needs 1 second for those. Then there is 1 metre left, which takes 0.1 seconds, then 0.01, and so on. The total time is

**10 + 1 + 0.1 + 0.01 + ...**

The list really is endless, and in this Zeno is right. But look at the sum: after each step the stopwatch shows 11, 11.1, 11.11, and it will never show 12. All the infinitely many pieces together fit into 11.111... seconds, which is 11 and one ninth. At that moment Achilles is beside the tortoise, 111 and one ninth metres from his starting line, and after it he is in front.

This is a geometric series: each term is the one before it multiplied by a fixed number r. When r lies between −1 and 1, the sum is a/(1 − r), where a is the first term. Here a = 10 and r = 1/10, so the sum is 10/0.9, the same 11 and one ninth.

The hidden step in the argument is the word "never". Zeno divides a short time into infinitely many parts and then speaks as if infinitely many parts must need an infinite time. They do not, because the parts shrink as fast as the distances do.

## Crossing a room

A second paradox, the Dichotomy, needs only one person and no tortoise. To cross a room you must first reach the middle. Then you must cover half of what remains, then half of that. As parts of the room, the pieces are

**1/2 + 1/4 + 1/8 + 1/16 + ...**

and the formula gives (1/2)/(1 − 1/2) = **1**. The pieces make exactly one room, as they should.

But the argument can also be told backwards, and this version is nastier. Before you reach the middle, you must reach the first quarter. Before the quarter, the eighth, and before that the sixteenth. The lengths still add up to 1, but now the list has no first step. The sum does not tell us how such a walk begins.

## A long wait for an exact answer

Archimedes added up a series of this kind already in the third century BCE. In the seventeenth century Newton and Leibniz developed calculus, and it worked very well, although nobody could say clearly what it stood on. Only in the nineteenth century did Cauchy and Weierstrass give a rigorous theory of limits. The sum of an infinite series is not the result of finishing an endless addition. It is the value that the partial sums approach as closely as we like, as 11, 11.1 and 11.11 approach 11 and one ninth. Zeno had waited more than two thousand years for that sentence.

## What he wanted to prove

It would be a mistake to imagine that Zeno had never seen a fast runner pass a slow one. He was a student of Parmenides, who taught that reality is one and does not change, and that motion is an illusion. The paradoxes are usually read as a defence of the teacher. If our ordinary idea of motion leads to nonsense, perhaps his strange one deserves a hearing.

Aristotle answered him long before calculus. He distinguished between dividing a length further and further, with no point at which one must stop, and having infinitely many parts all present at once. The first he called potential infinity, the second actual infinity, and he said that Zeno confuses them. Achilles simply runs, and the division into pieces is something that we do afterwards, with a pencil.

Philosophers still argue about whether this is enough. The stopwatch does not say what motion is, or whether real space can be divided for ever as the line in our calculation can. Some physicists ask whether space and time come in smallest pieces at the Planck scale. If they do, the endless list was never there. If they do not, every step across a room passes through infinitely many points, and the backwards story still has no first line.

So Zeno was wrong about the race. About the question of how a continuous thing is made, he found a real difficulty, and mathematics alone has not completely settled it.

**Sources:** [Zeno's Paradoxes (Stanford Encyclopedia of Philosophy)](https://plato.stanford.edu/entries/paradox-zeno/), [A history of the calculus (MacTutor)](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/)
