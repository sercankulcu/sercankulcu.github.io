---
title: 'Context Changes Meaning'
date: 2025-10-30
description: "Examples such as bank, Winograd's trophy sentences, Minsky's frames, irony and programming scope show context narrowing meaning without making it arbitrary."
permalink: /nature/141-context-changes-meaning/
chapter: 8
chapter_title: 'Information and Representation'
order: 141
tags:
   - context
   - meaning
   - pragmatics
   - interpretation
   - language
---

A single word can mean very different things in different situations. "Bank" can be a financial institution or the side of a river, and for a pilot it is also a verb: to bank an aircraft is to tilt it sideways so that it turns. Nothing in the four letters decides between these readings. Context selects among the possibilities. Meaning is not produced by symbols alone; it is constrained and completed by the structure around them.

## From Words to Situations

Ambiguity starts at the level of single words. "Bat" names an animal and a piece of sports equipment, and the sentence settles which: "The bat flew out of the cave" against "He swung the bat." Even when a word has one dictionary sense, its neighbours change it. "Cold water" and "a cold person" use the same adjective inside quite different ideas. Pronouns add another layer. In "Anna told Maria that she won," grammar alone does not tell us who won; we rely on what came before or on what we know about the people.

Beyond the sentence lies the physical situation. "It's open" could refer to a shop, a door or a computer program, and only the shared surroundings complete it. Words such as *I*, *here*, *today* and *that* depend on the situation by their nature, as [the piece on whether meaning exists inside a message](/nature/139-does-meaning-exist-inside-a-message/) discussed under the name deixis. Social relations matter too. "Come here" is a different act when a parent says it to a child, when a police officer says it to a citizen, and when a friend says it as a joke. The words stay the same while their force changes with power and relationship.

Culture and history widen the frame further. A hand gesture that is friendly in one country can be offensive in another, although the movement of the hand is identical. Words also drift over time: "nice" once meant foolish or ignorant in English, and a phrase written centuries ago may carry implications that a modern reader misses entirely. Specialist fields reshape ordinary words as well. "Field" means open land to a farmer, an area of study to an academic, a column in a database to a programmer, and something like the electromagnetic field to a physicist.

## Context in Formal Systems

One might expect formal languages to escape this, but they contain context of their own. In many programming languages the symbol `+` means numerical addition for numbers, concatenation for strings, and whatever a programmer defines for an overloaded type. Variables depend on scope:

```text
x = 5
```

may set one `x` here, while a local `x` inside another function refers to something else entirely. The symbol is identical; its binding context differs. Logic and programming do not remove context, they make it explicit and give precise rules for it.

## Knowledge of the World

Some contextual inference needs knowledge that no grammar provides. Consider: "The trophy did not fit into the suitcase because it was too small." Almost everyone reads "it" as the suitcase. Change one word, "because it was too big," and "it" becomes the trophy. We decide by using what we know about objects and containers. Sentences built around such a switch were first discussed by Terry Winograd around 1970, and in 2011 Hector Levesque proposed them as the Winograd Schema Challenge, a test of whether computer systems use common-sense knowledge rather than surface statistics.

Cognitive scientists describe the background knowledge involved as structured. Marvin Minsky's **frames** (1974) and Roger Schank and Robert Abelson's **scripts** (1977) describe the expectations we bring to familiar situations. A restaurant frame includes a menu, ordering, eating and paying. An airport script runs from check-in through security to boarding and the flight, which is why "boarding has started" makes immediate sense to a traveller. Context in this sense is not a loose cloud of facts but an organised model that words are fitted into.

## Tone, Irony and Images

Spoken language adds prosody: pitch, stress and rhythm. "Really?" can express curiosity, disbelief, annoyance or excitement depending on how it is said. Irony and sarcasm go further and turn the literal meaning around. When rain is pouring and someone says "Beautiful weather," the words are positive and the meaning is not. Irony depends on a gap between the statement and a reality both people know, so it is easily missed when that shared knowledge is absent. This is one reason written messages so often add punctuation or small pictures to signal tone. The polite request hidden in "Do you have salt?" works the same way: the conversational setting turns a question about possession into a request.

Images behave like words here. A red circle may be a traffic sign, a marker on a graph, a company logo or part of a painting. Even scientific data need context. A bare "42" is useless: forty-two degrees, metres or patients? Units, method, conditions and uncertainty turn a number into a measurement, which is why data only become scientifically meaningful through metadata and theory.

## Making and Breaking Meaning

Context can create meaning where there was none. A bell is just a sound until a practice gives it a role: the start of a lesson, someone at the door, a call to a religious service. Context can also destroy meaning. A quotation can be word-for-word accurate and still mislead once it is cut from its setting, so preserving meaning needs more than preserving words.

Modern language models make the role of context very visible. They represent each word using the tokens around it, so "bank" near "river" receives a different internal representation from "bank" near "loan." This contextual representation is a large part of why such systems handle language far better than earlier methods that gave each word a single fixed vector.

## Constrained Inference

None of this means that a message can mean anything. Grammar, convention, physical facts and shared practice all restrict interpretation. Context narrows the possibilities; it does not abolish structure. A useful way to describe understanding is as constrained inference: the message provides evidence, the context supplies background, and the interpreter infers what was meant. This model explains why understanding can succeed, remain ambiguous or go wrong. In information-theoretic terms, context reduces uncertainty about the intended meaning.

Context also works at many levels at once: neighbouring words, the sentence, the conversation, the physical situation, culture, history and specialist knowledge. Meaning is therefore not a fixed substance attached permanently to a symbol. It is stable enough for communication because communities share codes and contexts, but it remains relational, which is how the same word can travel through centuries while its meaning quietly shifts under it.
