---
title: 'Computational Thinking'
date: 2026-02-04
description: "Beyond decomposition and abstraction, computational thinking asks what stays true and what grows with scale, shown with the cut chessboard and Goodhart's law."
permalink: /nature/238-computational-thinking/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 238
tags:
   - computer-science
   - problem-solving
   - abstraction
   - algorithms
   - levels
---

Computer science is not only a collection of technologies. It is also a way of structuring problems. **Computational thinking** is the habit of turning a messy situation into a form that can be represented, analysed, automated and solved systematically. Seymour Papert used the phrase in *Mindstorms* in 1980, and Jeannette Wing made it widely known in a short 2006 essay arguing that it is a basic skill for everyone, not only for programmers.

Descriptions of computational thinking usually list four ingredients: decomposition, pattern recognition, abstraction and algorithms. The list is correct, but it is also a little disappointing, because good engineers, lawyers and cooks already break problems into parts and spot patterns. My claim in this essay is that the distinctive part lies elsewhere, in two questions that computing forces on anyone who takes it seriously: *what stays true while the process runs?* and *what happens when the input gets much bigger?* Both are easy to state and surprisingly powerful.

## The Familiar Moves

The familiar moves still matter, so it is worth seeing them briefly. Building a search engine is far too large to attack as one problem, but it divides into crawling the web, indexing pages, ranking results, answering queries and presenting them. Each piece states its inputs, outputs and guarantees, and modular design starts there. A poor division produces tangled dependencies; a good one follows the natural joints of the problem, and finding those joints is a skill, not a procedure.

Once a problem is in pieces, repeated structure appears. Sorting students by score, books by title and files by size look like three tasks, but they are one operation, sorting under a comparison rule, applied three times. A good abstraction keeps the structure a question needs and drops the rest: a road map turned into a graph keeps junctions and distances and forgets road width, which is fine for shortest routes and useless for planning a lorry's route under low bridges. The right representation often makes a problem solvable with tools that already exist. A maze becomes a graph and breadth-first search finds the shortest way out; assigning workers to jobs becomes matching in a bipartite graph; games, workflows and network protocols become states and transitions to be searched. [Abstraction and representation](/nature/239-abstraction-and-representation/) do most of the work before any algorithm is written.

## What Stays True

The first distinctive question is about **invariants**: properties that every step of a process preserves. A programmer uses them constantly without the name. In insertion sort, the part of the list already processed is always sorted; in a bank system, the total of all balances changes only through deposits and withdrawals. If you can name the invariant, you can often prove the process correct without running it.

The power of the idea shows best in a problem where search is hopeless. Take a chessboard and remove two diagonally opposite corner squares, leaving 62 squares. Can you cover the rest exactly with 31 dominoes, each covering two neighbouring squares? Trying arrangements gets nowhere, since there are far too many to check by hand. The invariant settles it in three sentences. Every domino covers one black and one white square, whatever its position. Opposite corners of a chessboard have the same colour, so the cut board has 32 squares of one colour and 30 of the other. Any set of dominoes covers equal numbers of each colour, so no covering exists. This old puzzle, made famous by Martin Gardner, contains the whole method: instead of following the process, find what it cannot change.

The same habit appears in software testing as attention to edge cases: empty input, a single element, duplicates, the largest allowed size. Edge cases are where hidden invariants break. Testing samples behaviour and can find bugs, but unless every possible input can be tried, it cannot prove correctness for all of them, which is why good practice combines tests with the kind of reasoning the chessboard shows. It also explains why a **specification** comes first. Without a precise statement of what the process must preserve and produce, "correct" has no meaning.

## What Happens at Scale

The second question is about growth. Suppose you want to check a list of names for duplicates by comparing every name with every other. For 1,000 names that is $$\frac{1000 \times 999}{2}$$, just under half a million comparisons, which a laptop does instantly. For a million names it is about $$5 \times 10^{11}$$ comparisons, which can take from many minutes to hours. Sorting the list first and comparing only neighbours needs roughly $$n \log n$$ steps, about twenty million for a million names. The two methods give the same answer, and on small inputs nobody could tell them apart. Computational thinking treats this difference as part of the problem, not an afterthought.

When an exact solution is too expensive, the next questions follow naturally: what approximation is acceptable, can its error be measured, will a heuristic or random sampling do? Splitting work across many processors helps with scale but creates new problems of synchronisation and communication, and in a distributed system no node has a global view. Not all the workers need be machines either. Labelling and citizen-science projects divide tasks between people and computers according to what each does best.

These two questions travel well outside computing. Someone planning a wedding with three hundred guests faces a scale problem that a dinner for six does not, and an accountant checking that the books balance is checking an invariant. Programming is one way to express such thinking, but the thinking begins earlier, in how a problem is represented.

## When Formalising Goes Wrong

The strength of computational thinking is simplification, and that is also its danger. A formal model can make a situation look cleaner than it is, quietly leaving out ambiguous values, changing goals and things nobody measured.

Optimisation adds a second problem: once a measure becomes an objective, people and systems adapt to it. The economist Charles Goodhart observed this in 1975 about monetary targets, and the anthropologist Marilyn Strathern later gave it its common form: when a measure becomes a target, it ceases to be a good measure. A hospital judged only on waiting times, or a recommendation system judged only on clicks, may improve the number while making the real situation worse. Seen through this essay's lens, Goodhart's law is a failure of invariants. The designers assumed that the measure and the real goal would stay tied together while the system adapted, and that assumption was exactly the property the system did not preserve.

Encoding any decision also forces choices about what counts as success, risk or fairness, and these are not purely technical questions. A formal system inherits the values written into its specification, whether anyone noticed them or not. Computational thinking at its best asks what must stay true and what grows with scale, and it applies the first question to its own models too, so that the person using it remembers what each simplification removed.
