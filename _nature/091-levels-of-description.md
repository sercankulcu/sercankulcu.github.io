---
title: 'Levels of Description'
date: 2025-09-10
description: "A level of description is a choice of variables; coarse-graining, Simon's near-decomposability, software bugs and bridge failures show how to choose well."
permalink: /nature/091-levels-of-description/
chapter: 6
chapter_title: 'Reductionism, Emergence, and Complexity'
order: 91
tags:
   - levels-of-description
   - reductionism
   - scale
   - explanation
   - complexity
---

A glass of water can be described as a transparent liquid, as a thermodynamic system, as a collection of molecules, as a set of atoms, or as an arrangement of quantum fields. All of these descriptions can be true at once, and none of them is always the best. Which one we should use depends on what we want to know. [The previous essay](/nature/090-can-everything-be-reduced-to-physics/) argued that everything depends on physics without everything being best explained by physics. This essay asks a more practical question: what exactly is a level of description, and how do we choose one?

## Levels Are Choices of Variables

Take a patient with a fever. A doctor explains it through infection and immune response. A molecular biologist focuses on signaling proteins called cytokines. A chemist looks at the interactions between those molecules, and a physicist could in principle describe the whole body as a microscopic state. These descriptions overlap, but they are not interchangeable, because each one tracks different things.

That is the core of the idea. A **level of description** is defined largely by the variables we choose to follow. At the molecular level we track positions, velocities and bonds. At the thermodynamic level we track temperature, pressure and entropy. At the ecological level we track population sizes, flows of resources and competition. Different variables reveal different regularities, and a regularity that is obvious at one level can be invisible at another.

Levels often line up with scale, from the microscopic through the mesoscopic to the macroscopic, but scale is not the whole story. A program and the chip running it occupy exactly the same piece of matter, yet they belong to different levels. A social institution and the people who enact it are the same size, but they need different concepts. What separates levels is not size but the kind of pattern being described.

## Coarse-Graining: Intelligent Forgetting

Most higher-level descriptions are produced by **coarse-graining**. Instead of tracking every molecule in a gas, we average over very many of them. Instead of recording every collision with the walls of the container, we use pressure, density and temperature. Fine detail is thrown away, and what remains is often far more useful. Information is lost locally, but regularity is gained globally.

Why throw information away? Because most of it is irrelevant to most questions. To predict whether a pot of water will boil, we do not need the exact state of each of its more than $$10^{25}$$ molecules. To predict traffic flow on a highway, we do not need each driver's life story. A good higher-level model keeps the few variables that matter and ignores the rest. Much of scientific understanding is a kind of intelligent forgetting.

Some of the variables that survive coarse-graining only make sense for large collections. Temperature, in the ordinary thermodynamic sense, is not a property of a single isolated molecule. Pressure exists only because of many impacts. A market price exists only because of many transactions, and the grammar of a language exists only in patterns of use. These are **effective variables**: summaries of large systems that behave lawfully in their own right.

Physics builds whole theories this way. A fluid is modeled as a continuous substance even though it is made of molecules, and an elastic beam is analyzed without any quantum field theory. The lower-level theory remains true; the **effective theory** is simply better suited to the problem. This is not laziness. It is the right tool for the scale.

## When Does a Level Work?

A level is useful when it is **approximately closed**: its future can be predicted reasonably well using only variables from that level. Weather models work with pressure, humidity, temperature and wind; they do not need the states of quarks. Population models work with birth and death rates; they do not need quantum chemistry. Neither level is perfectly sealed off from the levels below, but each is self-contained enough to support explanation and prediction.

Herbert Simon gave this idea a precise form in his 1962 paper "The Architecture of Complexity." He observed that many complex systems are **nearly decomposable**: interactions inside a subsystem are much stronger and faster than interactions between subsystems. Over short times, each part can be studied almost on its own; over long times, only the averaged behavior of the parts matters to the whole. Simon argued that this is why hierarchical description works so well for organisms, organizations and machines, and why such systems can be understood at all.

When a level is approximately closed, it gains a kind of **autonomy**. Thermodynamics can be studied without knowing the details of molecular motion, and much of genetics was worked out before anyone knew that genes were made of DNA. Autonomy does not mean independence from physics. It means that stable laws exist at the higher level, laws that can be discovered and tested without first solving the lower level.

Levels are chosen by people, but they are not arbitrary. Temperature, pressure, species frequencies and the connectivity of a network are useful because nature actually supports stable regularities in those variables. We cannot invent a level by decree and expect it to work. The success of a level is an empirical discovery about the world.

## Levels Interact

The familiar ladder from particles to atoms, molecules, cells, organisms and societies is useful but simplified. Influence runs in both directions. A genetic mutation alters a protein, the altered protein changes how a cell behaves, and the cell's behavior can change the whole organism. Reductionist explanation is especially strong along such bottom-up chains. But higher-level organization also shapes what happens below it. Water in a pipe follows the pipe's shape, and no new force is involved; geometry simply limits the possible motions. In the same way, a cell membrane restricts where molecules can go and a social rule restricts what people do. Such top-down constraints are discussed again under emergence, so a single image is enough here.

Software gives a clear example of how the right level matters. A computer can be described as transistor states, machine instructions, data structures, algorithms or a user interface. When a program crashes, saying "the electrons moved incorrectly" is true but explains nothing. The real cause might be an off-by-one error in a loop, which is a fact about the algorithm. The same algorithm could fail in exactly the same way on completely different hardware, which shows that the pattern that matters lives at the software level.

Real explanations often cross levels. Why did a bridge collapse? Perhaps because of metal fatigue, which belongs to materials science; a design flaw, which belongs to engineering; a missed inspection, which belongs to an organization; and budget cuts, which belong to politics. A complete account may need all four. Medicine works the same way: a cancer can involve DNA mutations, signaling pathways, tissue structure, the immune system and environmental exposure, and a purely molecular account can miss the tissue-level or population-level dynamics.

## Too High, Too Low

Choosing the wrong level is costly in either direction. Too low, and we drown in detail. Too high, and we lose the mechanism. Good science moves back and forth: a broad pattern suggests a mechanism, and a mechanism explains the pattern. Higher-level concepts are compressions. "Predator" summarizes many facts about anatomy and behavior, "recession" summarizes millions of transactions, and "memory" summarizes processes spread across many neurons. Without such compression, reasoning would be impossible.

Are higher levels real, then? If "real" means stable, measurable, causally relevant and useful for prediction, many higher-level things clearly are. A hurricane is real although it is made of air and water molecules, and an economy is real although it is made of people and institutions. Reality does not belong only to the smallest scale. And once we accept that higher levels have their own stable laws, something surprising follows: adding more of the same parts does not just make a bigger version of the same thing. A large collection can behave in ways that are qualitatively new.
