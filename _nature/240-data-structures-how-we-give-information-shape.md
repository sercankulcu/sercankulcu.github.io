---
title: 'Data Structures: How We Give Information Shape'
date: 2026-02-06
description: "Stacks, heaps, hash tables, B-trees and graphs show a data structure as a bet on future work, paid in advance, whose shape also carries meaning."
permalink: /nature/240-data-structures-how-we-give-information-shape/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 240
tags:
   - data-structures
   - representation
   - algorithms
   - abstraction
   - information
---

Information has no single natural shape inside a computer. We choose one. The same collection of values can be laid out as an array, a linked list, a tree, a graph or a hash table, and these choices are called **data structures**. [The previous essay](/nature/239-abstraction-and-representation/) argued in general that representation decides what is easy. This one looks at the most concrete case of that idea and suggests a way to think about it: a data structure is a decision about future work, made in advance. Organising data now makes some later operations cheap and others expensive, so a data structure is less a container than a bet on how the data will be used.

## Computation Paid in Advance

A data structure is an organised representation of data together with the operations that rely on that organisation. Store the values $$10,20,30,40$$ in an array and they sit in numbered positions, so the element $$A[i]$$ can be reached directly. Store them in a linked list and each value points to the next, so reaching the third element means walking past the first two, but inserting a new value at a known place only means changing a couple of pointers. The values are identical. What differs is which questions have already been partly answered by the layout.

This is why there is no best data structure, only a best one for a given workload. The right question is which operations will happen, how often, and under what limits of memory and time. A database index makes the point clearly. It duplicates information that already exists in the table, which wastes space, but it makes searching fast because part of the search has been done ahead of time. Caches, precomputed tables and hash tables all trade memory for time in the same way. Minimal storage is not always the goal. An index is computation paid for in advance.

The same idea explains the ties between data structures and algorithms, which Niklaus Wirth summed up in the title of his 1976 book *Algorithms + Data Structures = Programs*. The performance of an algorithm often depends on the structure under it. Dijkstra's shortest-path algorithm repeatedly removes the closest unvisited vertex, and with a binary heap as its priority queue it runs in about $$O((n+m)\log n)$$ time, while the Fibonacci heap of Fredman and Tarjan (1984) brings that down to $$O(m + n\log n)$$. The algorithm is the same, and the cost changes with the structure. Kruskal's minimum spanning tree algorithm depends in the same way on union-find, a structure for keeping track of disjoint groups that answers "are these two in the same group?" and "merge these groups" almost in constant time.

## A Small Vocabulary of Shapes

Abstract data types describe behaviour without fixing the layout, so the familiar types are best understood by the rule each one enforces. A stack is **last in, first out**, like a pile of plates. That one rule organises function calls, undo histories, expression evaluation and depth-first search. A queue is **first in, first out**, like a line of customers, and it appears wherever order means fairness or time: scheduling, buffering, message systems and breadth-first search. A priority queue releases the most urgent item instead of the oldest, which schedulers, pathfinding and simulations need, and it is usually built as a heap, a tree in which every parent is no larger than its children (for a min-heap), so the minimum is always at the top. Sets store distinct elements and answer membership questions, maps associate keys with values, such as a student ID with a student record or a word with its frequency, and both can be built from hash tables, balanced trees or, for small universes, bit vectors.

Trees make hierarchy explicit, as in file systems, organisation charts and the syntax trees a compiler builds. A binary search tree keeps smaller values on the left and larger on the right, so a search can discard half the remaining tree at each step. That only works if the tree stays balanced. A balanced tree has height about $$O(\log n)$$, while one built from already sorted input degenerates into a chain of height $$O(n)$$, no better than a list. AVL trees (1962) and red-black trees (1978) solve this by checking invariants after each change and rotating nodes to restore balance. They spend a little effort on every update to guarantee efficiency later, which is again computation paid in advance. A trie organises strings by shared prefixes, so that "car", "card" and "care" share a path and finding every word with a given prefix becomes fast.

A hash table turns a key into a position with a hash function and achieves average lookup close to $$O(1)$$ under reasonable assumptions. That speed comes with a new failure mode: two keys can land in the same place. Collisions must be handled by chaining or open addressing, and a poor hash function, or an attacker who chooses keys on purpose, can make a hash table slow. Every representation brings its own ways of going wrong.

Graphs, finally, represent arbitrary relationships, with cycles, multiple paths and dense connections that trees do not allow. Roads, social networks, web links, software dependencies and protein interactions are all naturally graphs. An adjacency matrix for n vertices uses about $$O(n^2)$$ space and answers "is there an edge between these two?" instantly. An adjacency list uses about $$O(n+m)$$ space for m edges, which is far less for sparse graphs. The structure should match the density of the data.

## Shape Meets Hardware

Textbook analysis counts operations, but real machines do not treat all memory equally. Registers, several levels of cache, main memory and storage differ in access time by orders of magnitude, and programs tend to reuse recent data and touch nearby addresses. Structures that respect this locality can beat alternatives with the same asymptotic complexity. An array scanned in order is usually much faster than a linked list holding the same values, because the array's elements sit next to each other and arrive in the cache together, while the list's nodes may be scattered across memory. Asymptotic complexity is not the whole story.

B-trees, introduced by Rudolf Bayer and Edward McCreight in 1972, are the classic example of a structure shaped by hardware. Disks and other storage devices read data in large blocks, so instead of a binary tree with two children per node, a B-tree packs hundreds of keys into each node, one block each. The tree becomes very shallow, a lookup touches only a few blocks, and that is why databases and file systems still rely on B-trees and their variants.

Time and concurrency add further dimensions. A persistent data structure keeps its earlier versions after each change, which suits functional programming, version control and undo systems: the structure records its own history. Immutable data, which is never modified but replaced by new versions, makes reasoning and concurrent access simpler. When several threads share a mutable structure, its design must also include locks, atomic operations and protection against race conditions, so a data structure becomes a coordination protocol. At network scale, data is spread across machines, and the design now includes partitioning, replication and a choice of consistency model. Physical location becomes part of logical design.

## Structure Carries Meaning

Shape is also a set of rules about what is allowed. A tree forbids cycles, a set forbids duplicates and a queue enforces order. Store the same names in a list, in an organisation tree and in a social graph, and the elements are identical but the relationships say different things: a sequence, a chain of command, a web of friendships. Part of the meaning lives in the structure, not in the data.

At the largest scale this structure is a database schema, which fixes the tables, fields, relationships and constraints through which an organisation sees its information. When software defines categories such as user, administrator, customer and order, it makes commitments about what exists in its world. Real systems change, and a schema that fitted yesterday's assumptions can become a burden, because changing representation late is expensive. Early structural choices create path dependence. Modern AI has not escaped this either. It runs on tensors, graphs and vector databases, and the chosen structure still decides which operations scale, even when the model learns its own features.

It is tempting to see data structures everywhere in nature: DNA is a sequence, proteins fold into spatial structures, and neurons form a graph. The comparison is useful only when we say what computation the structure supports, which brings the question back to the main point. Information is never neutral to computation. How we organise it decides what can be done with it cheaply, what can be done at all, and what it means.
