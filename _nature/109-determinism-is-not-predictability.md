---
title: 'Determinism Is Not Predictability'
date: 2025-09-28
description: "Laplace's demon, Lyapunov exponents, prediction horizons, a roulette-timing computer and biased coin tosses show that a lawful world need not be foreseeable."
permalink: /nature/109-determinism-is-not-predictability/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 109
tags:
   - determinism
   - chaos
   - dynamical-systems
   - uncertainty
---

If the laws of a system are deterministic, shouldn't its future be predictable? At first the answer seems obvious. If the same state under the same laws always produces the same future, then enough knowledge of the present should let us calculate what comes next. But this intuition fails for many important systems. A deterministic system can be unpredictable in practice, and the reason is not hidden randomness. It is **sensitivity**: the way some systems magnify the small errors that every measurement contains.

## Two Different Properties

Determinism is a property of a model's structure. A deterministic model assigns exactly one future trajectory to each complete initial state; given the state and the laws, the future is fixed within the model. That is a statement about the dynamics, not yet about what anyone can know.

Predictability is about knowledge. It depends on how accurately we know the initial state and the parameters, how fast errors grow, and how much computation we can afford. A system can be fully deterministic and still unpredictable, simply because our knowledge is finite.

The classic picture of determinism comes from Pierre-Simon Laplace. In his 1814 *Philosophical Essay on Probabilities* he imagined an intellect that knew every force in nature and the position of every object at one instant. For such an intellect, he wrote, nothing would be uncertain, and the future, like the past, would be present before its eyes. This imagined being became known as Laplace's demon. Chaos theory does not necessarily refute the demon's determinism. What it undermines is the hope that finite observers, with finite measurements, could ever make use of that determinism very far ahead.

## How Errors Grow

No measurement has infinite precision. Suppose we measure some variable as 1.2345. The true value might be 1.2345001 or 1.2344999. In a stable system this tiny uncertainty stays tiny, or even shrinks: a damped pendulum settles to rest from almost any starting point, so small errors in its initial angle do not matter. Planetary positions can be forecast precisely enough to schedule eclipses centuries ahead. Determinism supports prediction when the dynamics are stable.

In a chaotic system the same uncertainty grows. Two initial states separated by a tiny distance follow trajectories that move apart, roughly exponentially:

$$
\delta(t) \sim \delta(0)e^{\lambda t}
$$

Here $$\delta(0)$$ is the initial error and $$\lambda$$ is the largest **Lyapunov exponent**, named after the Russian mathematician Aleksandr Lyapunov. A positive $$\lambda$$ means that nearby trajectories separate exponentially in at least one direction of state space, and $$1/\lambda$$ gives the typical time for an error to grow by a factor of $$e$$.

The error keeps growing until it becomes as large as the whole range of possible states, at which point the forecast says nothing more than "the system is somewhere on its attractor". If we call that size $$\Delta$$, solving the equation above gives a rough **prediction horizon**:

$$
t_{\text{horizon}} \approx \frac{1}{\lambda}\ln\frac{\Delta}{\delta(0)}
$$

The logarithm is the important part. Making the initial measurement ten times more precise does not give ten times more forecast time; it adds only a fixed amount, $$\ln(10)/\lambda$$. Every extra day of prediction costs another factor in precision. The laws remain deterministic, but our forecasts run into a wall.

Measurement is not the only source of error. Models also leave things out: some friction, a weak interaction, an outside influence. Parameters such as a growth rate or a damping constant are known only approximately. In a stable system these small imperfections cause small drifts. In a sensitive system they are magnified just like errors in the initial state. Chaos amplifies both our measurement uncertainty and the imperfection of our models.

## Weather, Roulette and Coins

Weather is the standard example. To a good approximation, the atmosphere obeys deterministic equations of fluid flow and thermodynamics, but those equations are nonlinear, and small uncertainties in the starting state grow until detailed forecasts lose their value after one to two weeks. The next essays look at this more closely. One point belongs here, though: the limit applies to predicting a particular trajectory, not to all prediction. We may be unable to say whether it will rain in a given city on a given day next year, yet still estimate how much rain that city gets on average, or how that average will change. Chaos limits the forecasting of weather; it does not prevent the statistical prediction of climate.

Games of chance make the same point in a small space. A roulette ball obeys Newtonian mechanics. With its exact initial velocity, the wheel's speed, and the effects of friction and air resistance, its landing pocket could in principle be calculated. Around 1960 the mathematicians Edward Thorp and Claude Shannon built a small wearable computer that timed the ball and the wheel and predicted the likely region of the landing pocket well enough to give a real edge in their tests, which shows that roulette is not random in principle. But tiny uncertainties normally make the outcome impossible to call, so it behaves as random.

A coin toss is similar. Its outcome depends sensitively on the initial spin, the upward speed, the air, and how it lands. Persi Diaconis and his colleagues calculated in 2007 that a tossed and caught coin is slightly more likely to land on the side that started facing up, about 51 percent of the time, and a large experiment published in 2023 found a bias of roughly that size. The physics is deterministic, but it is sensitive enough that the coin works well as a randomizer. Practical randomness can come out of deterministic dynamics.

This means we need to keep two ideas apart. Randomness, in the strict sense, means the model itself contains outcomes that are fixed only by probabilities. Unpredictability means an observer cannot reliably forecast the outcome. A chaotic deterministic system is unpredictable without being random in the first sense.

Quantum mechanics raises a different issue. Its standard formulation assigns probabilities to measurement outcomes, and whether that randomness is fundamental depends partly on which interpretation one accepts. Chaos theory does not explain quantum indeterminacy, and quantum indeterminacy is not what makes weather hard to forecast. They are two different kinds of uncertainty.

## What Remains Predictable

Even perfect initial data would not always make prediction easy. Some systems need so much computation that calculating their future takes about as long as watching it happen. Stephen Wolfram called this computational irreducibility. When it holds, a prediction offers no shortcut, and the only way to find out is to run the system.

Chaotic systems are still far from lawless. Short-term prediction can be excellent, and over the long term much remains predictable: the shape of the attractor, the probability of finding the system in different regions, average behavior and other statistical properties. Individual trajectories become uncertain while the overall statistical structure stays stable. This is why science so often predicts distributions rather than exact events.

One tempting conclusion should be avoided. Some people argue that because human behavior is unpredictable, it must be free. That does not follow. A chaotic double pendulum is unpredictable, but nobody thinks it is free. Unpredictability alone does not create agency, and a later essay on free will returns to this question.

The useful summary is that determinism is a property of the model, while predictability is a property of our relationship to the model. Mixing them up creates false paradoxes, such as the idea that chaos disproves causation, or that a lawful world must be a foreseeable one. Laplace's demon can exist in principle and still be of no help to us, because we can never hand it the infinitely precise numbers it would need. Nature can follow exact rules that no finite observer can exploit for long. What kind of system behaves this way, and how simple equations can produce such irregular trajectories, is the subject of the next essay: chaos.
