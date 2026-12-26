---
title: 'Can a Machine Understand Meaning?'
date: 2025-11-21
description: "Theories of meaning based on use, inference, reference, grounding and intentionality each set a different test for machine understanding."
permalink: /nature/163-can-a-machine-understand-meaning/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 163
tags:
   - understanding
   - semantics
   - artificial-intelligence
   - meaning
   - philosophy-of-mind
---

A machine can produce a correct sentence. It can translate, summarise, answer questions and even explain why a joke is funny. Does that mean it understands? The question cannot be answered until we decide what understanding is, and different theories demand very different things. Rather than repeat the arguments from earlier essays, this one asks what each major theory of meaning would count as evidence, and what the evidence from current machines actually looks like.

## Three Levels of Demand

The weakest demand is behavioural. If a system uses concepts appropriately, answers questions, adapts to context and corrects its mistakes, then understanding is shown through competence. This is close to functionalism, the view that mental states are defined by what they do.

A stronger demand says behaviour is not enough: understanding requires internal states that genuinely represent something. The difficulty is to say what makes an internal state semantic rather than merely causal. A thermostat's strip of metal bends with temperature, but few would say it understands warmth.

The strongest demand requires conscious experience. Perhaps understanding "red" requires some subjective grasp of redness. This ties semantics to consciousness, and it makes machine understanding very hard to test, because consciousness is not visible from outside.

Searle's Chinese Room, discussed in [the essay on syntax and meaning](/nature/155-syntax-is-not-meaning/), was designed to show that the behavioural level is insufficient: a person following rules can produce correct Chinese without understanding a word. The two most important replies point in the directions explored below. The **systems reply** says understanding may belong to the whole organisation rather than to one component. The **robot reply** says the symbols need to be connected to perception and action. Each reply turns into a theory of what would be enough.

## Meaning from Use and Relations

One family of theories locates meaning in patterns of use. In 1957 the linguist J. R. Firth wrote that "you shall know a word by the company it keeps." Modern language models are almost a direct implementation of this **distributional** idea: words that appear in similar contexts receive similar internal representations, and the resulting structure captures many semantic relations. Ludwig Wittgenstein's *Philosophical Investigations* (1953) gave the philosophical version, arguing that for many words the meaning is their use in the language. On this view, if a system uses a concept correctly across varied situations, asking for an extra hidden "meaning substance" may be a mistake.

**Inferentialist** theories, associated with Robert Brandom, put the emphasis on reasoning. To understand "bird" is partly to know that birds are animals, that many birds fly, and that penguins are birds that do not. Meaning lies in a network of implications. Language models show a good deal of this competence, although they are uneven: a system may draw a subtle inference correctly and then fail a simple one.

Critics reply that relations among words, however rich, may never connect to the world. Emily Bender and Alexander Koller made the point vividly in 2020 with a thought experiment. Two people stranded on separate islands communicate through an underwater cable. A clever octopus taps the cable and learns to predict their messages so well that it can reply in their place. But when one islander is chased by a bear and asks how to defend herself with a few sticks, the octopus has nothing to draw on, because it has never seen a bear or a stick. Form alone, they argued, cannot give meaning.

## World Models and Grounding

There is some evidence that prediction produces more than word association. In a 2023 study, Kenneth Li and colleagues trained a transformer only on sequences of moves from the board game Othello, with no description of the board. When they probed the network's internal states, they found a representation of the current board position, and when they changed that representation, the model's predicted moves changed to match. Predicting sequences had forced the network to build a model of the situation that produced them. One view of understanding treats it as exactly this kind of compression: finding compact structure that explains many observations, including causes, categories and goals. How far such world models extend in large language models is still being studied.

**Reference-based** theories ask whether symbols reliably connect to real things. Does "Paris" in a machine's internal system refer to Paris? If a system can use the name consistently across maps, descriptions, photographs and practical tasks, the case for reference grows stronger. This is the core of the **symbol grounding problem**, as Stevan Harnad named it in 1990. A grounded concept "cup" would connect to visual shapes, grasping movements and drinking. Multimodal models that learn from images and robots that act in the world are attempts to supply this grounding. Grounding may still not settle everything: a robot that sorts cups correctly might do so without any conscious experience. Understanding may have several layers that can come apart.

## Intentionality and Its Origins

Human mental states are usually described as having **intentionality**: they are about something. A belief is about the weather, a desire is about food. Many philosophers distinguish **original** intentionality, which a mind has in itself, from **derived** intentionality, which is assigned by users, as when ink marks on paper mean something only because readers interpret them. The classic objection to machine understanding is that a computer has only derived meaning, put there by its programmers.

Learned systems complicate this argument. Engineers do not assign the meaning of each internal representation in a modern network; the structure is learned from data, and researchers often have to work hard afterwards to discover what a component represents. That weakens the claim that "the programmer put all the meaning there," although learned origin alone does not prove original intentionality. There is also a social point. Humans learn most of their concepts from their communities rather than inventing them privately. If socially acquired meaning counts for us, a machine cannot be dismissed simply because it learned its concepts from human text. The real question is how it takes part in the practices that give words their use.

Embodied theories add that some concepts, such as heavy, near or pain, may depend on having a body. A system trained only on text would then have incomplete grounding for them. But a machine need not understand exactly as humans do. Thomas Nagel's 1974 essay "What Is It Like to Be a Bat?" argued that a bat's experience of the world through echolocation is inaccessible to us, yet nobody concludes that bats understand nothing. Machine semantics might be genuinely different rather than simply absent.

## How Could We Tell?

No single test is decisive. Useful evidence includes transfer to new situations, causal reasoning, revising a claim after being shown a contradiction, explaining an answer, and connecting words to action. A meaningful representation should also be capable of error in the right way: a system that mistakes a cup for a bowl has made a representational mistake that it can correct, which suggests it is not merely replaying fixed associations. Fluency is weak evidence, since a system can produce smooth falsehoods. But failure is not disproof either. Humans misunderstand all the time, and the question is whether a machine's errors look like ordinary limitations or like the absence of the relevant capacity entirely.

It may help to stop treating understanding as a single threshold. A child understands a word differently from an expert, and a dog can understand a command without understanding grammar. A machine may have partial semantic competence, strong in some dimensions and absent in others. Whether we call that understanding depends on which theory we hold: behavioural competence, use, inference, reference, grounding, intentionality or consciousness each give a different answer. That is the lesson the whole series on language keeps returning to. Symbols get their power from relations, context and systems of interpretation, and machines force us to say precisely which of these relations we think meaning requires, including in our own case.
