---
title: 'Levels of Description'
date: 2025-09-10
description: "From disk drives to Rowhammer: when a level of description can stand alone, what Simon called near-decomposability, and how the level below leaks in."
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

The first disk drive, IBM's RAMAC of 1956, held its magnetic heads away from the spinning platter with compressed air. On average the gap was 800 millionths of an inch, about 20 micrometers. In the early 1960s IBM removed the compressor and let the moving disk drag in its own cushion of air, on which the head "flew" at about 6 micrometers. The Winchester drive of 1973 flew at less than half a micrometer. By the 2000s the gap was around 10 nanometers, and during reading and writing the tip of the head came to within about 2. The gas in the drive was ordinary air all along, yet somewhere on the way down it stopped behaving like the air of the engineering textbooks.

That gap helps with a practical question. Any piece of the world can be described at several levels. When can we trust one level and forget the levels beneath it? Even if [everything depends on physics](/nature/090-can-everything-be-reduced-to-physics/), we rarely explain it from the bottom. My claim is that a level can be trusted as long as certain ratios stay small, that those ratios can often be measured, and that they warn us before the level fails.

## Air as a fluid

One cubic micrometer of ordinary air contains about 25 million molecules. Engineers describe it with a handful of numbers: density, pressure, temperature, flow velocity and viscosity. A **level of description** is, to a large extent, a choice of this kind: which variables to follow. Getting from molecules to such numbers by averaging over small regions is called **coarse-graining**. What is left are **effective variables**. A single molecule has a velocity, but it has no pressure and no viscosity.

The averages obey laws of their own. If you know the density, pressure and velocity of the air now, together with the conditions at the walls, the equations of fluid flow tell you how those same quantities will change. A level with this property is **approximately closed**, and a theory that works inside such a level, without claiming to hold below it, is an **effective theory**. Closure gives the level its **autonomy**. George Stokes published his derivation of the equations of viscous flow in 1845, twenty years before Josef Loschmidt made the first reasonable estimate of the size of an air molecule. The viscosity in those equations summarizes a vast number of collisions, but people who knew nothing about them could measure it.

This works because molecules collide so often. At sea level a molecule in the air travels on average about 68 nanometers between one collision and the next, a distance called the **mean free path**. In that short distance it shares its momentum with its neighbors, so each small region of gas settles into a state that a few averages describe well. The important quantity is therefore the ratio of the mean free path $$\lambda$$ to the size $$L$$ of the thing we are studying, known as the Knudsen number:

$$\mathrm{Kn} = \frac{\lambda}{L}.$$

For air moving around a fan blade 10 centimeters wide, it is less than one part in a million. As a rough rule, engineers trust the ordinary fluid equations while it stays below about 0.01.

## The level breaks

Now put the disk drives into the formula. For the RAMAC the ratio was about 0.003, well inside the fluid level. For the first flying heads it was about 0.01, right at the edge, for the Winchester about 0.15, and for a gap of 10 nanometers it is close to 7. In that last case a typical molecule crosses from the disk to the head without meeting another molecule. The averages lose their footing, and the textbook equation for a thin film of air, which Osborne Reynolds had derived in 1886, gives wrong answers for the force that holds the head up.

What engineers did next shows how levels are repaired. In 1959 Albert Burgdorfer kept the fluid description but let the air slip along the solid surfaces instead of sticking to them, by an amount that depends on the mean free path. That one number from the level below was not enough for much narrower gaps. In the late 1980s Shigehisa Fukui and Reizo Kaneko went down a level, to the Boltzmann equation, which follows the statistical distribution of molecular velocities. Then they condensed the results into a flow coefficient that depends on the Knudsen number and put it into an equation with the same form as Reynolds's.

Nobody in this story needed to go down to quarks. When the fluid level failed, the repair came from the next level down. That level says where the upper one ends, but a list of molecular positions would not tell a designer what shape to give the slider that carries the head.

## Simon's building

Herbert Simon gave the general form of this idea in 1962, in "The Architecture of Complexity." He described a building that is perfectly insulated from outside. Its rooms are separated by good but imperfect insulation, and each room is divided into cubicles by thin partitions that hardly insulate at all. Start with a different temperature in every cubicle. After a few hours the cubicles in any one room agree, though the rooms still differ. After a few days the whole building is at almost one temperature. Once the first stage is over, one thermometer per room is enough.

Simon called such systems **nearly decomposable**. The connections inside a part are much stronger than the connections between parts, so in the short run each part behaves almost independently, and in the long run each part feels the others only through their averages. In air, the small regions are the rooms and the molecules are the cubicles. The leak between rooms can be ignored for an hour but not for a week.

Levels need not differ in size. A program and the memory chip that holds it occupy the same piece of silicon, but their variables differ: one is described with bytes and addresses, the other with electric charge in tiny capacitors. The level of software rests on a promise that programmers seldom state: a byte keeps its value until something writes to it. The chip keeps this promise by effort. Charge leaks, so every row of cells is refreshed, typically every 64 milliseconds, before the leakage becomes important. Neighboring rows also disturb one another electrically, but only weakly. In Simon's terms, the walls are good and the clock is reset before the heat gets through.

In 2014 Yoongu Kim, Onur Mutlu and their colleagues showed that the walls had become too thin. As manufacturers packed cells closer together, the coupling between rows grew. If a program read the same rows again and again, bits flipped in a neighboring row that it had never touched. As few as 139,000 openings of one row between two refreshes could be enough, and the hardware allowed more than a million. Of 129 memory modules they tested, 110 showed the errors, including every one made in 2012 and 2013. The effect is called Rowhammer. In 2015 Mark Seaborn and Thomas Dullien of Google used it to turn an ordinary user program into one with full control of the machine. Their method exploited no mistake in the operating system's code. In the vocabulary of software, the attack had no explanation.

## Are the levels only ours?

The strongest objection is that all this describes our own weakness. A mind with unlimited memory and speed could follow every molecule and every electron and would never need pressure or bytes. On this view levels are conveniences for slow creatures.

Part of this is right. How much error we accept is our decision, and so is the question we ask. A crash caused by a loop that runs one step too far calls for the software level, while a crash caused by Rowhammer calls for the electrical one. But we do not decide that the mean free path is 68 nanometers, or how strongly two rows of cells are coupled. An unlimited mind that tracked every molecule around the fan blade would still find that a few averages predict their own future there, and that they stop doing so in a gap of 10 nanometers. That is a fact about air. For this reason I am willing to call pressure and bytes real, within a stated range.

The difficulty is that we do not always know the ratio. Gas engineers have the Knudsen number and can compute it before building anything. For a market, a cell or an organization there is often no agreed number that says how strongly the parts leak into one another, so the limits of the level are discovered by crossing them. That happened even with memory chips. When Seaborn and Dullien tried 29 laptops, bits flipped on 15 of them. The same correct program could have been running on all 29, and nothing in its text would have told its author which group a machine belonged to.
