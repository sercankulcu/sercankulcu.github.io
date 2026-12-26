---
title: 'What Is a Dynamical System?'
date: 2025-09-26
description: "A swinging pendulum is used to introduce states, state space, trajectories, fixed points, limit cycles, attractors, basins of attraction and bifurcations."
permalink: /nature/107-what-is-a-dynamical-system/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 107
tags:
   - dynamical-systems
   - mathematics
   - systems
   - evolution
   - models
---

Nature changes. Planets move, populations grow and crash, pendulums swing, weather develops, neurons fire. To study change in a systematic way, mathematics uses one simple idea: a **dynamical system** is a rule that tells you how a state changes over time. From this idea come most of the concepts in this part of the series: stability, oscillation, attractors, bifurcations and chaos. It is worth building them up slowly, with one familiar object in hand, a pendulum.

## State and State Space

A swinging pendulum at any moment has an angle and an angular velocity. If you know both, and you know the law of motion, you know everything the model needs to predict what happens next. That pair of numbers is the pendulum's **state**, and the numbers themselves are its **state variables**. For a simple population model, the state might be a single number, the population size. For weather, it is temperature, pressure, wind and humidity at thousands of points across the globe.

Choosing the state variables is already a modeling decision. With too few, important behavior is missed: knowing only the pendulum's angle, you cannot tell whether it is about to swing left or right. With too many, the model becomes needlessly complicated. A good state contains exactly the information that matters for the future.

All possible states together form the **state space**. The pendulum's state space is two-dimensional: one axis for angle, one for angular velocity. Each point is one possible condition of the pendulum, and as time passes, the system traces a path through this space called a **trajectory**. This is the key trick of the whole subject. Instead of picturing a weight moving back and forth, we watch a single point move across a plane. A frictionless pendulum traces a closed oval, returning to the same states again and again; a pendulum with friction spirals inward toward the point of zero angle and zero velocity. Different starting points may converge, diverge, loop or wander, and these shapes can be seen at a glance. State space turns dynamics into geometry.

## Rules in Continuous and Discrete Time

The rule can take two basic forms. In continuous time, a differential equation gives the rate of change at every instant:

$$
\frac{dx}{dt}=f(x)
$$

Here $$x$$ is the state and the function $$f$$ gives its instantaneous rate of change. For a pendulum with friction, written with angle $$\theta$$, length $$L$$, gravitational acceleration $$g$$ and a damping constant $$b$$, the rule is

$$
\frac{d^2\theta}{dt^2} = -\frac{g}{L}\sin\theta - b\,\frac{d\theta}{dt}
$$

which becomes a pair of first-order equations once we treat the angular velocity as a second state variable. Newton's laws, Maxwell's equations, the equations of fluid flow and many population models are all rules of this kind. They do not just describe what exists; they say how states evolve.

In discrete time, the system updates in steps, as when an insect population is counted once per generation or a computer simulation updates once per cycle:

$$
x_{n+1}=f(x_n)
$$

The next state is found by applying the rule to the current one. This simple form will become central when we meet the logistic map.

A system is **deterministic** if the current state fixes the future uniquely: same state, same rule, same future. Classical mechanics is usually modeled this way. Other models are **stochastic**, with the next state drawn from a probability distribution, as in models of radioactive decay, small populations or financial markets. Randomness and dynamics can live together. And [determinism does not guarantee](/nature/109-determinism-is-not-predictability/) that we can predict anything in practice.

## Where Things Settle

Some states do not change at all. In a discrete system, a **fixed point** is a state $$x^*$$ with

$$
f(x^*)=x^*
$$

and in a continuous system it is a state where the rate of change is zero. A pendulum hanging straight down and at rest is at a fixed point. So, in principle, is a pendulum balanced perfectly upside down. The difference between them is stability. Nudge the hanging pendulum and it swings back: small disturbances die out, like a marble at the bottom of a bowl. Nudge the upside-down pendulum and it falls: small disturbances grow, like a marble on top of a hill. Both states are mathematically possible, but only the stable one is ever seen for long.

Not every system settles to a point. Some cycle. Predator and prey populations rise and fall in turn, hearts beat, and many biological rhythms repeat on their own. In state space this appears as a closed loop, and when nearby trajectories are drawn toward the loop it is called a **limit cycle**. The general name for a set of states that trajectories approach over time is an **attractor**. Fixed points and cycles are the simplest attractors; chaos will later introduce far stranger ones.

A system can have more than one attractor, and then the starting point decides which one it reaches. The set of starting states that lead to a given attractor is its **basin of attraction**. A ball released on a landscape of several valleys ends up in one of them, and which valley depends on where it started. Near the border between two basins, very small differences in the starting state decide between two quite different futures.

A **phase portrait** draws many trajectories in state space at once, showing how states flow rather than how one variable changes over time. On a single picture it reveals fixed points, cycles, attractors and the separatrices, the dividing curves between basins. For the pendulum, a phase portrait shows ovals of back-and-forth swinging near the bottom, wavy lines for a pendulum spinning over the top, and a separatrix between the two.

## Parameters, Laws and Choices

Most rules also contain **parameters**: a growth rate, a damping constant, a temperature, the strength of a coupling between parts. Parameters are not state variables. They stay fixed while the state evolves, and they decide which dynamical system we are studying. Usually a small change in a parameter makes a small change in behavior. But sometimes it changes the behavior qualitatively: a stable fixed point becomes unstable, one stable state splits into two, or a cycle appears where there was none. Such a change is called a **bifurcation**, and sequences of bifurcations are one of the main routes into chaos.

The starting state matters just as much as the rule. Two systems obeying the same law behave differently if they start differently: laws limit how things can evolve, and initial conditions select one trajectory among those allowed. In spatial systems, boundary conditions add further constraints. A guitar string's notes depend on its ends being fixed, and a fluid's flow depends on the shape of its container.

No model includes everything. A pendulum model may ignore air resistance, the bending of the rod and thermal noise. A good dynamical model keeps only the variables that dominate the behavior we care about. And since exact solutions are often impossible, the theory mostly asks qualitative questions instead. Is this state stable? Does the system oscillate? Which attractor does it approach? Does its behavior become chaotic? Henri Poincaré started this approach in the 1880s while studying the motion of planets, when he realized that the shape of trajectories could be understood even where the equations could not be solved.

## A Common Language for Change

The same framework appears in mechanics and fluid flow, in population biology, epidemics and gene networks, in the firing of neurons and in economic growth and cycles. The mathematics travels between fields because change has common structures. Feedback is the clearest example. Positive feedback amplifies a change, negative feedback damps it, delayed feedback can produce oscillation, and nonlinear feedback can produce chaos. A thermostat, a predator-prey cycle and a bank run can all be described in this one language.

At its most abstract, a dynamical system is just a state, a rule and repetition: apply the rule, get the next state, apply it again. This links physics with computation and recursion, which later essays will develop, and it explains why so much complexity can come from so little. Whether the repetition stays tame or becomes wild depends largely on one property of the rule: whether effects simply add up in proportion to their causes, or whether they interact. That one property separates linear systems from nonlinear ones, and most of the surprises are on the nonlinear side.
