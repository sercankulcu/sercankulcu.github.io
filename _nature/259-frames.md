---
title: 'Frames'
date: 2026-02-25
description: "Minsky's frames, scripts, frame semantics, Duncker's candle problem and the frame problem in AI show how expected structure both speeds and limits thought."
permalink: /nature/259-frames/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 259
tags:
   - frames
   - knowledge-representation
   - cognition
   - context
   - artificial-intelligence
---

Context tells us how to interpret a situation. A **frame** goes a step further: it organizes what we expect the situation to contain. When you walk into a restaurant, you do not see random people, random furniture and random actions. You immediately recognize a structured scene with tables, menus, waiters, ordering and paying. The frame supplies what is normally there before you have checked any of it.

## Minsky's idea

In cognitive science and artificial intelligence, a frame is a structured representation of a familiar kind of situation or object. Marvin Minsky introduced the idea in his 1974 paper "A Framework for Representing Knowledge". His argument was that intelligence needs more than a pile of isolated facts. A system might know that restaurants contain tables, that food can be ordered and that bills are paid, but unless these facts are connected into one coherent structure, it will still struggle to understand a simple restaurant scene. Frames provide that structure.

A frame contains named **slots** for expected features, and particular instances fill them. A minimal frame for a person might look like this:

```text
PERSON
name:
age:
occupation:
location:
```

A slot is a role; a **filler** is the value that occupies it in a given case. In a restaurant frame, the customer slot might be filled by Alice and the server slot by Bob. Frames turn scenes into relational structures that a program can work with.

Many slots come with **default values**. A bird, by default, has wings, has feathers and can fly. Defaults are what make frames more flexible than strict definitions: they hold unless something overrides them. Frames can also be arranged in hierarchies, so that a golden retriever inherits properties from dog, which inherits from mammal. **Inheritance** saves a great deal of repetition, but it creates a famous difficulty. Birds normally fly; penguins are birds; penguins do not fly. A knowledge system needs a way to let specific information override inherited defaults.

That requirement exposes a deep difference between classical logic and everyday thought. Classical logic is **monotonic**: adding premises can never invalidate a conclusion already drawn. Everyday reasoning is **nonmonotonic**. We learn that Tweety is a bird and conclude that Tweety probably flies; then we learn that Tweety is a penguin and withdraw the conclusion. Formal systems such as Raymond Reiter's **default logic** (1980) were designed to capture this. Their typical rule says that birds fly unless there is evidence otherwise, which is much closer to how commonsense reasoning actually works.

## Frames, scripts and words

Frames let us predict what was not said. If someone tells you "I went to a restaurant and ordered soup", you assume that there was a menu, that someone brought the soup and that the bill was paid. None of this was mentioned; the frame filled it in. This greatly compresses communication, because speaker and listener rely on the same frame and need not describe every familiar detail.

Roger Schank and Robert Abelson developed a closely related idea in their 1977 book *Scripts, Plans, Goals and Understanding*. Where frames represent structured situations, **scripts** represent typical sequences of events. Their restaurant script runs roughly: enter, sit down, order, eat, pay, leave. A program equipped with such a script could answer the question "Did John eat?" about a story that only said he ordered a hamburger and left a large tip.

Linguistics has its own version in the **frame semantics** of Charles Fillmore. On this view a word evokes a whole conceptual scene. "Buy" brings with it a commercial event with a buyer, a seller, goods and money, even if the sentence mentions only some of them. "Sell" evokes the same event from the seller's side, and "cost" and "pay" highlight yet other participants. Frames explain why different words for one event put different participants in the foreground. Fillmore's group at Berkeley later built FrameNet, a large database that describes English words in terms of the frames they evoke.

Context selects which frame is active. "Pitch" means one thing in baseball, another in music and another in a sales meeting, and once the frame is chosen, interpretation narrows quickly. The same event can also be reframed. A loud argument might be a real conflict, a theatre rehearsal or a negotiation exercise, and changing the frame changes what the event means. In decision psychology, "framing" refers to how equivalent information is presented, as when outcomes are described as gains or losses. That is related to Minsky's frames but not identical; what they share is the idea that representation shapes interpretation.

## Frames in memory, perception and problem solving

Memory uses frame-like knowledge to rebuild what it has partly lost. The closely related term **schema**, used since Frederic Bartlett's work in the 1930s, means a general knowledge structure that guides perception, memory and action; frames are often treated as a more structured, computational version of schemas. As [the essay on memory](/nature/254-memory/) described, Bartlett found that people retold an unfamiliar folk tale in ways that fitted their own cultural schemas. Filling in expected details helps comprehension, but it also means that frames can overwrite detail and produce false memories.

Frames guide perception and attention. When you walk into a classroom, you recognize the teacher's area, the student seats and the board at once, and you do not inspect every object equally. A physician examining a patient notices details a tourist would never see, because expertise provides richer frames. The classic demonstration comes from chess. Adriaan de Groot, and later William Chase and Herbert Simon in 1973, showed chess positions to players for about five seconds. Masters could reconstruct real game positions far more accurately than beginners, but when the pieces were placed at random, their advantage almost disappeared. A novice sees a board full of pieces; an expert sees familiar structures, tactical patterns and weak squares. Knowledge changes perception.

Frames also shape problem solving, sometimes for the worse. A problem can seem hard simply because it is represented in the wrong frame. In Karl Duncker's candle problem, published in German in 1935 and in English in 1945, people are given a candle, a box of drawing pins and matches, and asked to fix the candle to a wall so that it can burn without dripping wax on the table. The solution is to empty the box, pin it to the wall and use it as a platform. Many people fail to see this, because the box is stuck in the frame of "container". When the pins are presented beside an empty box, the problem becomes much easier. This is **functional fixedness**. Creative problem solving often begins by breaking the default frame and asking what else an object could be, or which assumption is being taken for granted.

## Frames are not neutral

Public debate is full of competing frames. The same economic policy can be described as investment, spending, a burden or protection, and each description highlights different values and causal stories. The linguist George Lakoff pointed out that the phrase "tax relief" frames taxation as an affliction from which people need relief, and that anyone who argues against it while using the phrase has already accepted part of the frame. A frame decides what is in the foreground, what is ignored and which roles exist at all, so choosing a frame is already a conceptual act.

Frames make cognition economical, since we reuse structured knowledge instead of reasoning from scratch. The same economy makes us vulnerable to stereotypes, which are simplified frames applied to social groups. Stereotypes provide expectations, but they overgeneralize, ignore individuals and reproduce bias. Efficiency can conflict with fairness.

## The frame problem in AI

Artificial intelligence gave the word "frame" a second, more troubling meaning. In 1969 John McCarthy and Patrick Hayes, working on logical descriptions of actions, identified what they called the **frame problem**. When an agent acts, how does it represent what does not change? If a robot moves a cup, must the system state explicitly that the walls are still the same colour, that the Moon still exists and that every other object is still where it was? Most facts remain unchanged after most actions, and listing all these non-changes is impractical. Humans simply assume persistence. If I move a book, I do not reconsider the rest of the universe.

Daniel Dennett made the problem vivid in his 1984 essay "Cognitive Wheels". A robot learns that its spare battery is in a room with a time bomb. It pulls the wagon carrying the battery out of the room, but the bomb is on the wagon too. A second version is designed to consider the side effects of its actions, and it is still sitting in the room calculating, for instance, that pulling the wagon will not change the colour of the walls, when the bomb goes off. A third version is told to ignore irrelevant implications, and it is so busy listing the thousands of facts it has decided to ignore that it never acts. The hard part is not deduction but knowing what is relevant.

Two related puzzles followed. The **qualification problem**, named by McCarthy, concerns hidden preconditions. Turning a key normally starts a car, unless the battery is flat, the tank is empty, the engine is broken, or, in McCarthy's own example, there is a potato in the exhaust pipe. No one can list every exception. The **ramification problem** concerns indirect consequences: switching on a heater changes the temperature, increases energy use and may change how the thermostat behaves, and representing every consequence is difficult. Together these problems show why general intelligence is hard. Humans carry enormous background knowledge about objects, causes, persistence and social rules, and most of it is implicit.

Modern machine learning rarely uses hand-coded frames, but the problem of organizing background knowledge has not gone away. A language model given the words "boarding pass" activates patterns related to airports, flights and gates. The structure is learned statistically rather than written by hand, and it may be distributed and hard to inspect, but it plays a frame-like role. The old problem survives in a new form.

## Expectation, surprise and revision

Frames are predictive. Once a frame is active, the mind expects what usually comes next, which speeds up perception and understanding. When events violate the frame, they stand out. A waiter lying under a restaurant table draws attention because nothing in the restaurant frame predicts it; surprise is the signal of a model error. Repeated violations can force the frame itself to change, so learning is not only filling slots but sometimes rewriting the structure. At a larger scale, Thomas Kuhn's scientific paradigms, described in *The Structure of Scientific Revolutions* (1962), resemble frames: they tell researchers which entities matter, which questions make sense and what counts as evidence, and conceptual revolutions are a kind of reframing.

We also hold frames about ourselves. A belief such as "I am good at mathematics" shapes expectations, persistence and the way a failure is interpreted, and such self-frames can become self-reinforcing. Frames, in the end, give the mind roles, defaults, expectations and relationships, so that the world rarely has to be understood from scratch. The cost is that thought can stay inside inherited assumptions without noticing them, which is why the ability to step outside a frame matters as much as the ability to use one.
