---
title: 'Biomorphs and Evolutionary Forms'
date: 2025-10-13
description: "Dawkins's biomorphs, nine-gene drawings bred on a screen, illustrate cumulative selection, fitness landscapes and the limits of evolution as search."
permalink: /nature/124-biomorphs-and-evolutionary-forms/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 124
tags:
   - evolution
   - genotype
   - phenotype
   - genetics
---

How can a small genetic description produce a large variety of forms? In the mid-1980s Richard Dawkins explored this question with a computer program that drew simple branching creatures he called **biomorphs**, a word he borrowed from the painter Desmond Morris. He described the program in *The Blind Watchmaker* (1986). The biomorphs were not simulations of real organisms. They were a thinking tool: a way to make evolution something you could watch on a screen, one generation at a time.

## From Genes to Shapes

Each biomorph is built from a genotype of nine numbers. In Dawkins's original version, eight of these genes control features of a branching drawing, such as the angles and lengths of the branches, and the ninth sets the depth of recursion, that is, how many times the branching repeats. The computer reads the numbers and runs a drawing rule: draw a line, split it into two, split each of those, and so on until the depth is reached. The figure that results is the **phenotype**, the visible creature.

This separates two ideas that are central to biology. The genotype is the inherited information; the phenotype is the observable form. The genotype does not contain a picture of the creature. It contains settings for a process that grows one, much like [the L-systems of an earlier essay](/nature/121-l-systems-how-rules-grow-forms/), where a compact rewriting rule produced a whole plant. The relationship is also not "one gene, one feature". Changing the depth gene, for example, changes the entire figure at once, because every branch depends on it. Biologists call this kind of wide effect **pleiotropy**, and even nine numbers are enough to show it.

## Breeding on the Screen

The program works like a breeding game. It shows a parent biomorph surrounded by its offspring. Each offspring is a copy of the parent with one gene changed by a small step up or down; this is the program's version of **mutation**. The user picks the offspring they like best. That one becomes the new parent, a new set of mutants appears around it, and the cycle repeats.

The user here plays the role of a breeder, so this is **artificial selection**. What makes it powerful is that it is **cumulative**. No impressive form appears in one random jump. Each generation starts from the one chosen before, and small changes pile up. After a few dozen generations the creatures on the screen can look nothing like the stick figure the run began with. Dawkins wrote that he had not expected insect-like shapes to appear, and was surprised when he bred them himself. In the same book he contrasted this with single-step selection, the idea of hitting a complex target in one random try, which is hopeless for anything beyond the simplest forms.

The game also makes a distinction clear that is often missed. The mutations are random with respect to what the user wants. The selection is not random at all. Evolution combines blind variation with a systematic filter, and the direction comes mainly from the filter.

## Landscapes, Neighbours and Limits

Every possible combination of gene values is a point in a **genotype space**. With nine genes, each taking many values, the number of combinations is huge, and evolution cannot test them all. Because each mutation changes one gene by one step, a lineage moves only to neighbouring points. Evolution explores locally. Some forms are only a few small changes away; others lie so far from where the lineage happens to be that it is unlikely ever to reach them.

Biologists picture this with the **fitness landscape**, a metaphor introduced by Sewall Wright in 1932. Each genotype is a location, and its height stands for reproductive success. Selection pushes populations uphill. But a landscape has many peaks, and a population can get stuck on a modest local peak because reaching a higher one would mean first going downhill through less successful forms. This is one reason evolution produces workable solutions rather than perfect designs.

The biomorphs show other features of the genotype–phenotype map as well. Some gene changes make almost no visible difference, a simple analogue of **neutral mutations**; a lineage can drift through genotype space without any change in form, and that hidden drift can matter later. Some forms are robust, so small mutations leave them mostly intact, while others are fragile and fall apart with one change. And the drawing rule itself limits what can appear: many imaginable shapes simply cannot be produced by any setting of the nine genes. Real development constrains real evolution in the same way. Variation is structured, not an open supply of every possible form. A system whose development tends to produce viable, heritable variation is said to have high **evolvability**, and the biomorphs hint at why that property matters.

## What the Model Does Not Show

The biomorph game uses a human selector, and nature has none. In nature the filter is survival, mating success, competition for resources and every other interaction with the environment. A breeder has a goal; natural selection does not. It still produces direction, because some variants leave more descendants than others, but the future is not planned. The past is filtered.

Calling evolution a "search algorithm" is useful in the same limited way. Evolution does explore a vast space of possible forms. Unlike an engineered optimisation, though, it has no fixed target, its environment keeps changing, it balances many demands at once, and it can only build on what history has already produced. The programmer of the biomorphs wrote the rules but did not design any particular creature; the search process found them. That raises a question that artificial intelligence has since made urgent: when a generative system produces something unexpected, where does the creativity lie?

The genotype-as-program analogy also needs care. A biomorph genotype really is like a small program whose output is the drawing. DNA is different: it works only inside a cell, during development, in an environment, and the organism it helps produce keeps changing as it grows and acts. A fairer formula is genotype plus environment plus development gives phenotype. The biomorphs keep only the first term.

Dawkins's point was never that animals are computer drawings. It was that cumulative variation and selection can build surprising forms from simple generative rules, without anyone designing them in advance. The program influenced the young field of artificial life. It also has older relatives in evolutionary computation and genetic algorithms, where populations of candidate solutions mutate and compete to solve engineering problems. In this chapter the biomorphs add one new element to the story of the L-systems and the Mandelbrot set. There, a simple rule repeated itself. Here, the rule is repeated with variation, and something keeps what works.
