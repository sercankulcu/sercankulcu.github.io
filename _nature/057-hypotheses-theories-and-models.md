---
title: 'Hypotheses, Theories, and Models'
date: 2025-08-07
description: "Hypotheses, theories and models are given separate jobs, with plate tectonics and the 1927 SIR epidemic model as worked examples of how the layers fit."
permalink: /nature/057-hypotheses-theories-and-models/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 57
tags:
   - theory
   - models
   - scientific-method
   - explanation
---

Everyday speech uses scientific words loosely. "That's just a theory," someone says, meaning a guess. "I have a hypothesis," says another, meaning a hunch. "The model says..." usually means a computer produced a number. In science these three words name different tools with different jobs. A hypothesis is not a young theory waiting to grow up, a theory is not a guess, and a model is not always a simplified toy. Knowing which is which makes it much easier to see how scientific knowledge is actually built, and why some claims deserve far more confidence than others.

## Hypotheses: Claims That Evidence Can Reach

A **hypothesis** is a proposed claim that evidence can assess. A particular gene affects a trait. A drug lowers blood pressure. Dark matter is made of a specific kind of particle. What these have in common is that each is specific enough to produce expectations: if it is true, certain measurements should come out one way rather than another. A hypothesis has scientific value only to the extent that evidence can bear on it.

Some hypotheses are narrow, such as "this compound inhibits enzyme X." Others are broad, such as "life may exist beneath the ice of Europa." A broad hypothesis usually has to be broken into smaller claims before it can be tested: is there liquid water, is there a chemical energy source, are there molecules that only living things tend to make? Much scientific work consists of turning a vague possibility into measurable consequences.

Statistics adds a special kind, the **null hypothesis**, which states that there is no difference, no association or no effect. Researchers then ask how surprising the observed data would be if the null were true, and reject it if the data would be very surprising. But rejecting the null does not prove the researcher's favourite alternative. It only says the data fit poorly with that particular null, under the assumptions of the test. Many other explanations may still be standing.

## Theories and Laws

A **scientific theory** is a structured explanatory framework that ties together many observations, principles and mechanisms. Evolution by natural selection, general relativity, quantum theory, the germ theory of disease and plate tectonics are examples. A mature theory contains many hypotheses, models, laws and background assumptions, and it explains why a large number of separate facts fit together. This is why "just a theory" is a category error. In science a well-supported theory is among the strongest knowledge we have. The word describes explanatory structure, not a lack of evidence.

History shows how a claim can grow into a theory. In 1912 Alfred Wegener proposed that the continents had drifted apart. Most geologists rejected the idea, partly because he could not name a force strong enough to move continents. In the 1950s and 1960s, surveys of the ocean floor found stripes of rock with alternating magnetic direction running parallel to mid-ocean ridges. In 1963 Fred Vine and Drummond Matthews explained them as new crust forming at the ridges and recording reversals of Earth's magnetic field. Seafloor spreading, earthquake patterns and the fit of the continents then came together into plate tectonics, a theory that explains mountains, volcanoes, ocean trenches and the distribution of fossils at once.

School textbooks often draw a ladder: hypothesis, then theory, then law, as if ideas graduate through stages. That picture is wrong, because laws and theories do different work. A law usually describes a regular pattern; a theory explains it. Kepler's laws, published in 1609 and 1619, described how planets move in ellipses and how their periods relate to their distances. Newton's theory of gravitation in 1687 explained why they move that way, and Kepler's laws did not "become" Newton's theory. In the same way, Newton's law of gravitation did not turn into general relativity, which explains gravity through the curvature of spacetime and reproduces Newton's results when speeds are low and gravity is weak.

## Models: One Example Taken Apart

A **model** is a representation of a system, built for a purpose. It can be a scale bridge in a wind tunnel, an equation, a computer simulation or a diagram of an atom. Rather than list the kinds, it is more useful to take one model apart and see what it is made of. A good choice is the model of epidemics that William Kermack and Anderson McKendrick published in 1927, in its simplest form still the starting point of almost every course on the subject.

Their idea was to divide a population of size $$N$$ into three groups: susceptible people $$S$$, infected people $$I$$ and recovered people $$R$$. Infection happens when susceptible and infected people meet, and infected people recover at a steady rate:

$$\frac{dS}{dt} = -\beta \frac{S I}{N}, \qquad \frac{dI}{dt} = \beta \frac{S I}{N} - \gamma I, \qquad \frac{dR}{dt} = \gamma I$$

This small system already contains every ingredient a model has. It is **mechanistic**: each term stands for a causal step, contact followed by infection, then recovery. That is what makes it useful for decisions, because if distancing lowers the contact rate, the model says how the curve should change. It has **parameters**, the transmission rate $$\beta$$ and the recovery rate $$\gamma$$, whose ratio $$R_0 = \beta / \gamma$$ is the famous basic reproduction number, the number of people one case infects when everyone else is susceptible. The epidemic grows only while $$R_0 S / N$$ is above 1, so it peaks and turns down once enough people have been infected. Some parameters can be measured directly (how long people stay infectious), others must be estimated by fitting data. It needs **initial conditions**, the number infected at the start, and an early undercount carries straight through to the forecast. And it rests on **assumptions** that are easy to forget: everyone mixes with everyone else equally, immunity is permanent, and the population is closed. None of these is true of a real city.

That last point, the gap between [map and territory](/nature/058-the-map-is-not-the-territory/), is the price of usefulness. A model that included every person's daily movements would be impossible to calibrate and impossible to understand. The SIR model is useful precisely because it leaves almost everything out, so that one structural fact, the threshold at $$R_0 = 1$$, becomes visible. Physics works the same way: the ideal gas model treats molecules as points that hardly interact, and no real gas obeys it exactly, yet it predicts pressure and temperature well in ordinary conditions. Sometimes a model is made deliberately unrealistic, a toy model of two particles instead of a thousand, because understanding often requires subtraction. An idealization becomes dangerous only when someone forgets which assumptions were idealized away and reads its output as a forecast for a specific town.

The same epidemic can be modelled differently. A **phenomenological** model would simply fit a curve to the case counts without claiming to know why they rise; such fits are often useful for short-term forecasts even when the mechanism is unclear. A **computational** agent-based model would simulate individual people, households and schools, adding detail at the cost of many more uncertain inputs. Which is better depends on the question. Because flexible models can fit almost anything, scientists compare families of models rather than trusting one. A model with too many adjustable parameters can reproduce random noise in the data it was built on, which is **overfitting**; a model that is too simple misses real structure, which is **underfitting**. Prediction on data the model has not seen is one of the best tests of whether extra complexity was justified.

The vocabulary is not perfectly tidy. The **Standard Model** of particle physics is called a model, yet it is a deep quantum field theory. **ΛCDM**, the standard cosmological model, combines general relativity, cold dark matter, a cosmological constant and measured parameters, and it is extremely successful although the nature of dark matter and dark energy is unknown. Scientific words grew historically, and a successful model need not be a final theory.

## How the Three Fit Together

The three ideas form layers. A theory gives broad explanatory structure, a model represents a specific system under stated assumptions, and a hypothesis makes a testable claim. In the epidemic example, the theory is germ theory: infectious diseases spread because microorganisms pass from one host to another. The model is the SIR system with its parameters and assumptions. A hypothesis might be that a new pathogen has an $$R_0$$ above 2, or that closing schools lowers $$\beta$$ by a measurable amount. These layers interact, but they are not interchangeable, and confusing them causes real trouble. When a model's forecast fails, the theory is usually not in danger; more often a parameter or an assumption was wrong.

The reverse also happens: one model can be compatible with several deeper explanations, as when the same curve of cases could come from different patterns of contact. Good evidence must test what distinguishes the explanations, not just whether a model fits. Nor does a successful model have to be literally true in every part; scientific realism asks which parts are convenience and which match genuine features of nature. My own view is that this layering is the most useful thing to teach about science to a non-scientist. Much public distrust comes from treating a failed model forecast as if it refuted a theory, or treating a single hypothesis as if it carried the weight of a theory. Asking "which layer is this claim on?" removes a great deal of that confusion. All three kinds of idea eventually have to meet reality, and the most direct way to arrange that meeting is to change one factor, hold the others fixed and see what happens, which is the logic of experiment and [the subject of a later essay](/nature/059-experiment/).
