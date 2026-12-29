---
title: "Four Colours Are Enough"
excerpt: "Any flat map can be coloured with four colours so that no two neighbours match. The claim dates from 1852, and its proof needed a computer in 1976."
date: 2026-12-29
permalink: /posts/2026/12/four-colours-are-enough/
tags:
  - mathematics
  - computer-science
  - graph-theory
---

Take a map of the provinces of Turkey and colour it so that no two neighbouring provinces share a colour. There are eighty-one provinces, and some of them have eight or nine neighbours, so it would be reasonable to buy a large box of pencils. Four pencils will do. They will also do for any map you invent, however complicated its borders are.

Three pencils are not enough for Turkey, and one province is all we need to see why. Nevşehir has five neighbours: Niğde, Aksaray, Kırşehir, Yozgat and Kayseri. They form a closed ring around it, each one touching the next, and Kayseri touching Niğde again. Suppose Nevşehir is red. Then nobody in the ring can be red, and with three pencils the ring has to alternate between the other two, say blue and green. Niğde is blue, Aksaray green, Kırşehir blue, Yozgat green, and Kayseri now touches a green province on one side and a blue one on the other. It needs a fourth colour. A ring of six would have worked, because six is even. If you want to try it with your own pencils, the game [Four Colours](/game/four-colours/) has the whole map.

## The small print

The rule has two conditions, and the theorem fails without them.

First, neighbours must share a stretch of border. Meeting at a single point does not count. Otherwise a map cut like a pizza would need a new colour for every slice, since all the slices meet in the middle.

Second, every country must be in one piece. Real countries do not always obey this: Azerbaijan has Nakhchivan, and Russia has Kaliningrad. If distant pieces must have the same colour as the mainland, we can draw five countries that all touch one another by giving them extra pieces wherever a border is missing. Five colours are then needed, and by adding more countries and more pieces we can force as many as we like.

## A question from a student

In 1852 Francis Guthrie was colouring a map of the counties of England when he noticed that four colours were sufficient. He wondered whether this was true of every map. His brother Frederick was studying under Augustus De Morgan in London, and on 23 October he passed the question on. De Morgan could not answer it. He wrote the same day to William Rowan Hamilton in Dublin, who replied that he was not likely to try it soon.

In 1879 Alfred Kempe, a London barrister who had studied mathematics at Cambridge, published a proof. It started from a useful fact: every map contains a country with at most five neighbours. Remove that country, colour the smaller map, then put the country back and find a colour for it. If its neighbours have already used all four colours, some of them must be recoloured first, and Kempe had a clever way of doing this by swapping two colours along a chain of countries.

The proof was accepted for eleven years. Then in 1890 Percy Heawood, a lecturer in Durham, showed that it had a hole. When the country has five neighbours, Kempe sometimes needed two swaps, and the first could spoil the second. Kempe admitted that he could not repair it. Heawood did show that the same method proves five colours are always enough. Between five and four, the question stayed open for another eighty-six years.

## Too many cases for a person

Kenneth Appel and Wolfgang Haken closed it at the University of Illinois in 1976. Their plan was still related to Kempe's. They made a list of nearly two thousand small arrangements of countries and showed two things: every map that could possibly break the rule must contain at least one arrangement from the list, and no arrangement from the list can appear in the smallest map that breaks it. So there is no smallest map that breaks it, and therefore no such map at all.

The second part was done by a computer, and it took more than a thousand hours of machine time. For some years the mathematics department stamped its outgoing mail with the words "four colors suffice". Elsewhere the welcome was mixed. The statement fits in one sentence, and many people had hoped for a proof that would explain it. What they got was a very long check that nobody could repeat by hand.

In the 1990s Neil Robertson, Daniel Sanders, Paul Seymour and Robin Thomas tried to verify the proof, gave up, and decided that it would be more useful to make their own. It was published in 1997. It follows the same idea with a list of 633 arrangements, and it also needs a computer. In 2005 Georges Gonthier, who had worked with Benjamin Werner on part of the project, finished a version in which the proof assistant Coq checks every logical step, including the correctness of the programs. That leaves very little room for a programming mistake, but it does not make the proof any shorter.

## Colouring without a map

For a computer scientist a map is a graph: each country is a dot, and a line joins two dots when the countries share a border. In an exam timetable the dots are exams, a line means that at least one student takes both, and the colours are time slots. In a compiler the dots are values in a program, a line means that both are needed at the same moment, and the colours are the registers of the processor. Gregory Chaitin and his colleagues at IBM built a compiler that assigned registers this way in the early 1980s.

These graphs do not come from flat maps, so the theorem does not protect them. If ten exams each share a student with all the others, they need ten slots. Finding the smallest number of colours for a general graph is a hard problem, and no fast method is known that always gives the right answer. Timetabling programs and compilers usually settle for a good colouring instead of the best one.

Flat maps keep one more surprise. It is easy to find out whether two colours are enough: colour one country, let its neighbours take the other colour, and continue until the map is finished or two neighbours clash. With four colours there is nothing to ask, because the answer is always yes. Three is the difficult number. Deciding whether an arbitrary flat map can be coloured with three pencils is NP-complete, which puts it among the hard problems that nobody knows how to solve quickly. For Turkey we were lucky, because Nevşehir settled the question.

**Sources:** [J. J. O'Connor and E. F. Robertson, "The four colour theorem", MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/The_four_colour_theorem/); [N. Robertson, D. P. Sanders, P. Seymour and R. Thomas, "The Four Color Theorem"](https://thomas.math.gatech.edu/FC/fourcolor.html); [G. Gonthier, "A computer-checked proof of the Four Colour Theorem"](https://www.cl.cam.ac.uk/~lp15/Pages/4colproof.pdf); [R. Wilson, "Four colours suffice", University of Illinois, 2017](https://math.illinois.edu/system/files/inline-files/wilson-slides-11-2-17.pdf); [G. J. Chaitin, "Register Allocation & Spilling via Graph Coloring" (1982)](https://web.eecs.umich.edu/~mahlke/courses/583w23/reading/chaitin82.pdf); [M. R. Garey, D. S. Johnson and L. Stockmeyer, "Some simplified NP-complete graph problems", *Theoretical Computer Science* 1 (1976)](https://doi.org/10.1016/0304-3975%2876%2990059-1).
