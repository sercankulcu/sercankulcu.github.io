---
title: 'Search, Problem Solving, and Planning'
date: 2026-03-16
description: "State spaces, A* search, admissible heuristics, STRIPS planning, Markov decision processes and local search present problem solving as guided search."
permalink: /nature/278-search-problem-solving-and-planning/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 278
tags:
   - search
   - problem-solving
   - planning
   - artificial-intelligence
---

Many intelligent tasks can be reframed as a single question: which sequence of actions leads from here to the goal? Solving a puzzle, finding a route across a city, proving a theorem and scheduling exams all fit this shape. Early AI researchers saw this and made search, problem solving and planning the foundation of the field. The ideas they developed are still at work inside route planners, game engines and modern AI agents.

## Problems as Spaces

The first step is to describe the problem as a **state space**. Each state is a possible situation, such as one arrangement of tiles in a sliding puzzle. The **initial state** is where the agent starts, the **goal state** is the one that satisfies the objective, such as the completed puzzle, and **operators** are the actions that turn one state into another. Seen this way, the state space is a graph whose nodes are states and whose edges are actions, and problem solving becomes pathfinding. Actions may have different costs, measured in distance, time or energy, and then the best solution is the path with the lowest total cost.

The simplest strategies explore this graph blindly. Breadth-first search examines all states one step away, then all states two steps away, and so on. When every step costs the same, it finds a shortest path, and with a finite number of choices at each state it always finds a solution if one exists. Its weakness is memory, since it must remember the whole frontier. Depth-first search follows one branch as far as it goes before backing up. It needs little memory but can waste a long time deep in an irrelevant part of the space. Uniform-cost search, which always expands the cheapest path found so far, extends breadth-first search to actions with different costs and still finds an optimal path. Iterative deepening runs depth-limited searches with increasing limits, combining the low memory of depth-first search with the completeness of breadth-first search, and it became a standard tool in game programs. When both the start and the goal are known, bidirectional search can work from both ends until the two frontiers meet, which roughly halves the depth each side must explore.

All blind methods hit the same wall. If each state offers $$b$$ possible actions and a solution lies $$d$$ steps away, the number of possible paths grows roughly like

$$
b^d
$$

This is exponential growth. Even the small 8-puzzle has 181,440 reachable arrangements, and its larger cousin, the 15-puzzle, has more than ten trillion. The central difficulty of search is therefore not generating possibilities but avoiding most of them. That requires guidance.

## Heuristics: Knowing Where Not to Look

A **heuristic** is an estimate of how promising a state is, usually of how far it is from the goal, written $$h(n)$$. Greedy best-first search always expands the state that looks closest to the goal. It is often fast, but it can be lured down an attractive path that turns out to be long, so it does not guarantee the best solution.

The A* algorithm, published in 1968 by Peter Hart, Nils Nilsson and Bertram Raphael at the Stanford Research Institute as part of the Shakey robot project, fixes this by combining the cost already paid with the estimated cost still to come:

$$
f(n)=g(n)+h(n)
$$

Here $$g(n)$$ is the cost from the start to state $$n$$ and $$h(n)$$ is the estimated cost from $$n$$ to the goal. If the heuristic is **admissible**, meaning it never overestimates the true remaining cost, A* is guaranteed to find an optimal solution under standard conditions. A stronger property, **consistency**, requires that for every action leading from $$n$$ to $$n'$$ with cost $$c(n,n')$$,

$$
h(n)\leq c(n,n')+h(n')
$$

so the estimate never drops by more than the cost of a step. This keeps the estimates coherent along every edge and makes A* simpler and more efficient.

The 8-puzzle shows why the quality of a heuristic matters. One simple heuristic counts the tiles that are out of place. A better one adds up the Manhattan distance of each tile, the number of horizontal and vertical moves it would need if the other tiles were not in the way. Both are admissible, but the second is closer to the truth, so A* using it explores far fewer states. Knowledge turns brute force into directed exploration. A heuristic is, in a sense, compressed knowledge about where not to look.

The representation of the problem matters even more. The same real-world problem can produce a small, well-shaped search space or an impossible one, depending on how states and actions are described. Abstraction helps too: to travel from Istanbul to Ankara, you first decide on the city-to-city route and only later worry about individual streets. Breaking a goal into subgoals in this way, called hierarchical planning, is something humans do constantly. Allen Newell and Herbert Simon built an early version into their **means–ends analysis**: compare the current state with the goal, find the most important difference, and choose an operator that reduces it. Their General Problem Solver applied this strategy across domains. It was historically important, but its generality was limited by how problems were represented and by the knowledge it lacked.

## Planning

Search asks which state to explore next; planning asks which sequence of actions to carry out. The two overlap, but planning usually relies on an explicit model of what actions do. Classical planning assumes a known world, deterministic actions and discrete states. Real environments break all three assumptions, but the formal model is still the foundation.

The STRIPS language, developed by Richard Fikes and Nils Nilsson in 1971, again for Shakey, describes each action by its preconditions and its effects. An action can be applied only when its preconditions hold, and applying it adds and deletes specific facts. In a world of blocks, the action PickUp(BlockA) might require that the hand is empty and nothing is on top of BlockA. Its effects are that the robot is holding BlockA and BlockA is no longer on the table. With actions described this way, a computer can search for plans automatically. The format also offers a practical answer to the frame problem from the history of AI: everything not listed among the effects is assumed to stay the same. Partial-order planning adds flexibility by fixing only the orderings that really matter, so a plan can say that the paint must be bought before the wall is painted without deciding when to buy the brushes.

Real agents rarely know exactly what their actions will do. A **Markov decision process**, or MDP, describes sequential decisions under uncertainty with states, actions, transition probabilities and rewards. Its solution is not a single plan but a **policy**, a rule that chooses an action for every state:

$$
\pi(s)=a
$$

A policy adapts to whatever state the agent actually ends up in. When the agent cannot even see the true state, it must keep a probability distribution over the states it might be in, which leads to partially observable MDPs, or POMDPs. Planning then combines inference with control. Simpler forms of the same idea appear as contingency plans ("if X happens, do A; if Y happens, do B") and as replanning, where the agent acts, observes the result and plans again because the world has changed. In robotics and games an agent often has to act before its search finishes, so real-time algorithms interleave thinking with acting.

## Search Beyond Paths

Some problems are better described as variables that must be given values under constraints. Timetabling, scheduling and Sudoku are typical **constraint satisfaction problems**. Solvers assign values one at a time and backtrack when a partial assignment breaks a constraint. They become much faster with constraint propagation, which removes impossible values early instead of waiting for a contradiction. In Sudoku, placing a 5 immediately rules out 5 for every other cell in its row, column and box. Good choices about which variable to assign next matter enormously. Much of intelligence here means eliminating impossible branches before exploring them.

In other problems only the final answer matters, not the path to it. Local search moves from one complete candidate solution to a neighbouring one. Hill climbing always moves to a better neighbour; it is simple but can get stuck on a local optimum, a solution better than everything nearby but worse than something far away. Simulated annealing, introduced by Scott Kirkpatrick and colleagues in 1983 and named after the slow cooling of metals, sometimes accepts worse moves early on and becomes stricter over time, which lets it escape such traps. Genetic algorithms, developed by John Holland in the 1960s and 1970s, keep a population of candidates and improve it through variation and selection. Beam search keeps only a fixed number of the most promising partial candidates at each step, giving up completeness for speed, and it is widely used for generating sequences such as translations.

The same framework reaches far. Theorem proving is search through possible derivations, where logic supplies the legal moves and heuristics choose which to try. Parsing a sentence is search through possible grammatical structures, with ambiguity creating branches and context choosing between them. Scientific discovery can loosely be described as search through hypotheses, experiments and models, although there representation and creativity matter so much that search alone explains little.

Modern AI often combines learned models with explicit search. Monte Carlo Tree Search, developed around 2006, estimates the value of moves by playing out many simulated games and balances exploring untried moves against exploiting good ones. It became famous through AlphaGo, where neural networks estimated the value of positions and suggested promising moves, and the tree search used those estimates to decide. Learning supplies the heuristics; search supplies the deliberation.

Search alone is not intelligence. Enumerating every possibility can solve small problems, but intelligent problem solving depends on representing states well, estimating which directions are promising, pruning alternatives and revising plans when the world changes. Planning turns a model of the world into action directed at the future, and in that sense it is a central part of agency. Much of what we call intelligence is search under severe limits, and games, with their clear rules, explicit goals and measurable success, became the natural place to test it.
