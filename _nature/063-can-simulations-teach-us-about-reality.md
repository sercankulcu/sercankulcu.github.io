---
title: 'Can Simulations Teach Us About Reality?'
date: 2025-08-13
description: "Contrasting the Sleipner platform failure with the Pinatubo cooling forecast, the essay explains verification, validation and why a model must risk being wrong."
permalink: /nature/063-can-simulations-teach-us-about-reality/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 63
tags:
   - simulation
   - models
   - computation
   - epistemology
   - scientific-method
---

A computer can produce a hurricane, a galaxy, an epidemic, a folding protein or a whole climate. None of these is the physical thing. The simulated hurricane does not make the machine wet, and the simulated supernova does not destroy the laboratory. Yet simulations do teach us real things about hurricanes and supernovae. My answer to the title question is yes, but conditionally: a simulation earns trust in the same way a witness does, by having been right before in situations where it could have been wrong. Two stories from the early 1990s show the two sides of that answer, one where a simulation failed badly and one where it passed a real test.

## A Failure: The Sleipner Platform

On 23 August 1991 the concrete base of the Sleipner A gas platform, built for the North Sea, sank in Gandsfjord in Norway during a ballasting test. Nobody was hurt, but the structure was destroyed. The investigation traced the failure to a wall in one of the cells of the base. The engineers had analysed the structure with a finite element model, which divides it into small pieces and computes the stresses in each. Because of poorly shaped elements in the mesh, the model underestimated the shear forces in that wall by about 47 percent, and the wall was designed too thin. The physics in the model was right; the way the computer had approximated it was not.

This is a failure of what engineers call **verification**: did the program solve the model's equations correctly? It is checked with conservation laws, comparison with simple cases that have exact solutions, and above all by refining the grid and seeing whether the answer stays the same. If the answer changes when the cells get smaller, the simulation has not converged and its numbers should not be trusted. Sleipner shows that the danger is not abstract. A coarse or badly built grid can give output that looks smooth and plausible, and the only defence is to test the numerical method itself.

## A Success: Mount Pinatubo

The other question is **validation**: does the model represent the real system well enough for the purpose? Here the best evidence is a prediction made before the outcome is known. In June 1991 Mount Pinatubo in the Philippines erupted and threw millions of tonnes of sulphur dioxide into the stratosphere, where it formed a haze of droplets that reflects sunlight. Early in 1992 James Hansen and colleagues at NASA's Goddard Institute for Space Studies used their climate model to forecast the effect: a global cooling of about half a degree Celsius, strongest in 1992 and fading over the following years. Observations then followed that path closely. The model had not been tuned to this event, because the event had not happened yet.

That is why I find Pinatubo more persuasive than many larger results. A model's projection of warming under doubled carbon dioxide follows from its assumptions, and output is not evidence just because millions of calculations produced it. Its credibility has to come from somewhere, and a successful forecast of a sudden, natural disturbance is one of the cleanest sources. In the language of [the essay on maps and territory](/nature/058-the-map-is-not-the-territory/), a simulation is a map in motion; Pinatubo was a case where the moving map was checked against the ground at a moment nobody could have arranged in advance.

## Building Trust Step by Step

Most simulations contain parameters that must be estimated from observations, a process called **calibration**. Calibration makes a model more realistic, but a flexible model with many adjustable parameters can fit past data without capturing the mechanism, much as a curve with enough terms can pass through any set of points. If a model is praised because it reproduces the very data used to tune it, the reasoning is partly circular. The remedy is out-of-sample testing: tune on one dataset and test on another, such as a different region, period or variable. Climate science uses a version called **hindcasting**, starting a model from past conditions and asking it to reproduce what followed. Hindcasts are weaker than true forecasts like Pinatubo, because knowledge of the past can quietly shape how a model was built, but carefully designed ones remain useful.

A single run is rarely enough. Initial conditions are uncertain and some processes are random, so researchers run **ensembles**, repeating the simulation with slightly different starting states or parameter values. Weather services have issued ensemble forecasts since the early 1990s, because the atmosphere is chaotic and the spread of outcomes says how far a forecast can be trusted. Some processes are also smaller than any affordable grid: a climate model cannot follow every cloud droplet, and a cosmological simulation cannot resolve every star. These are represented by simplified **parameterizations**, which are necessary and also a major source of uncertainty. This is one reason climate scientists compare many independently built models, as in the international CMIP projects, rather than choosing a single best one. Where independent models agree on a broad result, the agreement is informative; where they diverge, the spread shows how much is still unknown.

## What Emergence Can and Cannot Show

Simulations can reveal patterns that nobody programmed directly. Craig Reynolds's 1987 "boids" model gave each simulated bird three simple steering rules, keeping apart, matching neighbours' direction and moving toward the group, and realistic flocking emerged. This teaches us that certain large-scale structures can follow from simple interactions. But reproducing a pattern does not prove the mechanism. It shows that the mechanism is **sufficient** under the model's assumptions, not that it is the one operating in nature. Different mechanisms can produce the same visible result: clustering, power laws, oscillations, spots and stripes can each arise in several ways. When several models match the same structure, matching alone cannot pick the true one, and scientists need further observations that discriminate between them.

Visual realism adds a psychological trap. Modern simulations look spectacular, and the image creates confidence. Yet a beautiful animation can use incorrect physics, while a crude line plot can represent a very accurate calculation. The Sleipner model, after all, produced tidy stress diagrams.

## Laboratories for Worlds We Cannot Touch

The greatest strength of simulation is access to experiments we cannot perform. We cannot build another Earth, rerun the Big Bang or let a pandemic spread to see what happens. A simulation lets us ask what would happen if a hurricane took another track or if an intervention began a week earlier, and it lets us do what nature never allows: repeat the same system, change one parameter and run it again. Its limitation is equally clear. The repeated worlds are models, not new universes, and every conclusion remains conditional on the model. A simulated drug cannot establish clinical safety, and a simulated particle cannot establish that the particle exists.

So simulations can teach us about reality, but only through a chain: a justified model, verified code, constrained parameters, validation against observation, quantified uncertainty and, best of all, predictions that later come true. My own rule of thumb is to ask of any simulation result, "When did this model last risk being wrong, and what happened?" A model with a Pinatubo in its history deserves a hearing; a model with only good-looking output does not yet. A simulation is not reality, but neither is a telescope image; both are mediated representations whose reliability rests on tested relationships. And all three modes of inquiry, theory, experiment and computation, also rest on reasoning, which comes in more than one form: sometimes we derive consequences with certainty, sometimes we generalize from examples, and sometimes we infer the best explanation.
