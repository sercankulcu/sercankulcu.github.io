---
title: 'Frames and Conceptual Dependency'
date: 2026-03-19
description: "Minsky's frames, Schank and Abelson's scripts and conceptual dependency primitives like ATRANS tried to capture meaning beyond words, and broke on brittleness."
permalink: /nature/281-frames-and-conceptual-dependency/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 281
tags:
   - frames
   - knowledge-representation
   - artificial-intelligence
   - semantics
---

Early artificial intelligence faced a problem that is still with us: how can a machine represent ordinary meaning? A sentence is not just a string of characters. It describes objects, events, intentions and the roles that people and things play in them. In the 1970s two influential proposals tried to capture this hidden structure: frames, which organise what we expect in a situation, and conceptual dependency, which tries to write down what an event means regardless of the words used to describe it. Both aimed to move from surface language to structured knowledge.

## Frames, Slots and Scripts

[The previous piece](/nature/280-how-machines-represent-knowledge/) introduced frames as part of a wider survey of knowledge representation, together with defaults and exceptions; here the interest is in how they support understanding. Marvin Minsky described the idea in his 1974 memo "A Framework for Representing Knowledge". A **frame** stands for a stereotyped object or situation and contains slots, which are roles, and fillers, which are the values placed in those roles. For the sentence "John bought a car", a commercial-event frame would set the buyer slot to John and the goods slot to the car, while the seller and the price stay open as things the reader expects to exist. Frames can form hierarchies, so a sports car inherits what is already known about cars. Minsky also allowed procedural attachments: a slot could hold instructions for finding a missing value when it was needed, so knowledge was not purely static.

The real value of a frame is that it brings many unstated assumptions with it. The single word "restaurant" calls up tables, menus, ordering, waiting staff and a bill. Once the frame is active, comprehension becomes a kind of prediction: the reader is not surprised when a waiter appears, because a slot was already waiting for one.

Roger Schank and Robert Abelson extended this idea to sequences of events. Their **scripts**, presented in the 1977 book *Scripts, Plans, Goals and Understanding*, describe what usually happens next. The classic restaurant script runs roughly as enter, sit down, order, eat, pay and leave. Given the story "John went to a restaurant. He ordered pasta. He left a tip.", a script-based program can infer the events the story never mentions: John ate the pasta and received a bill. Schank's group built the Script Applier Mechanism, or SAM, to do exactly this kind of filling-in on short newspaper-style stories. It was one of the most ambitious early natural-language systems.

## Conceptual Dependency

Scripts need a way to describe the events inside them, and for this Schank had developed **Conceptual Dependency** (CD) from the late 1960s. Its goal was to represent the meaning of a sentence independently of its wording. "John gave Mary a book" and "Mary received a book from John" have different grammar, but they describe the same transfer, so they should map to the same internal structure.

To achieve this, CD used a small set of primitive acts, around a dozen in the usual version. A few examples show the idea:

- **ATRANS** is the transfer of an abstract relationship such as possession or ownership. "John gave Mary a book" moves ownership of the book from John to Mary.
- **PTRANS** is physical movement from one place to another, as in "John travelled to Paris".
- **MTRANS** is the transfer of mental information, as in "John told Mary the news".
- **INGEST** is taking something into the body, which covers both "eat" and "drink"; **EXPEL** is the opposite.

The point of primitives was semantic normalisation. Many verbs collapse into a few conceptual acts, and each act comes with ready-made inferences. If someone ingests food, the food is now inside them. If ownership is transferred, the system should update who has the object. CD also represented causes, intentions and changes of state, so "John opened the door" becomes an action by John that causes the door to change from closed to open. Because the representation is about events rather than words, it could in principle be shared across languages, with meaning separated from grammar.

Schank's later work moved from fixed scripts to more flexible memory structures. Memory organisation packets let pieces of scripts be shared between situations, and this line of thinking led to case-based reasoning, in which a system solves new problems by recalling similar past episodes.

## Where the Approach Broke

Frames are good at objects, situations and defaults; CD is good at events, actions and semantic relations. Both, however, depended on designers specifying slots, primitives and rules by hand, and everyday knowledge is too large for that to scale. The choice of primitives was also open to question. Why should these eleven or so acts be the fundamental ones, when a legal or medical domain might need quite different distinctions?

The deepest difficulty was brittleness. Real situations are full of variations: a restaurant may be self-service, prepaid or takeaway, and a rigid script handles none of these unless someone has written it in. Symbolic systems often performed impressively inside the structures they expected and failed abruptly outside them. Even a complete description of a situation does not say what changes after an action and what stays the same, which is the frame problem in another form. Common sense turned out to be far more open-ended than hand-coded frames suggested.

## The Ideas That Survived

Modern machine learning usually learns semantic patterns from data instead of encoding them. Word embeddings capture similarity without explicit frames, and large neural language models can infer event roles, likely sequences of events and paraphrase relations from statistical training alone. They may well learn frame-like structure implicitly, but that structure is much harder to inspect than a slot list.

Yet the old ideas did not disappear. Charles Fillmore's **frame semantics** led to FrameNet, a lexical database started at Berkeley in 1997, which describes events together with their roles. Semantic role labelling, a standard task in natural-language processing, asks who did what to whom, with what instrument, which is very close to a CD-style event structure. Knowledge graphs store explicit relations, and many current systems combine a neural model that extracts an event from text with a symbolic layer that reasons over it. Schank's exact primitives are rarely used now, but the problem he posed, mapping varied language onto structured event meaning, remains central.

Both approaches rest on an insight that still holds. Two sentences can differ in their words and mean nearly the same thing, and one word can mean different things depending on which structure it activates: "bank" belongs to one frame in "river bank" and to another in "bank account". Understanding also depends on background knowledge that the text never states. "John dropped the glass. It shattered." is easy only because we know that glass is fragile and that falling ends in an impact. Defaults make this kind of reasoning efficient, but a system must also know when to give them up. Learning that Tweety is a penguin forces us to withdraw the conclusion that Tweety flies.

The history of the field runs from hand-coded frames towards learned representations, and the specific machinery of frames and conceptual dependency now looks dated. Their central claim still stands: a machine that understands language needs structured expectations about what normally belongs in a situation and what an event fundamentally involves, whether a person writes those expectations down or the machine learns them from data.
