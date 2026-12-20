---
title: 'Can Machines Be Creative?'
date: 2026-03-30
description: "From Lovelace's objection to Boden's three kinds of creativity, AlphaGo's move 37 and generative models, machine creativity is judged as product and as process."
permalink: /nature/292-can-machines-be-creative/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 292
tags:
   - creativity
   - artificial-intelligence
   - generative-ai
---

A machine paints an image no human has seen before. A program finds a chess strategy that grandmasters had never considered. An algorithm designs an antenna that looks like nothing an engineer would sketch. Are these acts of creativity? The question has been asked since 1843, when Ada Lovelace wrote that the Analytical Engine "has no pretensions whatever to originate anything". Whether she was right depends on what we mean by creative, so that is where the discussion has to start.

## What Creativity Requires

Creativity is not one property but a bundle: novelty, value, surprise, originality and intention. A product can have some of these without the others. Novelty is the easiest. A result is novel if it is not an exact copy of something that already exists, but random noise is also novel, so novelty alone is not enough. Creative outputs are usually valued in some context, as useful, beautiful, explanatory or interesting, which makes creativity partly a matter of evaluation. Many creative acts also surprise us: they break expectations while still making sense. The result is not merely different; it is unexpectedly appropriate.

The philosopher and cognitive scientist Margaret Boden, in *The Creative Mind* (1990), gave a framework that is especially useful for machines. **Combinational creativity** brings familiar ideas together in new ways, as in a fresh metaphor or a fusion of musical genres; machines clearly do this. **Exploratory creativity** searches a structured conceptual space whose rules stay fixed and finds an unusual point within it, as a player does when finding a new strategy in a well-known game. **Transformational creativity** changes the rules of the space itself, as when a new artistic movement redefines what counts as a work of art. A conceptual space is a structured set of possible ideas or artefacts, and an important question is always who defines it.

Boden also separated two scales of novelty. An idea is **P-creative** (psychologically creative) if it is new to the person who has it, even if others thought of it before. It is **H-creative** (historically creative) if it is new to humanity as a whole. A machine that produced H-creative results would be making a genuine creative contribution, at least at the level of the product.

## Search, Evolution and Surprise

If creativity can be described as movement through a space of possibilities, then search is not automatically uncreative. Humans search too; the differences lie in representation, evaluation and intention. Evolutionary algorithms are a striking case, because designers specify only how to judge results, not what the final form should look like. For NASA's Space Technology 5 mission, launched in 2006, researchers used evolutionary computation to design a small antenna with a bent, irregular shape that met the mission's requirements while looking unlike conventional designs. The search found solutions outside ordinary engineering habits.

The best-known example from games is AlphaGo's move 37 in the second game against Lee Sedol in March 2016. The program placed a stone on the fifth line in a position where professionals expected a more conventional move, and commentators first thought it was a mistake. It turned out to be strong, and many described it as creative. It emerged from training and search. The question is whether that origin makes it less creative.

Surprise needs some care, though. When we call an output creative because it surprises us, we are partly reporting our own expectations. A random mutation can surprise without containing any insight. A creative system must also tell interesting novelty from meaningless novelty, and that evaluation may come from humans, from a reward model or from success in an environment. Who does the evaluating matters a great deal. A stronger form of machine creativity would involve a system developing or revising its own criteria, rejecting outputs because of standards it maintains rather than because it was told to. That begins to look like agency. Systems can already be given intrinsic motivation for novelty or information gain, which produces exploratory behaviour, but engineered curiosity is not necessarily felt curiosity.

## Generative Models and the Usual Objections

Generative AI can produce text, images, music and code by learning statistical structure from huge datasets and recombining it. Critics often say it is "only predicting". But prediction can generate complex novelty, and human cognition is also shaped by statistical learning, so the involvement of statistics does not settle anything.

The memorization objection is more serious. If a model merely reproduced training examples, its creativity would be weak. Modern models do generate outputs that do not appear verbatim in their training data, but it is difficult to measure how much of any output is retrieval, how much is recombination and how much reflects real abstraction. The same models depend on cultural material made by others, yet so do human artists, who learn from teachers, traditions and earlier works; no creator starts from nothing. Influence and copying are still different. A creative system transforms what it learns, while exact or near-exact reproduction raises questions of copyright, attribution and fairness that technical novelty does not answer. Imitating an artist's style shows learned structure, but imitation alone is weak evidence of originality.

The strongest objection concerns intention. A human creates with goals, reasons and aesthetic judgement, often driven by desire, curiosity and emotion. A machine has functional goals, such as maximizing a score, satisfying a prompt or optimizing a reward, which are not the same as subjective intentions. If inner experience is part of the definition of creativity, machine creativity becomes impossible by definition. A clearer approach separates two levels of judgement. **Product creativity** asks whether the output is novel and valuable. **Process creativity** asks whether the way it was made was itself creative. Machines can do well on the first while the second remains disputed.

It also helps to remember that mechanism does not cancel achievement. A human poem depends on neurons, memory and linguistic habits, and knowing this does not make the poem uncreative. If discovering a mechanism removed creativity, neuroscience would eventually explain human creativity away, which seems clearly wrong. The same principle may apply to machines. Evolution makes the point from another side: natural selection produced eyes, wings and brains without any foresight. If we call evolution creative, we accept generative novelty without a creator, though we should remember that this is creativity in a metaphorical sense and not the same as artistic agency. Creativity of this kind can emerge from search, recombination and selection, which fits the broader theme of emergence.

## Constraints, Discovery and Shared Authorship

Much creative work happens inside constraints. A composer works within rhythm, harmony and style, and machines are well suited to search under constraints. Exceptional creativity sometimes breaks the rules, which requires knowing which rules are essential and which can be broken, and that is much harder. A truly transformational machine would invent a new game, a new mathematical representation or a new aesthetic grammar, not just a new instance of an old one.

Science adds further demands. A creative scientist notices anomalies, proposes explanations and designs tests, and machines are beginning to take part in all three. AI systems already search for new molecules, materials and proofs. In mathematics, creativity may lie in finding a proof, in inventing a useful lemma or in choosing the right representation, and each level supports a different judgement. When a system proposes a genuinely useful structure that no human had considered, calling the contribution creative is reasonable.

Language models show how uneven this capability is. They produce metaphors, stories and concepts, some banal and some unexpectedly strong. Their output also depends on prompts. If a person asks for "a sonnet about black holes in the style of X", the creativity is shared among the user, the model and the culture that produced its training data. It may be more accurate to describe such work as **co-creative**: the human supplies goals, taste and selection, while the model supplies variation, recombination and speed. Selection is a creative act in its own right; a photographer chooses one frame from hundreds, and an editor keeps one sentence out of many. A paintbrush is a tool, but a system that proposes alternatives on its own blurs the line between tool and collaborator. Responsibility, for now, stays with people: if a generated work causes harm, legal and moral responsibility falls on developers, deployers or users.

Defining creativity as "whatever humans uniquely do" would rule machines out from the start, which tells us nothing. A more useful test asks whether a system can generate novelty, satisfy meaningful constraints, evaluate alternatives, transfer ideas between domains and surprise competent observers. A stronger test adds self-generated goals, self-evaluation and the transformation of concepts. Current systems vary widely on these points. On the first test, machines already produce work that is novel, useful and surprising, so the question about products is becoming easy. The question about agency, whether creativity requires intention, consciousness and values of one's own, is still open, and it may be answered differently depending on which kind of creativity we have in mind.
