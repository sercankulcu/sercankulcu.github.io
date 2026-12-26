---
title: 'Special Relativity'
date: 2025-07-10
description: "Built from two postulates, special relativity is explained through the twin paradox, muon and clock tests, velocity addition and light cones."
permalink: /nature/029-special-relativity/
chapter: 3
chapter_title: 'Cosmos and Origins'
order: 29
tags:
   - relativity
   - einstein
   - spacetime
   - time
   - physics
---

Special relativity begins with a simple conflict. The laws of mechanics suggest that velocities should add in the ordinary way, while electromagnetism predicts a fixed speed for light, and experiments support the constancy of that speed. Something had to give, and Einstein's answer was radical: space and time are not absolute. [The previous essay](/nature/028-from-newtons-universe-to-einsteins-spacetime/) told how that answer emerged, from Maxwell's equations through the failed search for the ether to Einstein's paper of 1905. This one takes the theory itself as the subject and asks what it says, how we know it is true, and what it forbids.

## Two Postulates and Their Price

The whole theory can be built from two postulates. The first is the **principle of relativity**: the laws of physics take the same form in every inertial frame, so no observer moving at constant velocity can perform a local experiment that reveals a state of absolute rest. The second is the **constancy of the speed of light**: every inertial observer measures the same speed of light in vacuum, $$c$$, whatever the motion of the source or the observer.

Suppose a flashlight is switched on inside a fast spacecraft. Classical intuition says that an observer outside should measure the light's speed as the spacecraft's speed plus $$c$$. Special relativity says no: both observers measure exactly $$c$$. For that to be possible, their measurements of space and time must differ, and the way they differ is fixed precisely by the Lorentz transformations. The deepest consequence is the **relativity of simultaneity**. In Einstein's own example, lightning strikes both ends of a moving train; an observer beside the track finds that the two strikes happened at the same time, while an observer on the train, moving towards one flash and away from the other but required to measure the same light speed for both, finds that they did not. If simultaneity is relative, there is no universal time.

Everyday language assumes one cosmic present, so that the question "what is happening right now on a distant planet?" must have an answer. Special relativity shows that it often does not. For events that are far enough apart in space and close enough in time that no light signal could connect them, different inertial observers can even disagree about which came first. This never produces causal contradictions, because events that could be connected by a signal keep their order for everyone. Relativity gives up a universal "now" while protecting causality.

The best-known effects follow from the same structure. A clock moving relative to an observer is measured to tick more slowly, by the Lorentz factor

$$\gamma = \frac{1}{\sqrt{1-v^2/c^2}},$$

which is almost exactly 1 at everyday speeds and grows without limit as $$v$$ approaches $$c$$. Each of two observers in relative motion describes the other's clock as running slow, which sounds paradoxical only if we assume absolute time. An object moving relative to an observer is likewise measured to be shorter along its direction of motion,

$$L = \frac{L_0}{\gamma},$$

where $$L_0$$ is its length in its own rest frame. This is not mechanical squeezing. Measuring a length means recording the positions of both ends at the same moment, and observers in relative motion disagree about which moments are "the same".

## Proper Time and the Twins

Relativity does not say that "time slows down" in some single universal sense. It says that a clock carried along a particular path through spacetime measures its own **proper time**, and different paths between the same two events can contain different amounts of it. The clearest way to see this is the twin paradox.

One twin stays on Earth. The other flies to a star 4 light-years away at 80 percent of the speed of light, turns around, and comes back at the same speed. For the Earth twin, each leg takes 5 years, so the traveller returns after 10 years. For this speed $$\gamma = \frac{5}{3}$$, so the traveller's clock records only 6 years. The travelling twin comes home four years younger than the one who stayed.

Why is this not symmetric, since each twin sees the other moving? Because their paths through spacetime are not equivalent. The Earth twin stays in one inertial frame throughout, while the traveller changes frames at the turnaround. Their **worldlines**, the paths they trace through spacetime, have different shapes, and the proper time along them differs. The same numbers come out of the quantity that all observers agree on, the **spacetime interval**. In one space dimension, and with a common sign convention,

$$\Delta s^2 = c^2\Delta t^2 - \Delta x^2.$$

For the outward leg, measured from Earth, $$\Delta t = 5$$ years and $$\Delta x = 4$$ light-years, so $$\Delta s^2 = 25 - 16 = 9$$ in units of light-years squared, and the proper time on that leg is 3 years. Two legs give 6 years, exactly as before. Different observers disagree about time and distance separately, but they agree on this combination, and that invariant structure is what replaces separate absolute space and absolute time. The so-called paradox disappears once the geometry is treated correctly.

These effects are measured, not merely calculated. Muons produced by cosmic rays in the upper atmosphere live only about 2.2 microseconds at rest, yet they reach the ground in large numbers because their clocks run slow in our frame. In 1977 an experiment at CERN stored muons in a ring at about 99.94 percent of the speed of light, where $$\gamma$$ is about 29, and found that they lived about 29 times longer than muons at rest, in agreement with the formula to about one part in a thousand. In October 1971 Joseph Hafele and Richard Keating flew four caesium atomic clocks around the world on ordinary airliners, once eastward and once westward. Compared with clocks left at the US Naval Observatory, the eastbound clocks lost about 59 nanoseconds and the westbound ones gained about 273, close to the predictions once both the speed effect and the gravitational effect of altitude were included. Today the GPS satellites, moving at almost 4 kilometres per second, would fall behind ground clocks by about 7 microseconds a day from their speed alone. A larger, opposite correction comes from gravity and belongs to [general relativity](/nature/030-general-relativity-gravity-as-geometry/). Relativity is built into functioning technology.

## Speed, Energy and the Limits of Motion

Relativity also changes how velocities combine. If a spacecraft moves at speed $$v$$ relative to us and fires a probe forward at speed $$u$$ relative to itself, we do not measure $$u + v$$ but

$$w = \frac{u + v}{1 + uv/c^2}.$$

At everyday speeds the denominator is practically 1 and the old rule returns. At high speeds it matters: a probe fired at half the speed of light from a ship already moving at half the speed of light travels at $$0.8c$$, not $$c$$. And if $$u = c$$, the formula gives $$w = c$$ whatever $$v$$ is, which is the second postulate expressed as arithmetic. No chain of observers each moving fast relative to the last ever sees a massive object exceed $$c$$.

Energy tells the same story from another side. As a massive object approaches $$c$$, the energy needed to accelerate it further grows without bound, so no finite amount of energy can bring it to light speed. Massless particles such as photons, by contrast, always travel at $$c$$ in vacuum. The speed of light is therefore not really a property of light; it is a fundamental speed built into the causal structure of spacetime, and light happens to be one thing that travels at it.

The relation among energy $$E$$, momentum $$p$$ and mass $$m$$ also changes. A central equation is

$$E^2 = p^2c^2 + m^2c^4.$$

For an object at rest, $$p = 0$$, and this gives

$$E = mc^2.$$

For a massless particle such as a photon, $$m = 0$$, and the relation becomes

$$E = pc.$$

One equation covers both massive and massless cases. Older popular books often say that an object's mass increases as it moves faster. Modern treatments usually keep the **rest mass**, or invariant mass, fixed and describe the growth of energy and momentum instead. That is cleaner: an electron in a particle accelerator does not become a heavier kind of particle, it simply carries more energy and momentum. What $$E = mc^2$$ means for the nature of matter is taken up in [a later essay on matter and energy](/nature/031-matter-and-energy-what-is-the-universe-made-of/).

The interval also sorts every pair of events into one of three types. If $$\Delta s^2$$ is positive, the separation is **timelike**: a slower-than-light signal could travel from one event to the other, and one may cause the other. If it is zero, the separation is **lightlike**: only a light signal could connect them. If it is negative, the separation is **spacelike**: no signal at or below light speed can link them, and these are the pairs whose time order observers can dispute. Because the interval is invariant, this classification is the same for everyone. Around every event the lightlike directions form a **light cone**; the events inside its future half are the ones the event can influence, those inside its past half are the ones that could have influenced it, and everything outside is causally out of reach.

This is why faster-than-light signalling is such a serious problem. If a controllable signal could cross a spacelike gap, then in some inertial frames the effect would arrive before the cause, and a reply sent back the same way could arrive before the original message was sent. Speculative ideas such as tachyons, wormholes or exotic spacetime geometries all have to face this constraint. Physicists take it seriously enough that when the OPERA experiment reported in 2011 that neutrinos from CERN had reached Italy about 60 nanoseconds early, few believed it; in 2012 the result was traced to a faulty fibre-optic connection in the timing system.

None of this means that "everything is relative". The slogan gets the theory backwards. Relativity identifies which quantities depend on the observer, such as time intervals, lengths and simultaneity, and which do not, such as the speed of light, rest mass, the spacetime interval and the causal order of timelike events. Observers do not get to choose reality; their measurements must transform into one another by exact rules, and objectivity survives not through universal coordinates but through universal relations. The word **special** means limited, not unimportant: the theory applies to inertial frames in flat spacetime and leaves gravity out. That gap was serious, because special relativity forbids instantaneous influences while Newton's gravity acted instantly across any distance. Einstein's way out began with a simple observation, that a person falling freely does not feel their own weight, and it led him to the idea that gravity is not a force at all but the geometry of spacetime. Even then special relativity was not discarded: in any small enough freely falling region, general relativity reduces to it.
