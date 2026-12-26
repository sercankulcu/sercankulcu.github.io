---
title: 'The Logistic Map and Bifurcation'
date: 2025-10-01
description: "Working the logistic map by hand, the essay follows fixed points, period doubling, the Feigenbaum constant, periodic windows and period three into chaos."
permalink: /nature/112-the-logistic-map-and-bifurcation/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 112
tags:
   - iteration
   - nonlinearity
   - chaos
   - dynamical-systems
   - models
---

One of the most famous equations in chaos theory is almost absurdly simple:

$$
x_{n+1}=rx_n(1-x_n)
$$

This is the **logistic map**. It was inspired by population growth, and [the essay on chaos](/nature/110-chaos/) already mentioned that Robert May made it famous in 1976 as an example of how a tiny model can behave in complicated ways. This essay looks inside it. As the single parameter $$r$$ changes, the same one-line recurrence produces extinction, a stable population, regular oscillation, a cascade of period doublings, chaos, and windows where order returns. My claim is that the map is worth studying less as biology than as a complete, small laboratory in which every step from order to chaos can be computed by hand.

## From Population to Equation

Let $$x_n$$ be the population in generation $$n$$, measured as a fraction of the largest population the environment could hold, so that it lies between 0 and 1. If growth were unconstrained we might write $$x_{n+1}=rx_n$$: more individuals produce proportionally more offspring, and the population grows geometrically for any $$r>1$$. Real populations face limited food and space. The factor $$1-x_n$$ captures this crudely: when the population is small it is close to 1 and growth is almost free, and as the population approaches the limit it falls toward 0 and chokes growth. The product of the two factors is a nonlinear feedback, and that nonlinearity is the source of everything that follows. (The continuous version of this idea is older; Pierre-François Verhulst proposed the logistic growth equation in 1838. The discrete map behaves very differently, because each generation jumps rather than flows.)

For values of $$r$$ between 0 and 4, a starting value between 0 and 1 stays between 0 and 1 forever, so the sequence is always bounded. What changes with $$r$$ is the long-term behaviour, and a qualitative change of long-term behaviour caused by a change in a parameter is called a **bifurcation**. The logistic map is an ideal place to see bifurcations, because it has many of them and they can be followed exactly.

## Fixed Points and Their Stability

A fixed point $$x^*$$ is a value that the map leaves unchanged:

$$
x^*=rx^*(1-x^*)
$$

There are two solutions. One is $$x^*=0$$, extinction. The other is

$$
x^*=1-\frac{1}{r}
$$

which lies between 0 and 1 only when $$r>1$$. But existence is not the same as stability. A fixed point can exist mathematically while every nearby trajectory runs away from it, like a pencil balanced on its tip. To test stability we look at the derivative of the map, $$f(x)=rx(1-x)$$, at the fixed point:

$$
f'(x)=r(1-2x)
$$

If $$\lvert f'(x^*)\rvert<1$$, a small deviation shrinks at each step and the fixed point attracts; if $$\lvert f'(x^*)\rvert>1$$, the deviation grows. At $$x^*=0$$ the derivative is $$r$$, so extinction is stable when $$r<1$$: the growth rate is too weak to sustain any population. At $$x^*=1-1/r$$ the derivative works out to $$2-r$$, so the non-zero population is stable exactly when $$1<r<3$$.

A worked example shows what this means. Take $$r=2.5$$. The formula predicts a stable population of $$1-1/2.5=0.6$$, and indeed, starting from 0.1 or 0.9 or almost anything else, the iterates settle on 0.6. The system forgets its starting point and a single attractor governs the dynamics. When we draw such long-term behaviour we discard the first few hundred iterations, the **transients**, because they only show the approach; what remains is the attractor itself. This distinction between transient and long-run behaviour is central to all of dynamical systems.

## Period Doubling and the Route to Chaos

At $$r=3$$ the derivative at the fixed point reaches $$-1$$ and the fixed point loses its stability. It still exists, but trajectories no longer settle on it. Instead they settle into an alternation between two values: high, low, high, low. This is a **period-2 orbit**, and its birth is the first bifurcation of the cascade. The two values can be found exactly by solving $$f(f(x))=x$$, which gives

$$
x=\frac{(r+1)\pm\sqrt{(r+1)(r-3)}}{2r}
$$

For $$r=3.2$$ this gives about 0.513 and 0.799, and a computer run confirms that the population alternates between those two numbers forever. Notice that the square root is real only when $$r\ge 3$$, so the formula itself announces where the cycle is born.

Increase $$r$$ again and the period-2 cycle loses stability in turn. At $$r=1+\sqrt{6}\approx 3.449$$ it is replaced by a period-4 cycle; at $$r=3.5$$ the population visits roughly 0.501, 0.875, 0.383 and 0.827 in a repeating loop. Then come period 8, 16, 32, each appearing after a shorter increase in $$r$$ than the one before. The doublings pile up at about $$r_\infty\approx 3.5699$$. Beyond that point, for many values of $$r$$, the sequence stays bounded and fully deterministic, yet it no longer settles into any repeating cycle. No random term has been added. Chaos has emerged from iteration alone.

The shrinking gaps between doublings hide the most surprising fact about the cascade. If $$r_n$$ is the parameter value where the period-$$2^n$$ cycle appears, the ratio of successive gaps

$$
\delta=\lim_{n\to\infty}\frac{r_n-r_{n-1}}{r_{n+1}-r_n}\approx 4.669
$$

is the **Feigenbaum constant**. As the essay on chaos described, Mitchell Feigenbaum found the same number in very different maps, and experimenters later found it in fluids and electronic circuits. The reason is that this route to chaos depends only on broad features of the map, essentially that it has a single smooth hump, curved like a parabola at its top, and not on its formula. It is the dynamical counterpart of universality in phase transitions, where unrelated materials share the same critical exponents.

The **bifurcation diagram** puts all of this into one picture. Along the horizontal axis runs $$r$$; above each value we plot the long-term values of $$x_n$$ after the transients are discarded. For low $$r$$ there is one branch, then it splits into two, then four, then a fine branching tree that dissolves into dense grey bands of chaos. It is one of the iconic images of nonlinear dynamics, and its first branches can be traced back to the stability calculation above.

## Inside the Chaotic Regime

Chaos in the logistic map is not uniform. The bifurcation diagram beyond $$r_\infty$$ is cut by white stripes, **periodic windows** where stable cycles reappear. The largest begins near $$r\approx 3.83$$ with a cycle of period three, which itself period-doubles back into chaos; [the essay on order hidden inside chaos](/nature/114-order-hidden-inside-chaos/) looks at these windows more closely. Period three also has a special place in the theory. In 1975 Tien-Yien Li and James Yorke proved that if a continuous map of an interval has a point of period three, it has points of every period, together with an uncountable set of trajectories that never become periodic. Their paper's title, "Period Three Implies Chaos", gave the subject its name. The part of the result about periods turned out to be a special case of a theorem published by Oleksandr Sharkovsky in 1964, which orders all the natural numbers so that a cycle of any period forces cycles of every period that comes after it in the ordering, with 3 first of all. A small structural clue, one cycle of length three, guarantees enormously rich dynamics.

Inside the chaotic bands the butterfly effect, which [the previous essay](/nature/111-the-butterfly-effect/) discussed in the atmosphere, can be seen with a pocket calculator. Take $$r=3.9$$ and start two runs at 0.2 and 0.2000001. For the first ten steps they agree to four decimal places. By step 20 they read 0.2926 and 0.2964. By step 30 they read 0.8876 and 0.6536 and are unrelated from then on. Every value still follows exactly from the one before; given exact $$x_0$$ and exact $$r$$, the whole sequence is fixed. The unpredictability comes from sensitivity combined with finite precision, which makes the map a clean demonstration that determinism does not imply long-term predictability.

The same point has a practical edge in computing. Computers store numbers with finite precision, and in a chaotic regime tiny rounding differences grow just as the difference between 0.2 and 0.2000001 did. Two machines, two compilers or two number formats can produce different trajectories after a few dozen steps from the same program. This does not make the mathematics inconsistent; it means that numerical representation itself becomes part of the dynamics. What remains reliable in such simulations are statistical properties, such as how often the trajectory visits each part of the interval, not individual long-range values.

## What the Map Is For

The logistic map began as a population model, but its chaotic behaviour should not be read as a realistic description of most animal populations. Real populations have noise, age structure, spatial spread and changing environments, and ecologists still debate how often true chaos appears in the field. The map's lasting value is conceptual. It became a population model, a teaching example, a laboratory for the route to chaos and a test case for universality, which is a good example of how a scientific model can outgrow the problem that inspired it.

Bifurcation also resembles what is now often called a tipping point: a gradual change in a parameter produces an abrupt change in behaviour. Not every tipping point has the logistic map's structure, but the general lesson carries over, and it is the one I find most useful. The map breaks the simple story in which systems slide smoothly from order to disorder. Instead it shows stability, then periodicity, then doubling, then chaos, then windows of order inside the chaos, with a boundary between them that is itself finely structured. A single equation with one parameter compresses the main ideas of nonlinear dynamics: that stability can be lost, that simple rules can generate complexity, that chaos can be deterministic and that the same patterns can appear across very different systems. All of this comes from one line of algebra that can be worked out on a pocket calculator.
