---
title: 'Information Processing'
date: 2026-01-23
description: "Marr's three levels show what information processing claims at each scale, and Landauer's limit on erasing a bit shows that such processing is always physical."
permalink: /nature/226-information-processing/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 226
tags:
   - information-processing
   - computation
   - representation
   - systems
   - computer-science
---

Computers process information. Brains appear to. Cells respond to signals, and organizations turn records into decisions. The phrase **information processing** is used for all of them, often as if it explained something by itself. Two questions are worth asking whenever it appears: what exactly is being processed, and at what level are we describing the process? This essay uses one framework, David Marr's three levels, to answer the second question, and one physical result, Landauer's principle, to show that the answer to the first is never purely abstract.

## Distinctions, States and Interpretation

Information starts with distinctions. A system must be able to tell 0 from 1, signal from no signal, one symbol from another; where nothing can be distinguished, there is nothing to process. A system's state is the configuration that matters for its future behaviour: one of $$q_0,q_1,q_2,\ldots$$ for a finite-state machine, or memory contents, registers and the current instruction for a real computer. Input, whether keystrokes, sensor readings, network packets or chemical concentrations, is matter or energy that the system treats as one of these distinctions.

Some transformations depend only on the current input; $$f(x)=2x$$ always gives the same answer for the same $$x$$. Others depend on history. A login system that locks an account after three failed attempts needs memory, because its next response depends on the past as well as the present input. Memory is what lets earlier distinctions influence later behaviour, and it greatly expands what a system can do. Real systems add feedback, branching and recurrence, so the simple picture of $$Input \rightarrow Transformation \rightarrow Output$$ quickly becomes a network of loops. A thermostat reads the temperature, compares it with a setting and switches the heater, and the heater changes the next reading. Information has entered a causal circle.

None of these states carries a single meaning by itself. The byte `01000001` can be the number 65, the letter A in ASCII, a pixel brightness or part of a machine instruction. A processor manipulates such patterns by their form; meaning belongs to the layers of interpretation around it. A spell checker can flag an invalid word without understanding the sentence, and a parser can analyse grammar without knowing whether the text is true. Claude Shannon's 1948 theory measures information as reduction of uncertainty, in bits, and it deliberately ignores meaning. A random string has high Shannon information and means nothing to anyone. So "information processing" in the technical sense never automatically implies understanding.

## What Processing Does

Much of what information systems do falls into a few kinds of operation. Some operations preserve information against noise: error-correcting codes, such as the Hamming codes introduced in 1950, add structured redundancy so that a receiver can detect and repair flipped bits. Others make the data smaller. Lossless compression removes redundancy but allows exact recovery; lossy compression, as in JPEG images or MP3 audio, throws away what a human is unlikely to notice. Filtering removes unwanted components, such as noise in sensor data or spam in an inbox. Classification turns a rich input into a compact label, an image into "cat". Prediction maps past observations to estimates of future states under some model, and control uses those estimates to act.

Each of these reflects priorities. Compression decides what is worth keeping, filtering decides what counts as noise, and any channel with limited capacity loses detail when more arrives than it can carry. Attention in animals can be partly understood the same way: a nervous system cannot process every signal equally, so some become foreground and the rest are suppressed.

## Marr's Three Levels

If a computer displays a photograph, what is the information processing? At one level there are electrical states, at another bits, then compressed image data, then pixels, and finally a face. Each description is correct, and they answer different questions. The neuroscientist David Marr gave this observation its most influential form in *Vision* (1982), published after his death. He argued that any information-processing system should be understood at three levels.

The **computational level** asks what problem is being solved and why. In vision, for example: given two slightly different images from two eyes, estimate the distance to each point. This level describes the mapping from input to output without saying how it is achieved. The **algorithmic level** asks what representations and procedures carry out the mapping, such as extracting edges, matching features between the two images, or probabilistic inference. This is the level closest to ordinary computer science. The **implementation level** asks how the procedure is physically realized, in silicon or in neurons.

Marr's point was that the levels are complementary, and that confusing them leads to poor explanations. Knowing every neuron in the visual cortex would not by itself tell you what problem those neurons solve, just as a transistor-level trace of a computer would not reveal that it is sorting a list. The same computational problem can have many algorithms, and the same algorithm many implementations. This is why the framework is still used in cognitive science and machine learning.

The levels also show where the phrase "information processing" earns its keep beyond computers. Neurons integrate electrical and chemical inputs and produce outputs, and vision turns retinal signals into representations of edges, motion, colour and objects, so perception is reorganization rather than passive recording. Gene regulatory networks can behave like logic: a gene may be expressed only if signal A is present and signal B is absent. In each case the description is useful when the states and transformations can actually be named at each level, and misleading when it hides metabolism, anatomy, noise or evolutionary history. The same goes for the immune system, organizations and markets, which can be described as gathering and filtering information but are not explained by that description alone.

## Processing Is Physical

Every real information processor is a physical system, and changing, storing and erasing states costs time, space and energy. In 1961 Rolf Landauer, working at IBM, connected this cost to logic. An operation is logically irreversible if its input cannot be recovered from its output; erasing a bit, which sets it to 0 whatever it was before, is the basic example. Landauer argued that erasing a bit that is equally likely to be 0 or 1 must dissipate, on average, at least

$$
kT\ln 2
$$

of energy as heat, where $$k$$ is Boltzmann's constant and $$T$$ the temperature. At room temperature this is about $$3\times10^{-21}$$ joules per bit, far below what today's chips spend, but a true lower bound. The principle also gave what is now the standard answer, though not an undisputed one, to the old puzzle of Maxwell's demon: Charles Bennett argued in 1982 that a demon sorting molecules must eventually erase its records, and that erasure pays the thermodynamic bill. In 2012 a team led by Antoine Bérut measured heat close to the Landauer limit while erasing a bit stored in the position of a single colloidal particle.

Bennett had also shown, in 1973, that computation can in principle be made logically reversible, so that no information is erased and the Landauer cost can be avoided. Reversible computing remains mostly a research field, but it makes the main point clear: the logical design of a computation and its physical cost are linked. Information is not detached from matter.

So information processing is the structured transformation of distinguishable states, often states that represent something, in computers, brains, cells or control systems. Marr's levels tell us what we are claiming when we use the phrase, and Landauer's principle reminds us that every such claim is, at bottom, a claim about physics. The concept explains something only when the information-bearing states, the transformations and their physical basis are made explicit; otherwise it is just a fashionable name for change.
