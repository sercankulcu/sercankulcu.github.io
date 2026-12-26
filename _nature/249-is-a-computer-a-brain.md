---
title: 'Is a Computer a Brain?'
date: 2026-02-15
description: "Comparing machines and brains on learning, memory, Moravec's paradox and the unfinished worm emulation, the essay argues homeostasis is the deepest divide."
permalink: /nature/249-is-a-computer-a-brain/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 249
tags:
   - computers
   - neuroscience
   - artificial-intelligence
   - cognition
   - functionalism
---

If the brain can be described as a kind of computer, we might try to reverse the statement and ask whether a computer is a kind of brain. The answer is not automatic. Similarity in computation does not erase differences in architecture, learning, embodiment and biology. My view is that the reverse analogy fails, but not where people usually expect. The gap in raw computation is closing quickly. The gap that remains widest is the one between a machine that runs a task and an organism that has to keep itself alive. The useful way to see this is to compare the two systems along several separate dimensions rather than hope for one yes-or-no answer.

## Function Versus Substrate

In the literal anatomical sense a brain is an organ that evolved in animals, and a silicon machine is not one. The interesting question is whether a computer can perform the functions we associate with brains: perception, memory, learning, planning, language. For many limited versions of these functions the answer is already yes. A system does not need to share biological material to share a function. An airplane flies without feathers.

Functionalism turns this observation into a theory of mind: mental states depend on causal organization rather than on the material that realizes them. John Searle's biological naturalism takes the opposite line. For Searle, consciousness is caused by specific biological processes, and computation alone may not be enough. A simulation of digestion does not digest, and a simulated hurricane produces no wind. Yet some properties survive simulation perfectly well: a simulated calculator really does calculate. The real dispute is which kind of property a mind is, and engineering can make progress without settling it.

## Learning, Memory and Speed

Modern AI relies on artificial neural networks, which were inspired by neurons but resemble them only abstractly. Learning shows both the resemblance and the gap. Deep networks are usually trained by backpropagation, which computes error gradients and passes them backwards through the layers. Whether the brain uses anything equivalent is debated, because there is no obvious backward channel in cortex for carrying precise error signals to each synapse.

A clear difference shows up in what happens after learning. In 1989 Michael McCloskey and Neal Cohen trained a small network to add ones (1+1, 1+2 and so on) and then trained it on twos. The network quickly lost the ones. They called this catastrophic interference, now usually called catastrophic forgetting, and it is still a practical problem. A child who learns to add twos does not forget how to add ones. Brains seem to protect old knowledge while adding new knowledge, perhaps partly by replaying memories during sleep, while most artificial systems are trained in a separate phase and then frozen.

Memory differs in kind as well. Computer memory is exact and addressable: the same address returns the same bits every time. Brain memory is reconstructive and associative, so recall rebuilds an event from pieces and is shaped by context and later knowledge. The computer wins on accuracy and the brain wins on flexibility. Speed shows a similar trade. Electronic gates switch millions of times faster than neurons fire, yet the brain makes up for slow parts with massive parallelism. Raw component speed does not determine intelligence. The hardware side of this story, including neuromorphic chips and the von Neumann bottleneck, was covered in [the essay on whether brains are hardware](/nature/247-are-brains-hardware/).

## Bodies, Drives and Self-Maintenance

Brains evolved to control bodies, and here the comparison becomes most uneven. In 1988 the roboticist Hans Moravec noted that it is comparatively easy to make computers perform at adult level on intelligence tests or checkers, and very hard to give them the perception and mobility of a one-year-old. This observation, now called Moravec's paradox, still holds in part. A chess engine beats every human, but a robot that folds laundry reliably in any home is still a research goal. The skills that evolution spent hundreds of millions of years refining are the ones that feel effortless to us, and they are the hardest to engineer.

Behind the body lies something deeper. An animal lives inside an organism that must regulate its own energy, temperature and damage, and its drives (hunger, pain, fear, attachment) come from that need. A computer pursues objectives that designers set, and if it runs out of power nothing matters to it. It does not try to stay switched on. This is why I think homeostasis, not computation, is the strongest dividing line. A brain is first of all an organ for keeping a body in working order, and its thinking grew out of that job. A computer has no such job unless we give it one, and even then the goal belongs to us. Agency in a minimal sense, selecting actions toward goals, is easy to build. Agency that comes from the system's own stake in its survival is not something any current machine has.

## Copying a Brain

The strongest version of the reverse analogy is whole-brain emulation: copy neural organization in enough detail and the copy should behave like the original. A worked example shows how hard this is. The nematode worm *C. elegans* has only 302 neurons, and its wiring diagram was published by John White, Sydney Brenner and colleagues in 1986. Four decades later, projects such as OpenWorm have still not produced a simulation that reproduces the living worm's full behaviour. The wiring was known; what was missing was everything the wiring diagram leaves out, such as synapse strengths, neuromodulators, gap junctions and the way neurons change their behaviour over time. In 2024 the FlyWire consortium published a full connectome of the adult fruit fly brain, about 139,000 neurons. This was a major achievement, but again it maps connections, not dynamics.

This is the granularity problem in practice. We do not know which level must be copied: spikes, synapses, molecular states, glial cells or the body. If a 302-neuron worm cannot yet be emulated from its map, claims about uploading a human brain of about 86 billion neurons are far ahead of the evidence.

Behaviour offers evidence about internals but not proof, because the same output can come from very different mechanisms. Searle's Chinese Room was discussed in [the essay on whether the brain is a computer](/nature/248-is-the-brain-a-computer/), and the question of what a fluent program understands returns in the essay ["Do Language Models Understand?"](/nature/296-do-language-models-understand/) in the chapter on artificial intelligence. The essay on the brain as a computer also argued that computation and consciousness should not be treated as one concept, and the same caution applies to emotion. A computer can detect emotions and produce emotional language. Whether it has them depends on whether emotion requires bodily feeling, and that brings us back to homeostasis.

## Two Opposite Mistakes

A computer can be brain-like in one respect and unlike a brain in another. Architecture, learning, behaviour, embodiment and consciousness are separate axes, and no single test covers them all. This leaves two errors to avoid. The first is anthropomorphism. In 1966 Joseph Weizenbaum released ELIZA, a simple pattern-matching program that imitated a therapist by turning the user's sentences into questions. He was disturbed to find that people confided in it, and his secretary reportedly asked him to leave the room so she could talk to it in private. Fluent behaviour should not settle questions about hidden states. The second error is anthropocentrism: assuming that only human-like cognition counts. Octopuses, crows and bees show that intelligence can run on very different nervous systems, and artificial minds, if they are possible, could be different again.

So a computer is not a brain, and the main reason is not speed, memory or even learning, where machines are catching up or already ahead. It is that a brain belongs to a body that has something to lose, and a computer does not. Whether an artificial system could become a mind depends on whether that difference is essential or only historical, and we do not yet have a theory that decides it.
