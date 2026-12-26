---
title: 'What Is Information?'
date: 2025-10-19
description: "Shannon's bits and entropy, mutual information, DNA, redundancy and Landauer's limit help separate the different senses of the word information."
permalink: /nature/130-what-is-information/
chapter: 8
chapter_title: 'Information and Representation'
order: 130
tags:
   - information
   - representation
   - communication
   - entropy
   - computation
---

Information seems to be everywhere. A DNA sequence carries it, a hard drive stores it, a thermometer gives it about the temperature, and a footprint in the mud gives it about an animal that passed by. But these examples do not all use the word in the same way. A footprint is not a message, and a hard drive does not know anything. The word "information" covers several different ideas, and many confused arguments, in philosophy and in popular science, come from sliding from one meaning to another without noticing. This essay separates the main senses before the rest of the chapter builds on them.

## Information as Reduced Uncertainty

At the most basic level, information depends on alternatives. A switch can be on or off, a coin can land heads or tails, a cell in memory can hold 0 or 1. If only one state were possible, observing it would tell us nothing new. Information appears when several possibilities exist and a signal tells us which one occurred. Before the message arrives we are uncertain; after it arrives, some of that uncertainty is gone.

Claude Shannon made this idea precise in his 1948 paper "A Mathematical Theory of Communication". His key insight was that a rare event tells us more than a predictable one. If an event has probability $$p$$, its information content is usually written

$$
I=-\log_2 p
$$

so the less expected the event, the larger the value. When two outcomes are equally likely, $$p=1/2$$ and learning the result gives exactly one **bit**, the basic unit of binary information. Heads or tails, yes or no, 0 or 1: each answer is worth one bit if both answers were equally likely beforehand.

For a whole set of possible outcomes with probabilities $$p_i$$, Shannon defined the **entropy**

$$
H=-\sum_i p_i\log_2 p_i
$$

which measures the expected uncertainty before the outcome is known. A fair coin has an entropy of one bit; a coin that lands heads 99 times out of 100 has much less, because we can almost always guess the result.

Notice what this theory does not mention: meaning. A channel that transmits `01001101` carries the same Shannon information whether those bits stand for a letter, a number, part of an image or a machine instruction, as long as the probabilities are the same. Shannon was explicit that the "semantic aspects of communication are irrelevant to the engineering problem." This is the distinction between **syntax**, the structure and arrangement of symbols, and **semantics**, what those symbols mean. Information theory works mostly at the syntactic level, and that is why it applies equally to telephone lines, DNA and data compression. Semantics needs interpretation, a theme the following essays return to repeatedly.

## Information as Correlation

There is a second, relational sense. One thing carries information about another when the two are correlated. A dark cloud carries information about rain, a fossil about ancient life, a thermometer reading about temperature. Nobody has to send these signals; the connection comes from physical causes. Information theory measures this kind of dependence with **mutual information**: if knowing a variable $$X$$ reduces our uncertainty about a variable $$Y$$, then $$X$$ carries information about $$Y$$. The idea is used widely in statistics, neuroscience, genetics and machine learning, for example to ask how much a neuron's firing tells us about a stimulus.

Gregory Bateson's well-known description of information as "a difference which makes a difference" points in the same direction. The phrase captures both halves of the idea, a distinction and an effect, although it is a slogan rather than a definition. Some signals make a difference because a mechanism responds to them: a hormone binds a receptor, a control bit changes what a processor does, a traffic light changes what drivers do. In each case the information is causally effective only because a system is organised to react to that particular difference.

## Pattern and Its Carriers

Information always needs a physical carrier when it is stored or transmitted: voltage, light, magnetic orientation, chemical concentration, sound waves. Yet it is not identical to any one carrier. The word "hello" can exist as ink, as sound, as an electrical signal or as a digital code. The atoms change completely, but the arrangement is preserved. In this limited sense information is substrate-independent: it is a matter of pattern rather than material. That is why a file can be copied endlessly, why DNA can be replicated, and why information is central both to computing and to heredity.

DNA shows both the power and the limits of informational language. Its sequence of four bases influences protein synthesis, regulation and development, and biologists use words like "code" and "message" because sequence differences have systematic effects. But a DNA molecule placed outside a cell, without ribosomes, enzymes and regulatory networks, does nothing. The sequence is effective only inside a system that responds to it. Information is not an active substance on its own.

The same point holds for meaning more generally. Information is not knowledge: a database can contain records that nobody understands, while knowledge involves interpretation, justification and connection with other beliefs. The line between "data" and "information" is also drawn differently in different fields. One common usage treats data as recorded symbols or measurements and information as structure extracted from them, but there is no universal boundary.

## Noise, Redundancy and Compression

Real channels are imperfect. Noise changes the received pattern, and a large part of information theory asks how to communicate reliably anyway. The answer is redundancy: structured repetition that lets errors be detected and corrected. Natural language is highly redundant, which is why you can read a sentence with a few letters missing. Error-correcting codes add redundancy deliberately and efficiently.

The opposite operation is compression. If a message has predictable structure, it can be stored in fewer bits, because repeated patterns need not be written out each time. A typical random sequence is hard to compress precisely because it has no regularity to exploit. Algorithmic information theory, developed in the 1960s by Ray Solomonoff, Andrey Kolmogorov and Gregory Chaitin, turns this into a definition: the information content of an object is the length of the shortest program that generates it. A string of a million zeros has a very short description; a truly irregular string of the same length may have none shorter than itself. Efficiency and robustness pull against each other: compression removes redundancy, error correction adds it back.

## Information in Physics

Physics also uses informational ideas: thermodynamic entropy, quantum information, the black hole information problem. A qubit can exist in superpositions, and entanglement creates correlations that no classical system can reproduce unless its parts exchange signals. In 1961 Rolf Landauer argued that erasing one bit of information must dissipate at least

$$
k_B T\ln 2
$$

of energy as heat, where $$k_B$$ is Boltzmann's constant and $$T$$ is the temperature. This links abstract bits to thermodynamics, and later essays will ask directly whether information is physical. But in physics the word usually has a technical meaning about distinguishable states. It should not be read as semantic information; the universe does not need to understand bits.

This is also why the popular claim that "everything is information" needs care. It may express something deep, or it may be vague. Which sense is meant: Shannon information, correlation, physical state distinctions, or meaningful content? Without that clarification, the statement explains little.

A voltage of 5 volts shows the problem in miniature. In one circuit it is a logical 1, in another a sensor reading, in a third irrelevant noise. Nothing inside the voltage settles which. For this series, a useful working definition is that **information is structured difference that distinguishes among possibilities, usually carried by a physical medium and interpreted or used within a system**. Different theories stress different parts of that sentence, and the differences have to be carried by something: a mark, a sound, a voltage, a nucleotide. Without a carrier there is no difference to read, and without a system that reads it the difference makes no difference to anything.
