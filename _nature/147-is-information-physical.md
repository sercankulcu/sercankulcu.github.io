---
title: 'Is Information Physical?'
date: 2025-11-05
description: "Landauer's slogan is read narrowly: bits need a carrier but not a particular one, while no-cloning and quantum teleportation show that carrier rules matter."
permalink: /nature/147-is-information-physical/
chapter: 8
chapter_title: 'Information and Representation'
order: 147
tags:
   - information
   - physics
   - computation
   - thermodynamics
---

Rolf Landauer, a physicist at IBM, spent much of his career repeating one short sentence: **information is physical.** He used it as the title of a 1991 article in *Physics Today*, and it has since become a slogan. Like most slogans, it is easy to misread. It does not mean that information is a new substance floating alongside matter and energy. It means that whenever information is stored, sent or processed in the real world, some physical system has to be in a particular state, and some physical process has to change that state. An abstract bit needs a body.

[The previous essay](/nature/146-information-and-entropy/) followed one side of this idea, the thermodynamic one: entropy, Maxwell's demon and Landauer's erasure cost. This essay asks the more basic question of what kind of thing information is, if it is physical but not a substance.

## A Bit Needs a Carrier, but Not a Particular One

A bit can be a high or low voltage on a wire, a charge trapped in a flash memory cell, the direction of magnetization on a disk, a pit on a DVD, or the polarization of a photon. The logical distinction between 0 and 1 is abstract; its implementation is always concrete. No computer anywhere stores a disembodied bit.

At the same time, the same bit can live in any of these media. This gives information a strange double character: it is always physically instantiated, yet it is multiply realizable. Copy a file from an SSD over a network into RAM and then onto another drive. At each step the physical states are completely different: trapped electrons, then electromagnetic signals, then charged capacitors, then magnetic domains. Not one atom travels the whole way. Yet the file at the end is, bit for bit, the file at the start. What survived was not matter but organization.

Many everyday things behave this way. A melody survives when it moves from a piano to a guitar. A sentence survives a change of font. A program survives migration from one machine to another. In each case the identity of the thing depends on a pattern of distinctions, not on the stuff that carries it. A useful way to put this is that information is physically realized but pattern-level. It resembles other higher-level scientific objects: a water wave is physical, but it is not tied to any one molecule, which only bob up and down while the wave moves on.

## What Physics Constrains

Patterns cannot exist without a medium, and every medium has limits. Signals pick up noise, storage is finite, energy is finite, and at any temperature above absolute zero thermal fluctuations try to flip stored states. Engineering is in large part the art of keeping distinctions stable against these forces. At the most basic level, information requires distinguishable states. If two physical states cannot be told apart even in principle, they cannot carry two different classical messages.

Thermodynamics adds a sharper limit. As the previous essay explained, Landauer showed in 1961 that erasing one bit in an environment at temperature $$T$$ must release at least

$$
k_B T\ln 2
$$

of heat, about $$2.9 \times 10^{-21}$$ joules at room temperature. A 2012 experiment by Antoine Bérut and colleagues, using a tiny bead held in a laser trap, measured heat close to this bound. The principle is often misquoted, so it is worth being exact. It does not say that every bit costs energy simply by existing; a stable stored bit need not pay anything. It applies to logically irreversible operations, where information about the previous state is thrown away. Charles Bennett showed in 1973 that reversible computation can in principle avoid this specific cost. Real chips dissipate many thousands of times more energy per operation than the Landauer limit for engineering reasons.

The principle also shows what information is not. It is not energy: a single bit in a control system can decide whether a machine using megajoules starts or stops, but the bit does not supply those megajoules. It selects which physical pathway is taken. Nor is information matter, since a message can move between carriers while its logical identity stays the same.

## Quantum Information: When the Carrier Changes the Rules

The strongest evidence that information is physical comes from quantum mechanics. If information were purely abstract, the rules for handling it would be the same whatever the carrier. They are not.

Classical bits can be copied freely; copying is what computers do all day. But in 1982 William Wootters and Wojciech Zurek, and independently Dennis Dieks, proved the **no-cloning theorem**: there is no physical process that makes a perfect copy of an arbitrary unknown quantum state. The reason lies in the linearity of quantum mechanics, not in any engineering weakness. A qubit, the quantum unit of information, therefore obeys different rules from a bit, simply because of the physics of its carrier. Quantum cryptography uses exactly this: an eavesdropper cannot copy the signal without disturbing it.

Quantum teleportation, proposed by Charles Bennett and five colleagues in 1993 and first demonstrated in 1997 by groups in Innsbruck and Rome, makes the same point from another side. An unknown quantum state can be transferred from one particle to another far away, using a pair of entangled particles plus an ordinary classical message. Nothing material travels in the science-fiction sense, and because the classical message is needed, nothing goes faster than light. The original state is destroyed in the process, as no-cloning demands. The protocol shows that moving quantum information without sending its carrier requires specific physical resources, entanglement and classical communication, and cannot be done with only one of them.

Black holes push the question to its limit. If quantum evolution is unitary, information about the past of a closed system is never truly destroyed, only scrambled. Stephen Hawking's discovery that black holes radiate and slowly evaporate seemed to break this rule, and the resulting information paradox, discussed in the previous essay, remains a test of how gravity, quantum theory and thermodynamics fit together. In everyday Shannon terms, by contrast, information is not conserved at all: it can be copied, compressed, erased or lost from access. The word "information" carries different meanings in different theories, and arguments often go wrong by sliding between them.

## Information as Relation, and the Question of Meaning

Another way to understand physical information is as a relation. A physical state carries information about something else when the two are correlated. A thermometer reading carries information about the temperature of the room. A fossil carries information about an animal that died millions of years ago. Tree rings carry information about past rainfall. On this view, information is not a property of a single object but of the connection between objects. Measurement fits this picture well: a detector interacts with a system, and afterwards the state of the detector is correlated with the state of the system. Observation is a physical interaction that leaves a record.

The same holds for computation and for life. Algorithms can be studied on paper without any hardware, but running them means transforming physical states, which is why some researchers ask, under the name of a physical Church-Turing thesis, which computations the laws of physics actually allow. The exact formulation is still debated. DNA, similarly, is a physical arrangement of molecules that cells copy and read through chemistry. Biological information does not float above matter; its role is carried out by physical organization.

None of this explains meaning. A bit pattern can be fully physical and still leave open what it means. Physics can describe the carrier and how it changes; meaning requires further relations to users, purposes and contexts, as earlier essays in this series argued. There is also a risk in the slogan itself. Calling information physical can tempt us to picture it as a kind of fluid that flows and accumulates. It is better understood through states, distinctions, correlations and representations.

So the defensible claim is narrower than the slogan suggests, but still remarkable. Information in the physical world always needs a physical body, and the laws of physics limit how it can be stored, copied, erased and moved. We do not need to go further and say that matter is "nothing but information." Living systems, however, do something that thermometers and hard drives do not: they copy, regulate and use information to keep themselves alive.
