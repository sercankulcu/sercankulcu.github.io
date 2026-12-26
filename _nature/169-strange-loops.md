---
title: 'Strange Loops'
date: 2025-11-27
description: "Escher's hands, Bach's rising canon and Gödel's theorem introduce Hofstadter's strange loops, found in the self, bootstrapped compilers and autopoiesis."
permalink: /nature/169-strange-loops/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 169
tags:
   - self-reference
   - hofstadter
   - hierarchy
   - consciousness
---

Picture a staircase on which every step seems to take you higher, yet after enough steps you find yourself back where you started. That is the basic intuition behind a **strange loop**, a term Douglas Hofstadter introduced in *Gödel, Escher, Bach* (1979) and developed further in *I Am a Strange Loop* (2007). A strange loop is not just a circle. An ordinary loop stays on one level, like a runner going round a track. A strange loop moves through a hierarchy, from an object to a representation of it, to a representation of that representation, and somehow arrives back at the system it started from. The strangeness comes from a hierarchy that turns out to be circular.

## Escher, Bach and Gödel

Hofstadter took his three central examples from art, music and logic. M. C. Escher's lithograph *Drawing Hands* (1948) shows two hands, each drawing the other into existence. The picture undermines the ordinary order between maker and made: neither hand can be the first. In *Print Gallery* (1956), a young man in a gallery looks at a print of a harbour town, and the town, as the eye follows it round, contains the very gallery in which he stands. The representation curves back to include the world that contains it, and inside and outside can no longer be cleanly separated.

The musical example is J. S. Bach's *Canon per tonos* from *The Musical Offering* (1747). Each time the canon reaches its end, it has modulated up by a whole tone, so that after six repetitions it arrives back in the key of C minor where it began, only an octave higher. Hofstadter called it the "Endlessly Rising Canon". A related effect, though not one Bach used, is the auditory illusion described by the psychologist Roger Shepard in 1964: the Shepard tone is built from layered tones an octave apart, so that a scale seems to rise forever while never actually getting higher. Both create the sense of steady ascent that returns to its starting point.

Gödel's incompleteness theorem gives the formal version, with no visual or musical trick involved. By coding formulas as numbers, arithmetic becomes able to make statements about arithmetic, and Gödel built a statement that in effect speaks about its own provability. The formal system, which was supposed to sit below the metamathematics that studies it, turns out to contain a copy of that metamathematics.

## What does not count

It helps to be clear about what a strange loop is not. A thermostat has feedback: the temperature changes the heater, and the heater changes the temperature. That is a causal loop, but the thermostat has no representation of itself, so no levels are crossed. A recursive function calls itself, but it may stay entirely on one formal level. And a sentence like "this sentence is in English" refers to itself without being particularly strange. A strange loop needs a richer system, with distinct levels such as object and description, program and program text, or mind and model of mind, and a path through those levels that leads back to the start.

## The self as a loop

Hofstadter's boldest claim is that the human sense of self is itself a strange loop. The brain builds models of the world, and among the things it models are its own body, memories, beliefs and intentions. Eventually it contains a representation of itself as an agent, the "I". That self-model is not a passive picture; it feeds back into what the brain does next. The person who thinks "I intend to finish this tomorrow" is shaped by the thought. A representation becomes a cause inside the system it represents, and the self is, on this view, the pattern that results.

The idea is suggestive, and it may explain a great deal about self-concept, metacognition and our sense of continuity over time. It does not settle the so-called hard problem of consciousness, the question of why any of this processing should be accompanied by subjective experience. Many philosophers accept that self-modelling is part of the story while doubting that it is the whole of it.

## Loops in institutions, science and code

Similar structures appear in social systems. A constitution creates institutions, and those institutions interpret and amend the constitution. The law regulates the process that produces law. This kind of loop need not be paradoxical, because amendment procedures are carefully staged. Science shows another version: science studies nature, scientists are part of nature, and the cognitive sciences study the minds that produce science. Inquiry eventually turns to the process of inquiry itself, and this series, as a piece of nature thinking about nature, is part of that loop. Language does the same when a theory of grammar is written in a language with a grammar.

Computing is full of deliberate level crossings. A compiler transforms programs, and a compiler can be written in the language it compiles and then used to compile a new version of itself, a process called bootstrapping. Whole software ecosystems are self-hosting: the compiler builds the compiler, and the operating system builds the tools that build the operating system. This engineered circularity works because it is staged, beginning from an earlier tool that already exists.

## Productive and vicious circles

Logic textbooks treat circular reasoning as a fault, and rightly so when the circle is "A because B, and B because A" with no independent support. But circular organisation is not the same as circular explanation. A loop that includes a starting condition, feedback and stabilisation can be productive. Living systems are the deepest example. Genes help build proteins, and proteins copy, repair and regulate genes. A cell maintains the very conditions needed for the processes that maintain the cell. The Chilean biologists Humberto Maturana and Francisco Varela called this **autopoiesis** in the early 1970s: a living system is a network of processes that continually regenerates its own components and its own boundary. Self-maintenance is different again from self-reproduction. A whirlpool persists in flowing water without ever making a copy of itself, while an organism both maintains itself and can take part in producing new organisms.

The same structural motif can have very different results. In logic, self-referential loops reveal the limits of formal systems. In computation, they lead to undecidable problems such as the halting problem. In cognition, they may support self-awareness, and in biology they keep cells alive. The loop alone does not decide the outcome; the rules, the architecture and the constraints do. What all these cases share is that a system becomes, directly or indirectly, one of its own objects, and the line between level and meta-level becomes something that moves rather than something fixed. Programming offers one of the cleanest engineered examples, a program that prints an exact copy of its own source without reading its own file. Such programs are called quines.
