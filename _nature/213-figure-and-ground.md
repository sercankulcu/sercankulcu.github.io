---
title: 'Figure and Ground'
date: 2026-01-10
description: "Rubin's vase and Escher's birds and fish lead to Hofstadter's question of whether the nontheorems of a system form a figure, which for arithmetic they cannot."
permalink: /nature/213-figure-and-ground/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 213
tags:
   - perception
   - cognition
   - representation
   - self-reference
---

Look at a black shape on a white page. Which part is the object, and which part is the background? Perception usually settles the question without asking us: one region becomes the **figure** and the rest becomes the **ground**. Sometimes, though, the roles reverse. My argument in this piece is that this small visual event is more than a pretty metaphor for logic. Asked carefully, "is the background also a shape?" turns into a precise mathematical question, and its answer is one of the limits Gödel's work uncovered.

## What the eye does

The Gestalt psychologists of the early twentieth century, among them Max Wertheimer, Kurt Koffka and Wolfgang Köhler, argued that perception organises sensory input into structured wholes rather than receiving it passively. The figure-ground distinction is one of their central examples. The figure stands out, has a definite shape and seems closer; the ground recedes and seems to continue behind it.

The best-known demonstration is the vase described by the Danish psychologist Edgar Rubin in 1915. The same black and white marks can be seen as a vase or as two faces in profile. When the vase is the figure, the faces are background, and a moment later the relation flips. We can see either organisation, but not both at the same time. The image on the retina does not decide between them; the visual system does.

Rubin also noticed that the shared contour seems to belong to whichever region is the figure. The edge is the outline of the vase, or the outline of the faces, but never of both at once. Perception does not merely detect edges; it assigns ownership. Attention works in a similar way in hearing. At a crowded party we can follow one conversation while the others become a murmur, the effect the psychologist Colin Cherry studied in 1953 as the "cocktail party problem". The flexibility has limits: contrast, size and familiarity make some organisations much easier to see than others.

Artists have played with these limits deliberately. In M. C. Escher's woodcut *Sky and Water I* (1938), dark birds flying across a light sky in the upper half gradually merge into a dark background lower down, where the light gaps between them turn into fish. In the middle band neither reading wins, and the eye moves back and forth. The picture works because Escher designed the ground so carefully that it is itself a figure.

## Ground in language and models

The same pattern appears whenever we interpret anything. "The meeting starts at nine" is the figure; the date, the time zone and the knowledge of which meeting is meant are the ground. The ground is hardly noticed, yet it decides what the sentence means.

Models and abstractions work by deliberate figure-ground selection. A model of planetary motion foregrounds mass, position and velocity and ignores the planet's colour and chemistry. A graph keeps only nodes and edges. Logic goes furthest: it removes subject matter altogether and keeps the form of inference, which is why one logical pattern applies in physics, law and arithmetic alike. Occasionally a science reverses its own choice, as when relativity turned spacetime from a fixed stage into an object with its own dynamics, but the more instructive reversals happen in language and logic.

## Use, mention and the metalanguage

When we write *Paris is in France*, the word "Paris" is used: we look through it to the city. When we write *"Paris" has five letters*, the word is mentioned: the word itself is the figure and the city recedes. Quotation marks are a device for this shift. We stop looking through the word and start looking at it.

Formal systems have the same two levels. Working inside arithmetic, we attend to numbers, while the rules of proof stay in the background as the machinery we use. Metamathematics reverses the picture: the rules, formulas and proofs become the figure, and arithmetic statements become data. A debugger does something similar to a program, turning instructions that were simply executed into data to inspect. Gödel numbering is the most striking reversal of all. Formulas, which normally talk about numbers, are themselves encoded as numbers, and through the provability predicate those numbers speak again about the formulas. Ordinary life has milder versions, such as a map in a shopping centre marked "you are here", which partly represents its own relation to the person reading it, or paintings whose composition continues onto the frame.

## Is the ground also a figure?

Douglas Hofstadter gave the analogy a precise form in the chapter "Figure and Ground" of *Gödel, Escher, Bach* (1979). Think of the theorems of a formal system as a figure: a set of strings drawn by the system's rules. Everything else, the nontheorems, is the ground. Hofstadter's question was whether the ground can always be drawn as a figure in its own right, that is, whether the set of nontheorems is itself the set of theorems of some other formal system.

For a small system the answer is yes. In his pq-system a string is a theorem exactly when the hyphens add up correctly, so a simple mechanical test also lists every string that is *not* a theorem. Figure and ground are equally well drawn, like Escher's birds and fish.

For arithmetic the answer is no. The theorems of Peano Arithmetic can be listed by a machine that runs through all possible proofs, so the figure is drawable. Suppose the nontheorems could also be listed by some machine. Then, to decide whether any sentence is a theorem, we could run both lists side by side and wait: the sentence must appear in one of them. That would give a mechanical decision procedure for provability. But Alonzo Church and Alan Turing showed in 1936 that no such procedure exists for systems of this strength. So the ground of arithmetic is not the figure of any formal system. It has a shape, in the sense that every sentence is either in it or not, but no set of rules can trace its outline.

Worked through, the example shows what the visual metaphor only hints at. Escher can design a picture whose background is a second picture, and a logician can design a small system whose nontheorems are a second system. Once a system is rich enough to describe its own proofs, that symmetry is lost. Tarski's undefinability theorem (1933) shows a related limit for truth: a sufficiently strong consistent language cannot define its own truth predicate. Some of the background must always stay outside.

That is the lesson I take from figure and ground. To make something explicit, something else has to become context. Formal reasoning chooses a figure, metalogic changes the choice, and self-reference makes the frame itself visible. What it cannot do is draw both the figure and the whole ground with the same pen. In the next piece we turn this into precise mathematics, by classifying sets according to whether an algorithm can decide their members or only list them.
