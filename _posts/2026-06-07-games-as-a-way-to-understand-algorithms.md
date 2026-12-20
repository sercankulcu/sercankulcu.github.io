---
title: 'Games as a Way to Understand Algorithms'
excerpt: "Pathfinding, game trees, randomness and scoring: the algorithms hidden inside games, and why playing them makes computer science easier to learn."
date: 2026-06-07
permalink: /posts/2026/06/games-as-a-way-to-understand-algorithms/
tags:
  - gaming
  - algorithms
  - education
  - programming
---

Games are full of algorithms, but we rarely notice them because we are busy trying to win. A path has to be found. An opponent has to decide what to do. A score has to be updated. Behind many small game actions is a computer science problem that has a real name and a real solution.

This is one reason I find games useful as teaching tools. The algorithm is not abstract — it is doing something you can watch.

## Pathfinding in games

Breadth-first search (BFS) visits nodes level by level, guaranteeing the shortest path in terms of number of steps. Placed inside a grid maze — walls, open cells, a start position, and a goal — it becomes immediately concrete. The frontier expands outward from the start in all reachable directions simultaneously, like water spreading across the floor. When it reaches the goal, the shortest path is the one it took to get there.

The same search on a weighted graph is Dijkstra's algorithm; the [Dijkstra simulator](/files/data_structures/slides/Chapter_14_Dijkstras_Algorithm_Simulator.html) from my Data Structures course shows it settling one vertex at a time.

A* (A-star) extends Dijkstra's algorithm with a heuristic — a function that estimates how far each cell still is from the goal. On a grid where you can only move up, down, left and right, the usual choice is the Manhattan distance: the number of rows plus the number of columns between the cell and the goal. A* always expands the cell with the smallest sum of "cost so far" and "estimated cost left", so it heads towards the goal instead of spreading evenly in every direction. In a large open map it looks at far fewer cells than BFS.

The heuristic decides whether the answer is still the shortest path. If it never overestimates the real remaining distance (an admissible heuristic), A* is guaranteed to find a shortest path. Manhattan distance on a four-direction grid is admissible, because no path can be shorter than it. If the estimate is sometimes too high, A* usually runs faster but may return a path that is longer than necessary. Many games accept that trade, because an enemy that moves at once on a good path looks better than one that waits for the perfect path.

Video games use A* and its variants for enemy navigation: moving around obstacles and finding a route from an enemy to the player in a map that keeps changing. What looks like a smart enemy on screen is usually this textbook algorithm running many times per second.

## Decision-making and minimax

Two-player zero-sum games — chess, checkers, tic-tac-toe — have a natural algorithmic structure: one player tries to maximize their advantage, the other tries to minimize it. The minimax algorithm searches the game tree, evaluating positions at the leaves and propagating values up: at nodes where the maximizing player acts, take the maximum of children; at nodes where the minimizing player acts, take the minimum.

You can play against a computer opponent that searches ahead in this way in [Tic-Tac-Toe](/game/tic-tac-toe/) and [Connect Four](/game/connect-four/) on this site.

Alpha-beta pruning eliminates branches of the tree that cannot affect the result — if we already know the maximizing player can guarantee a score of 5, we can stop examining a subtree where the minimizing player can force the value below 5. Alpha-beta allows the same minimax decision while examining far fewer nodes — with the best move ordering, roughly the square root of the full tree, which means it can search about twice as deep in the same time.

Tic-tac-toe is small enough to search completely: there are 255,168 possible games, and a program can check all of them in a fraction of a second. That is why a minimax player never loses at it. Chess is far too large for this, and there the program must stop at some depth and use an evaluation function to guess how good a position is.

A student who has played tic-tac-toe and then implements minimax for it discovers immediately that the algorithm is mechanical — it does not "understand" the game. It just searches. The idea that strong play can come from search rather than understanding is one of the foundational ideas of the field. IBM's Deep Blue, which beat Garry Kasparov in 1997, was at its core a very fast alpha-beta search on special hardware, evaluating around 200 million positions per second. Games make that idea concrete.

## Randomness and probability in games

Games with randomness — dice, card draws, random enemy spawns — require reasoning about probability rather than fixed outcomes. The basic tool is expected value. Suppose a risky action gives 100 points with probability 30% and 10 points with probability 70%. Its expected value is 0.3 × 100 + 0.7 × 10 = 37 points. A safe action that always gives 30 points is worse on average, but it never leaves you with only 10, and whether that matters depends on the situation in the game.

This is directly the same question as in decision theory and reinforcement learning. Games that force this kind of decision — do I take the risky chance or the safe path? — give students an intuition for probability and expected value that pure calculation problems rarely provide, because the decision has a consequence they feel when it goes wrong.

## Programming a game to teach algorithms

Implementing a game is algorithmically dense in ways that are invisible from the player side. Consider tic-tac-toe:

- Representing the board state (array, bitmask, or object)
- Validating that a move is legal (checking the cell is empty)
- Detecting a win (checking rows, columns, and diagonals)
- Generating all legal next moves from a position
- Implementing minimax to make the computer play optimally

Each of these is a small algorithm problem. Together they are a complete programming project. The student who implements all of them has practiced data representation, loop design, recursion, and basic game tree search — connected by a context that makes the relationship between input and output immediately visible.

Games make failure normal. A wrong move has an immediate and reversible consequence. That is a healthier feeling for learning than answers that are graded as correct or incorrect once, after the thinking is done.

More games are collected on the [games page](/games/), and the ideas behind them are taught in my [Algorithms](/teaching/algorithms/?lang=en) and [Algorithmic Game Theory](/teaching/algorithmic-game-theory/?lang=en) courses.
