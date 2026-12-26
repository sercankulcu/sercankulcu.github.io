---
title: 'Can a System Contain a Model of Itself?'
date: 2025-12-06
description: "Partial self-models are easy and useful, but feedback, computational irreducibility, Turing's halting proof and Gödel's theorem block complete ones."
permalink: /nature/178-can-a-system-contain-a-model-of-itself/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 178
tags:
   - self-model
   - self-reference
   - prediction
   - representation
   - limits
---

A system can model the world. Can it also model itself? A thermostat tracks temperature, a robot tracks its battery level and the positions of its joints, and a brain tracks some of its own beliefs, intentions and bodily states. Once systems become complex enough, self-modeling appears almost everywhere. But a deeper question follows: can a system contain a complete and perfectly accurate model of itself? The short answer is that partial self-models are easy and useful, while complete ones run into obstacles that are practical, causal and, in the end, logical.

## Useful Self-Models Are Partial

A model is useful because it leaves things out. A map that reproduced every stone in the territory would be as large as the territory and no help for finding the way. Self-models work the same way. A robot needs to know its charge, wheel positions and any damage, not a simulation of every transistor. An aircraft needs fuel, speed and orientation, not a quantum description of its own atoms. A system usually represents only the variables it needs for control.

Computers are full of such models. An operating system keeps track of its own memory use, processor load and running processes. Languages that support **reflection** let a program inspect its own classes, functions and data structures and treat parts of itself as objects. A debugger goes further and exposes a program's memory, call stack and variables, but the debugger usually sits outside the program, or at a privileged level, and that extra position makes the description much easier. A program can partly debug itself: it can log its state, detect errors and restart failed components, and autonomous systems depend on this kind of self-diagnosis. Perfect diagnosis is harder, because the diagnostic code is itself part of the system it is checking and can fail along with it.

Living things track themselves too. Homeostatic systems monitor body temperature, blood glucose and hydration. The brain maintains a **body schema**, a working representation of limb position and posture that guides movement; it is not a conscious anatomical diagram but a model used for control. **Interoception**, the sensing of signals from the heart, gut and lungs, adds a model of the body's internal condition. Self-representation therefore begins well below explicit thought, and it can be spread across many mechanisms rather than written down in one place.

## Knowing One's Own Mind

Humans also represent their own mental states. "I know this", "I am unsure" and "I may be wrong" are judgments about cognition itself, which psychologists call **metacognition**. A system that represents not only a conclusion but its confidence in that conclusion is working at a higher level than one that only represents the world.

Such self-knowledge is not transparent. In a famous 1977 review, Richard Nisbett and Timothy Wilson collected experiments in which people confidently explained their own choices with reasons that clearly had not caused them. Some theories suggest that introspection is less like looking inward and more like interpreting oneself, using some of the same mechanisms we use to infer other people's beliefs. Since the system building the model is also the system being modeled, bias is built in.

## When the Model Changes the Target

Prediction raises a further difficulty. Suppose you predict, "I will choose left." You can then choose right on purpose. The prediction has become part of the causal system it was meant to describe. The same structure appears with an imagined perfect predictor: if you are free to do the opposite of what it says, it can fail; if it cannot fail, your freedom to respond is limited.

Social systems show this feedback in practice. In 1948 the sociologist Robert K. Merton described the **self-fulfilling prophecy** with the example of a sound bank that collapses because a rumour of insolvency makes depositors withdraw their money. Today we call a model **performative** when using or publishing it changes what it models. Credit scores, university rankings and economic forecasts all shape the behaviour they are supposed to measure. A self-model is the extreme case, since its target is always reading it.

## The Regress and the Limits of Computation

Could a system contain a perfect physical simulation of itself? If the model must include every detail of the system, and the model is inside the system, then the model must include itself, and that copy must include another copy, without end. A quine avoids this regress for its own source code, which is fixed and can be rebuilt from a short template, but a complete physical state that changes at every moment is a much harder target. Compression might still seem to offer a way out. A compact law plus initial conditions can describe a system much larger than the description, just as a short program can describe a long output. But even when a compact description exists, using it to predict may take as much work as simply letting the system run. Stephen Wolfram called this **computational irreducibility**: for many systems, the fastest way to find out what happens is to let them evolve step by step. The idea is influential, although its exact scope depends on how it is formalized.

Computability theory turns the worry into a proof. In 1936 Alan Turing showed that no general algorithm can decide, for every program and input, whether the program will eventually halt. The argument is itself a piece of self-reference. Assume a decider exists, and build a program that asks the decider about its own behaviour and then does the opposite: if the decider says "halts", it loops forever, and if the decider says "loops", it stops. Fed its own description, this program contradicts whatever the decider answers, so the decider cannot exist. A system powerful enough to run any program therefore has no general method for predicting, by analysis, how every program will behave, its own included.

Logic offers two parallel results, which later pieces will treat in detail. Kurt Gödel showed in 1931 that any consistent formal system that is strong enough for basic arithmetic, and whose axioms can be listed by a mechanical procedure, contains sentences it can neither prove nor refute. His method was to construct, inside arithmetic, a sentence that in effect says "this sentence is not provable in this system". If the system is consistent, the sentence is true but unprovable. Alfred Tarski showed in the 1930s that a sufficiently rich language cannot define its own truth predicate; if it could, it could form the liar sentence "this sentence is not true", which is true exactly when it is false. In both cases a complete description of the system's own truths requires stepping outside to a meta-level.

## A Model Is Not the Self

None of this means self-models are impossible; it means they are always selective. The model of a system is not the system, just as the map is not the territory, and a selective self-model can guide action well without duplicating reality. Some theories of mind go further and suggest that what we call the "self" is itself partly a model the brain builds: a representation of body, agency, goals and continuity that is experienced as the self. That idea will return when the series reaches the mind.

This part of the series began with sentences that refer to themselves and moved through quines, self-reproducing machines, DNA, development and self-assembly. Each time, a system folded information back into its own operation, and here we have seen how far that folding can go. Self-knowledge is possible without omniscience: feedback, computational cost and logical self-reference all stop a system from knowing everything about itself from within. To see why such limits are proofs rather than impressions, we need to look closely at what makes one statement follow from another, which is the subject of logic.
