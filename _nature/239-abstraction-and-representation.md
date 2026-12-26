---
title: 'Abstraction and Representation'
date: 2026-02-05
description: "Napier's logarithms, Euler's bridges and the Mars Climate Orbiter show that representation decides which operations are cheap and that abstraction forgets."
permalink: /nature/239-abstraction-and-representation/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 239
tags:
   - abstraction
   - representation
   - computer-science
   - models
   - information
---

Computer science does not manipulate reality directly. It manipulates **representations**. A map stands for roads, a variable for a value, a graph for relationships, a file for an image. Earlier essays met representation through symbols, language and information. Computer science turns it into an engineering discipline, and its central lesson is a strong one: a representation is never a neutral container. It decides which distinctions exist, which operations are cheap and which patterns can be seen at all. Abstraction, the deliberate forgetting of detail, is the other side of the same coin, and both its power and its danger come from what it forgets.

## Same Object, Different Costs

The number ten can be written as $$10$$ in decimal, $$1010$$ in binary or $$A$$ in hexadecimal. The number is the same and only the notation changes, yet notation is not a small matter. Multiplying large numbers in Roman numerals is awkward, while positional notation makes the long-multiplication algorithm almost mechanical. When John Napier published his logarithms in 1614, he gave astronomers and navigators another change of representation: in logarithms, multiplication becomes addition, which saved them an enormous amount of hand calculation. A change of representation can unlock an algorithm. This is one of the deepest lessons in computing.

Mathematics is full of such moves. In 1736 Leonhard Euler settled the puzzle of the seven bridges of Königsberg by ignoring everything about the city except which land masses the bridges connected. With that picture, the answer was obvious: a walk crossing each bridge once was impossible, because too many land masses had an odd number of bridges. In doing so he invented graph theory. A point in the plane can be given in Cartesian or polar coordinates, and a problem with circular symmetry that is messy in one becomes simple in the other. A signal can be described in the time domain or, through the Fourier transform, in the frequency domain, where a complicated waveform may turn out to be a few pure tones. Physicists change coordinates to exploit symmetry, and computer scientists do the same with data: change the language of the problem and the solution may become obvious. Sorting points by angle, for example, is the key step in a standard algorithm for finding the convex hull of a set of points.

In software the same abstract information can have very different costs. A set stored as an unsorted list, a balanced tree or a hash table gives the same answers to membership questions at very different speeds. A matrix that is mostly zeros can be stored densely, with every entry, or sparsely, with only the non-zero values, and for large scientific problems the difference is between fitting in memory and not fitting at all. A graph can be stored as an adjacency matrix, an adjacency list or a list of edges, and none is best for everything. The choice of [data structure](/nature/240-data-structures-how-we-give-information-shape/) shows a general point: representation is algorithmic strategy.

Some representations are designed to lose information on purpose. Lossless compression finds a shorter encoding that still allows exact reconstruction. Lossy compression, as in JPEG images or MP3 audio, keeps only what human perception is likely to notice. A hash function reduces any amount of data to a short fingerprint: different objects can collide, but the fingerprint is cheap to compare. A **canonical form** goes the other way, choosing one standard encoding among many equivalent ones, so that equality testing, caching and comparison become simple. Each of these is chosen for a purpose, and the purpose decides what may be thrown away.

Representation also shapes what problems are solvable by general methods. In AI planning, a task is represented as states, actions and a goal test, which turns planning into graph search. A timetable represented as variables with constraints can be handed to a generic constraint solver. Once the problem is in a known formal class, decades of algorithms become available. Much of intelligence, human or artificial, may consist in choosing good internal representations, since a problem solver that encodes a task badly can search forever, while a better encoding can collapse the search space.

## Symbols, Vectors and Learned Representations

The history of artificial intelligence can be told as a history of representation. Early AI represented knowledge explicitly with rules, logical predicates and frames. Such systems are easy to inspect and explain, but they are brittle and must be built by hand. Neural networks use distributed representations instead: a concept is not one symbol but a pattern spread over many numerical activations. An embedding maps objects such as words into a vector space,

$$
\text{word} \rightarrow \mathbb{R}^n
$$

and distances and directions in that space can capture useful relationships, such as similarity of meaning. The decisive change in deep learning was that engineers stopped specifying every feature by hand. The representation itself became part of what is optimised, learned from data. That is a large part of why these systems became so powerful, and also why their internal representations are hard for people to read.

## The Discipline of Hiding

Abstraction removes detail that does not matter for the current purpose. In software it appears as information hiding: a module exposes what its users need to know and hides how it works. An interface states the allowed operations, their inputs and outputs and the guarantees they carry, and behind it the implementation can change without breaking anything. A stack offers push, pop and top whether it is built from an array or a linked list. Stacking such boundaries gives the layered systems described two essays ago, from transistors up to applications, and lets people reason locally. A good **abstraction barrier** protects users from unnecessary detail while keeping the properties they need, and crossing it should be rare.

No abstraction is perfect, though. In 2002 Joel Spolsky named the **law of leaky abstractions**: every non-trivial abstraction leaks to some degree. A database hides its storage layout until a query becomes mysteriously slow. A network connection hides packet loss until reliability fails. At those moments the hidden details matter again, and a programmer who never learned them is stuck.

## What Abstraction Forgets

Every representation emphasises some distinctions and suppresses others. In machine learning this is called **representation bias**: the chosen features or architecture make some patterns easy to learn and others nearly invisible. The same thing happens at the conceptual level. An ontology defines the categories and relations of a domain, such as person, organisation, location and membership, and a university system that models students, courses and enrolments has thereby decided which questions are easy to ask. But real categories are not always clean. Species, diseases, occupations and identities resist fixed classes, and encoding them as such builds assumptions into the system. Representation can have social consequences.

Information lost to abstraction may not come back. If age is recorded only as child, adult or senior, the categories may be useful, but exact age is gone, and a later question that needs it cannot be answered. Abstraction involves choices about knowledge that cannot always be undone. Scientists know this well. A gas can be described as individual molecules or as fields of pressure and temperature, and each description explains things the other cannot.

This leads to a class of failures that are not coding bugs at all. A program can implement its specification perfectly while the specification represents the world badly. A system may assume that an entity type exists when reality is more fluid, or merge two different concepts into one field. The border between two programs is another weak point. In 1999 NASA lost the Mars Climate Orbiter because one team's software produced thrust data in pound-force seconds while the navigation software expected newton-seconds, as the interface specification required. The numbers themselves carried no sign of the mistake. The failure lay in how a physical quantity was represented between the two programs. The map is not the territory, and a computational system can be internally correct and still fail because its representation left out something important. Abstraction gains its power by forgetting, and the skill of computer science lies largely in choosing, case by case, what to keep and what to let go.
