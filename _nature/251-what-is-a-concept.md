---
title: 'What Is a Concept?'
date: 2026-02-17
description: "Definitions, Wittgenstein's family resemblance, Rosch's prototypes, exemplars and concepts as theories are compared, from Keil's raccoon to word vectors."
permalink: /nature/251-what-is-a-concept/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 251
tags:
   - concepts
   - abstraction
   - representation
   - cognition
---

We only ever meet individual things: this dog, that chair, one particular storm. Yet we think in categories such as dog, chair and storm. A concept is part of what lets many different experiences count as instances of one kind. A Labrador and a poodle look very different, but both are recognized as dogs. To categorize is to treat different things as equivalent for some purpose, and concepts are how the mind organizes that variation. They are also a form of compression: instead of storing millions of encounters as unrelated events, we form general expectations that apply to new cases. Without concepts, general thought would hardly be possible. The difficult question is what a concept actually consists of, and psychology and philosophy have offered four main answers.

## Definitions and Their Failure

The traditional view, going back to Aristotle, treats a concept as a definition: a list of necessary and sufficient conditions. A necessary condition must hold for every member; having three sides is necessary for being a triangle. A sufficient set of conditions guarantees membership; for figures in the Euclidean plane, being closed and having three straight sides is enough. For formal categories like this, the definitional view works well.

For ordinary categories it struggles. What are the necessary and sufficient conditions for being a game, a bird or a chair? In his *Philosophical Investigations* (published in 1953), Ludwig Wittgenstein looked at board games, card games, ball games and children's games and found no single feature they all share. Some involve winning, some do not; some need skill, some only luck. Instead he saw a network of overlapping similarities, which he called family resemblance. Categories, on this view, can have fuzzy structure.

## Prototypes and Exemplars

In the 1970s Eleanor Rosch turned Wittgenstein's observation into experimental psychology. Her prototype theory says that concepts are organized around typical cases. People judge a robin to be a better example of a bird than a penguin, and they verify "a robin is a bird" faster than "an ostrich is a bird." Membership and typicality come apart: a penguin is fully a bird, just not a typical one. The prototype is a kind of representative centre of the category, and it need not be any real object. New items are classified by their similarity to it.

Exemplar theory, developed by Douglas Medin and Marguerite Schaffer in 1978, proposes instead that we store remembered examples and classify a new object by comparing it with them. Knowledge of a concept is then spread over particular experiences rather than summarized in one average. The two theories are not necessarily exclusive. People may rely on prototypes in some domains and on specific exemplars in others, depending on the task.

## Concepts as Theories

A third view holds that concepts are embedded in causal knowledge. In a 1985 paper, Gregory Murphy and Douglas Medin argued that our concept of bird includes beliefs about biology, behaviour and development, so concepts behave like small theories rather than mere clusters of similar features. This is often called the theory-theory.

Frank Keil's experiments with children in the 1980s show why this matters. Told about a raccoon that had been painted black with a white stripe and given a sac of smelly liquid, so that it looked and smelled just like a skunk, older children still insisted it was a raccoon. Appearance alone did not decide the category; beliefs about the animal's underlying nature did. People often assume that categories have hidden essences, so that a tiger with its fur shaved off is still a tiger. This psychological essentialism is often useful. It also misleads when we apply it to categories that have no real essence.

Concepts also differ in what they track. Some, such as chemical elements and, under suitable scientific definitions, biological species, may correspond to objective divisions in nature; philosophers call these natural kinds. Others, such as many legal and social classifications, are shaped by institutions, norms and history. Some boundaries are sharp: an integer either is or is not even. Others have borderline cases. Is a tomato a vegetable? Botanically it is a fruit, but in 1893 the US Supreme Court ruled in *Nix v. Hedden* that it counted as a vegetable for import tariffs. The answer depends on whether the context is botanical, culinary or legal. Concepts also shift with comparison classes: a small elephant is still large next to a dog.

## Concepts in Language, Perception and the Brain

Words express concepts, but words and concepts are not the same. Languages divide conceptual space differently, and one concept may have several words in one language and no exact translation in another. Infants and animals categorize without full language, so language seems to refine and stabilize concepts rather than create them.

Concepts also shape perception. An experienced radiologist sees distinctions in an X-ray that a novice misses. In categorical perception, continuous differences are heard or seen as discrete categories. In the 1950s Alvin Liberman and his colleagues at Haskins Laboratories found that listeners hear a smooth acoustic continuum between syllables such as "ba" and "da" as an abrupt switch from one to the other.

How are concepts implemented? Artificial intelligence offered several structured formats. Semantic networks link concept nodes by relations such as "is-a," "part-of" and "causes." Marvin Minsky's frames (1974) package stereotyped knowledge, so that a restaurant frame has slots for customer, server, menu and bill. Roger Schank and Robert Abelson's scripts (1977) describe typical event sequences, such as entering, ordering, eating and paying, which help us fill in missing details when we hear a story. Schank's earlier conceptual dependency theory tried to represent meaning with a small set of primitive actions, independent of surface wording. These symbolic approaches shaped the field of knowledge representation.

Neuroscience suggests that concepts are distributed across several brain systems. Thinking about a hammer can activate representations of its shape, of the actions it affords and of its use. Hub-and-spoke models, proposed by Karalyn Patterson, Peter Nestor and Timothy Rogers in 2007, describe modality-specific "spokes" for features like shape, sound and action, linked through an integrative hub in the anterior temporal lobes. Evidence comes from semantic dementia, in which damage to these areas erodes conceptual knowledge across all modalities.

Machine learning represents concepts as vectors, with related items close together in a learned space. In the word2vec embeddings published by Tomas Mikolov and colleagues in 2013, the vector for "king" minus "man" plus "woman" landed near "queen." Such spaces capture statistical structure in language, but they do not automatically reproduce human understanding. Machine categories can differ sharply from ours. Adversarial examples, first described in 2013, are images altered by changes too small for a person to notice that still make a classifier choose a completely different label. Machine-learning engineers also speak of concept drift, when the real-world boundaries of a category change and a classifier trained on old data begins to fail.

## What Concepts Do

Science advances partly by inventing concepts such as gene, field, entropy and spacetime, each of which reorganized many observations at once. Sometimes progress means abandoning a category altogether. Phlogiston, the supposed substance released in burning, disappeared after Lavoisier's work on oxygen in the 1770s and 1780s, and heat changed from a fluid-like substance, caloric, into the statistical motion of molecules. A bad concept groups together things that should be kept apart, and deciding which concepts to use is part of acquiring knowledge.

Everyday concepts do similar work. If something is a bird, we expect certain biological properties and behaviours. If an object is food rather than a tool, we act on it differently. Self-concepts such as "I am a scientist" change a person's goals, expectations and how they read social situations. Categories are necessary, but they become stereotypes when a useful statistical summary is applied rigidly to individuals.

Finally, there is the question of what gives a concept meaning at all: its relations to other concepts, sensory experience, action or causal contact with the world. This is the symbol grounding problem again. Whatever the answer, a concept is rarely a strict definition. It may draw on prototypes, remembered exemplars, causal theories and relational structure, all of which treat different things as similar in the ways that matter. Concepts are tools for compressing experience, predicting, inferring and communicating, and how they are realized in neural activity is the subject of the next essay.
