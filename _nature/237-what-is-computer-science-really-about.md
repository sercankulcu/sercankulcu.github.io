---
title: 'What Is Computer Science Really About?'
date: 2026-02-03
description: "Computer science studies computation, not machines, as Dijkstra's shortest-path algorithm shows on its way from a proof to network routing and navigation apps."
permalink: /nature/237-what-is-computer-science-really-about/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 237
tags:
   - computer-science
   - computation
   - algorithms
   - abstraction
   - information
---

Computer science is not mainly the study of computers. That sounds strange, since the name says otherwise, but astronomy is not mainly the study of telescopes and biology is not mainly the study of microscopes either. Computers are the tools and the physical realisations. What computer science studies is more abstract: computation, information, representation and algorithmic processes. This essay tries to say what that means, follows one idea through the field to show it, and ends with the definition I find most useful.

## The Telescope Line

The comparison with astronomy is usually quoted as "Computer science is no more about computers than astronomy is about telescopes" and credited to Edsger Dijkstra. The attribution is doubtful. No one has found the sentence in Dijkstra's large body of writing. The wording has been traced to a 1993 article by Michael Fellows and Ian Parberry in *Computing Research News*, and similar analogies appear in textbooks from the late 1960s and early 1970s. Still, the point is sound whoever made it.

The clearest evidence is that the same algorithm can run on very different machines. Computers have been built from mechanical parts, relays, vacuum tubes and silicon, and a sorting procedure behaves the same way on all of them. The history points the same way. Alan Turing defined his abstract machine in 1936, years before any electronic computer existed, and the field grew out of logic and mathematics as much as out of electrical engineering. The concepts came first and the hardware revolution came later.

## Possibility and Impossibility

At the centre are algorithms. For any task, computer science asks whether an algorithm for it exists, whether a given one is correct, how efficient it is, and whether it can be improved. Algorithms work on representations, so the field also studies data structures and encodings, because the way information is shaped decides which operations are easy.

What makes computer science unusual is that it studies impossibility as carefully as possibility. Computability theory asks what any algorithm can compute at all, and the halting problem shows that some tasks cannot be solved in principle. Complexity theory then asks how much time, memory or randomness the solvable problems need. Few engineering subjects contain theorems proving that certain machines can never be built. These limits are not academic either. Modern cryptography builds systems in which some operations are easy for authorised users and believed to be hard for attackers, so a hardness assumption becomes a security guarantee. Formal verification treats programs as mathematical objects and correctness as something to prove, and security research adds a harder standard still: a system must keep working when someone actively tries to break its assumptions.

## One Algorithm Across the Field

A list of subfields, from operating systems to graphics, says little about what holds them together. It is more revealing to follow a single idea through them. In 1956 Dijkstra, sitting at a café in Amsterdam, worked out in about twenty minutes a method for finding the shortest route between two points in a network. He published it in 1959, and he first demonstrated it on the ARMAC computer with a simplified map of 64 Dutch cities, chosen so that a city could be coded in six bits.

The algorithm itself belongs to the theory of algorithms: it grows a region of settled nodes outward from the start, always settling the closest unsettled node next, and a short proof shows that this greedy choice is never wrong when distances are non-negative. How fast it runs depends on a data structure, the priority queue that keeps track of the next candidate, and much later work on better heaps made it faster on large graphs. The same procedure, with nodes as routers and edges as links, is the core of the OSPF routing protocol, which many large networks use to decide where packets go. There it meets distributed systems: each router runs the algorithm on its own copy of the network map, and the engineering problem becomes keeping those copies consistent when links fail. A navigation app on a phone runs a descendant of the same idea, wrapped in a user interface that has to show the result to a driver in a second.

One twenty-minute idea thus touches proofs, data structures, networks, distributed systems and human–computer interaction. The outward-facing parts of the field work the same way. Machine learning replaces hand-written rules with a function learned from data, robotics joins computation to sensing and movement, and scientific computing models climate and molecules that cannot be solved on paper, yet each rests on algorithms and representations of this kind. What unites them is not the machine but the abstraction: a graph that can stand for Dutch cities, routers or streets, and a procedure that works on all of them. Much of the field's power comes from finding the representation that lets one solution serve many problems, and much of its craft lies in the layers, from transistors to instruction sets to operating systems to applications, that let each person work without thinking about everything below.

## What Kind of Science?

Is computer science mathematics? Dijkstra's correctness proof is pure mathematics. Is it engineering? A routing protocol must work, scale and survive failure. Is it a natural science? Some areas study networks, users and learning systems empirically, but its central objects are usually artificial. Herbert Simon offered a better category in *The Sciences of the Artificial* (1969): fields that study designed systems. Their objects are created, yet their behaviour must often be discovered rather than simply chosen. A large program can surprise its own author, and the internet shows global behaviour that nobody wrote into any one router.

People inside the field have defined it in several ways. In 1967 Allen Newell, Alan Perlis and Simon wrote in a letter to *Science* that computer science is the study of computers and the phenomena surrounding them, which is honest but makes the field sound like a study of telescopes after all. Donald Knuth preferred "the study of algorithms", which captures the core but leaves out much of systems and human factors. A 1989 report led by Peter Denning, "Computing as a Discipline", put the question I find most useful: what can be automated, and what can be automated efficiently? That question explains why impossibility theorems and routing protocols belong in the same department. Both are answers to it, one negative and one positive. Computers matter because they make the answers physical, but they are the telescope, not the sky.
