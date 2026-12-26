---
title: 'Analogy and Machine Reasoning'
date: 2026-03-29
description: "Gentner's structure-mapping theory, Duncker's radiation problem, case-based reasoning and Copycat show analogy as mapping relations rather than surfaces."
permalink: /nature/291-analogy-and-machine-reasoning/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 291
tags:
   - reasoning
   - abstraction
   - cognition
   - artificial-intelligence
---

A child learns that water flows through pipes. Later, a teacher explains electricity as if current flows through a circuit, with voltage playing the role of water pressure and resistance the role of a narrow pipe. The two domains have almost nothing physical in common, yet their relational structure is similar, and that similarity lets the child carry understanding from one to the other. This is **analogy**, and it is one of the main ways a mind reuses what it already knows.

## Structure, Not Surface

Two things can look alike without being deeply alike. A whale and a submarine share a streamlined shape, but that is surface similarity. A strong analogy preserves relations instead. The classic historical example is the comparison between the solar system and the atom: planets orbit the sun, and in Ernest Rutherford's model of 1911 and Niels Bohr's of 1913, electrons were pictured orbiting a nucleus. What matters is not that planets resemble electrons, but that the relation "smaller body orbits a central massive one" appears in both.

Every analogy has a source domain, which we know well, and a target domain, which we want to understand. Knowledge from the source is mapped onto the target, and that mapping supports inference. No analogy is perfect, though. Electric current is not literally water, and quantum mechanics later showed that electrons are not tiny planets at all. The useful questions are always which relations carry over and which do not. A good analogy preserves the causally or logically important structure; a bad one rests on superficial resemblance. Using analogy well means knowing where to stop.

Dedre Gentner made this idea precise in her **structure-mapping theory** of 1983. She argued that analogy is a mapping of relations, not of object attributes, and that higher-order relations, such as one relation causing another, matter most. Her **systematicity principle** states that people prefer analogies in which a connected system of relations maps across, rather than a collection of isolated matches. A coherent network of relations transfers better than scattered resemblances.

Repeated analogies can also produce abstraction. Water flow, traffic flow and data flow share concepts such as bottleneck, throughput and capacity. After noticing the pattern several times, we stop thinking only about examples and start thinking about the general structure. This process, sometimes called schema induction, is one route to forming new concepts.

## Retrieval, Mapping and Inference

Using an analogy involves several steps, and each can fail. The first is retrieval: the mind must find a relevant source. Karl Duncker's radiation problem, published in German in 1935 and in English in 1945, shows how hard this is. A doctor must destroy a tumour with rays that would damage healthy tissue at full strength. The solution is to send several weak rays from different directions so that they meet only at the tumour. In 1980 Mary Gick and Keith Holyoak gave people a structurally identical story first, about a general who splits his army into small groups to converge on a fortress. Many more people solved the radiation problem after reading the story, but mostly when they were told to use it; on their own, few noticed the connection. Surface cues dominate retrieval, and deep structural similarity is easily missed. The same problem faces machines.

The second step is mapping. Once a source is found, the system must decide which source element corresponds to which target element, and there may be very many possible alignments. Objects can match by attributes, by relations or by roles. Most analogy models favour one-to-one correspondences, so that one source entity maps to one target entity, and they require relational consistency: if "A causes B" maps to "X causes Y", then A should map to X everywhere it appears. Global coherence is what makes a mapping trustworthy.

The third step is inference, and it is the productive one. Once a mapping exists, knowledge in the source that has no counterpart yet in the target suggests new hypotheses about the target. If heat flows from hot to cold, perhaps some abstract quantity in another system also moves down a gradient. Such a guess can inspire formal modelling, but it is still only a guess. An analogical inference should be treated as a hypothesis, not as a deduction, and evidence must test whether the transferred structure is real. Ignoring this produces the **false analogy** fallacy: A resembles B in one way, therefore it must resemble B in some unrelated way. Similarity is not proof.

## Analogy in Science, Law and Language

Scientific history is full of productive analogies: fluid models of electricity, wave models of light, the idea of a genetic "code". Analogies generated these theories; experiments decided which of them survived. Mathematicians work in a similar way, carrying a theorem from one setting to suggest an analogue in another, and category theory formalizes some kinds of structural correspondence at a very high level of abstraction. Because analogy can join previously separate domains, it is also a source of creativity.

Professional reasoning often relies on analogy too. In law, a new case is compared with precedents, and the argument turns on which similarities matter. Clinicians recognize that a patient resembles an earlier pattern, which can guide diagnosis but can also mislead when the resemblance is superficial. AI turned this practice into **case-based reasoning**, in which a system retrieves a similar past case and adapts its solution. Agnar Aamodt and Enric Plaza described its standard cycle in 1994 as retrieve, reuse, revise and retain, so that experience becomes a growing library of strategies.

Language carries analogy as metaphor. When we say "time is money", we map spending, saving and wasting from economics onto time. George Lakoff and Mark Johnson argued in *Metaphors We Live By* (1980) that such mappings shape ordinary thought, not only poetry. A machine can generate metaphors statistically, but whether it understands the transferred structure shows in whether it can use the mapping reliably, not just produce it.

## Analogy in Machines

AI researchers have tried to capture analogy in several ways. The **Structure-Mapping Engine** (SME), built by Brian Falkenhainer, Kenneth Forbus and Gentner in the 1980s, implements structure-mapping theory directly: it searches for consistent relational correspondences between symbolic descriptions of two domains.

Douglas Hofstadter and Melanie Mitchell took a different path with **Copycat**, developed in the late 1980s and early 1990s. Copycat works in a microworld of letter strings. Given "abc → abd", what should "ijk" become? The obvious answer is "ijl", but harder versions, such as "xyz", force the system to rethink: with no letter after z, it may decide to see "xyz" from the other end and answer "wyz". Copycat modelled this flexible perception and conceptual slippage, where a concept like "successor" can shift into "predecessor" under pressure from context. It presented analogy as fluid perception rather than fixed matching, which is exactly what makes it hard to formalize.

Modern machine learning represents items as vectors, and some analogies appear as geometric relations among them. The word-vector example "king − man + woman ≈ queen" became famous, although such arithmetic works less reliably than the headlines suggested. Knowledge-graph embeddings also encode relations as transformations in vector space, which supports predicting missing links. Transformers are good at comparing patterns across a sequence, and large language models can infer a pattern from examples in a prompt: A maps to B, so C should map to D. This looks like analogy, but machines share our weakness for surface cues, and a model may match words rather than relations. Robust analogy requires invariance to superficial changes.

Benchmarks try to probe this. Raven's Progressive Matrices, created in 1938, test the inference of visual patterns and relations. Bongard problems, from Mikhail Bongard's 1967 book, ask the solver to find the rule that separates two groups of six pictures. The Abstraction and Reasoning Corpus (ARC), introduced by François Chollet in 2019, tests generalization from a few examples of abstract grid transformations and stresses compositionality and analogy-like transfer. AI systems have improved substantially on such tasks, but success depends heavily on representation and training data, and high scores do not by themselves show general analogical reasoning.

Analogy is hard because a system must decide what objects exist, which relations matter, which source is relevant and what can transfer, and every one of those decisions depends on representation. The strongest analogies usually preserve causal structure, so a system that models causes can transfer more reliably than one that tracks correlations. Machine transfer learning shares the broad goal of reusing knowledge, but it usually works through shared parameters rather than explicit relational mapping. Seen this way, analogy is a form of compression: one well-understood model explains another domain without learning it from scratch. It connects memory, abstraction, creativity and reasoning, and for machines it exposes a central requirement of general intelligence, the ability to recognize relations that stay the same when the surface details change.
