---
title: "Zeno's Paradox"
excerpt: "Zeno's Dichotomy and Achilles paradoxes, how a convergent geometric series resolves them, and why the philosophical question of motion remains open."
date: 2012-02-18
permalink: /posts/2012/02/the-zeno-s-paradox/
tags:
  - mathematics
  - paradox
---

Zeno of Elea, a Greek philosopher from the fifth century BCE, created several paradoxes about motion that troubled thinkers for two thousand years and ultimately demanded new mathematics to resolve.

One of the most famous, the Dichotomy Paradox, argues that motion is impossible. Before you can walk across a room, you must first walk halfway. Before you can cover that half, you must cover the first quarter. Before the quarter, the eighth. There are infinitely many steps before you can move at all — and, similarly, infinitely many steps before you complete any journey. Since an infinite number of tasks cannot be completed, motion cannot occur.

<img width="200" height="133" alt="zeno paradox" src="/images/posts/the-zeno-s-paradox.webp" style="float: left; margin-right: 10px;" />

The second version, Achilles and the Tortoise, makes the same argument through a race. Give the tortoise a hundred-meter head start. When Achilles reaches the place where the tortoise started, the tortoise has moved forward. When Achilles reaches that new position, the tortoise has moved again. The gap shrinks but never closes — at least not under this description.

Both arguments correctly observe that a finite distance can be divided into infinitely many segments. The error — which required more than two millennia to identify precisely — was in concluding that infinitely many segments must take infinitely long to traverse.

## The mathematical resolution

The key is that an infinite sum of decreasing terms can have a finite total. The relevant sum:

**1/2 + 1/4 + 1/8 + 1/16 + ...**

For a geometric series with ratio r, where r lies between -1 and 1, the sum converges to a/(1-r), where a is the first term. With a = 1/2 and r = 1/2:

Sum = (1/2)/(1 - 1/2) = **1**

So crossing a room by repeatedly covering half the remaining distance produces infinitely many segments whose total length is exactly 1 room. An infinite process with a finite result. Told backwards, as in the Dichotomy above, the lengths still add up to 1, but there is no first step, and the sum alone does not say how such a walk begins.

The time to cross those infinite segments is not infinite, because each segment also takes proportionally less time to cross. At a steady speed, both the distances and the times form convergent geometric series. Traversing infinitely many decreasing steps in finite time is not a contradiction — it is ordinary motion.

Archimedes had already summed a series of this kind in the third century BCE. Newton and Leibniz developed calculus in the seventeenth century to deal with tangents, areas and changing quantities, but its foundations stayed unclear, and a rigorous theory of limits came only in the nineteenth century, with Cauchy and Weierstrass. The limit of an infinite series — what its sum approaches as the number of terms grows without bound — gives a precise meaning to "infinitely many steps with a finite total." Zeno's paradox had to wait more than two thousand years for a precise mathematical answer.

## What Zeno was actually arguing

Zeno was a student of Parmenides, who held that reality is one and unchanging — that motion and plurality are illusions. The paradoxes are usually read not as sincere puzzles about mathematics but as an attempt to demonstrate that our ordinary experience of motion leads to logical contradictions, supporting Parmenides' view.

From this perspective, the mathematical resolution does not fully answer the philosophical challenge. It shows that an infinite series of steps can be completed in finite time, but it does not explain what motion is at the level of physical reality — whether space and time are continuous or discrete, and what "moving through infinitely many points" means physically rather than mathematically.

Aristotle's response, which predates calculus, distinguished between "potential infinity" (the ability to divide something further and further, without end) and "actual infinity" (having infinitely many divisions present all at once). Zeno, he argued, treats potential infinity as if it were actual infinity. You do not traverse infinitely many positions by completing them one by one — the infinite division is a description we impose, not a sequence the moving object executes.

This distinction remains philosophically contested and connects directly to questions in modern physics about whether space and time are fundamentally discrete at the Planck scale. Zeno's paradoxes were wrong about motion in the ways that matter for daily life. They identified a genuine puzzle about the nature of continuity that mathematics alone has not completely settled.

**Sources:** [Zeno's Paradoxes (Stanford Encyclopedia of Philosophy)](https://plato.stanford.edu/entries/paradox-zeno/), [A history of the calculus (MacTutor)](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/)
