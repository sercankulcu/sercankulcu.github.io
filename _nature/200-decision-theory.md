---
title: 'Decision Theory'
date: 2025-12-28
description: "A stocks, bonds and cash table shows maximin, minimax regret and expected utility choosing differently, followed by Newcomb's problem and human biases."
permalink: /nature/200-decision-theory/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 200
tags:
   - decision-making
   - rationality
   - uncertainty
   - probability
---

Reasoning often ends with a decision: which action to take, which risk to accept, which outcome matters more. **Decision theory** studies rational choice when the outcome of an action depends on facts we do not control. It draws on logic, probability, economics, psychology and artificial intelligence. The piece on probability introduced expected value and the difference between risk and uncertainty; this one looks at how those ideas become rules for choosing, where the rules disagree, and how real people depart from all of them.

## The Shape of a Decision

A decision problem has four parts: the actions available, the possible states of the world, the outcome each action produces in each state, and the agent's preferences over outcomes. These can be laid out in a table. Suppose you have money to place for a year and three choices: stocks, bonds or cash. The economy may boom or slip into a bust. Measuring outcomes in units of gain, the table might look like this:

| | Boom | Bust |
|---|---|---|
| Stocks | 100 | −40 |
| Bonds | 45 | 10 |
| Cash | 20 | 20 |

Decision theory asks how to choose a row when you do not know which column you are in. Different rules give different answers, and the example is chosen so that they do.

## Rules Without Probabilities

Some rules need no probabilities at all. The first is **dominance**: if one action is at least as good as another in every state and better in at least one, the worse action should be rejected. Here no row dominates another, so dominance does not settle the question.

**Maximin** looks at each action's worst outcome and picks the action whose worst case is best. The worst cases are −40, 10 and 20, so maximin chooses cash. It protects against disaster, but it would also refuse a gamble with a tiny chance of a small loss and a huge chance of a large gain, which is overly cautious. **Maximax** is the opposite: it picks the best possible upside, here stocks with 100, and ignores the downside completely.

**Minimax regret**, proposed by Leonard Savage in 1951, measures the regret of an outcome as the gap between what you got and the best you could have got in that state. In a boom the best is 100, so the regret is 0 for stocks, 55 for bonds and 80 for cash. In a bust the best is 20, so the regret is 60 for stocks, 10 for bonds and 0 for cash. The largest regrets are 60, 55 and 80, and the rule picks the smallest: bonds. Three reasonable rules have chosen three different actions. Without probabilities, "rational choice" in this table has no single answer.

## Expected Utility

If the agent can attach probabilities, the standard rule is to maximize **expected utility**. If action $$A$$ can produce outcomes $$o_i$$ with probabilities $$p_i$$, then

$$
EU(A)=\sum_i p_i U(o_i)
$$

A utility function assigns numbers to outcomes according to preference. Utility is not money and not happiness; it is a formal representation of what the agent prefers. If we treat the table's numbers as utilities and give boom and bust equal probability, stocks score 30, bonds 27.5 and cash 20, so expected utility chooses stocks.

The difference between money and utility matters. A gamble with a 50% chance of 100 dollars and a 50% chance of nothing has an expected value of 50 dollars, but many people would rather have 50 dollars for certain. A **risk-averse** agent like this has a concave utility function: each extra dollar adds less utility than the one before, so 100 dollars is worth less than twice 50 dollars. A risk-seeking agent has the opposite shape. Utility lets decision theory separate the objective outcomes from the agent's attitude toward risk.

Why should a rational agent maximize expected utility at all? John von Neumann and Oskar Morgenstern answered in the 1947 edition of *Theory of Games and Economic Behavior*. If an agent's preferences over gambles satisfy a few axioms (completeness, transitivity, continuity and independence), then there is a utility function such that the agent always prefers the gamble with higher expected utility. Completeness means any two options can be compared. Transitivity means that if A is preferred to B and B to C, then A is preferred to C. An agent with cyclic preferences, A over B, B over C and C over A, can be led around the cycle and charged a small fee at each step, the so-called money pump. Leonard Savage's *The Foundations of Statistics* (1954) went further: from coherent preferences alone one can derive both a utility function and subjective probabilities, which ties Bayesian belief to rational choice.

The axioms have been challenged. In 1953 Maurice Allais described pairs of gambles where most people's choices violate the independence axiom, and in 1961 Daniel Ellsberg showed that people prefer bets with known probabilities to bets with unknown ones, even when this cannot be squared with any single probability assignment. Ellsberg's result gives Knight's distinction between risk and uncertainty a sharp form. When probabilities are unclear, as in long-term climate or technology planning, agents often fall back on robust strategies, ranges of probabilities and scenarios rather than a single expected value.

## What Information Is Worth

Decision theory can put a price on information. Go back to the table with equal probabilities. Without further information the best choice is stocks, with expected utility 30. Now imagine a perfectly reliable forecast that reveals the state before you choose. In a boom you would pick stocks and get 100; in a bust you would pick cash and get 20. Since each forecast is equally likely, your expected utility with the forecast is 60. The **expected value of perfect information** is the difference, 60 − 30 = 30. You should pay up to 30 units for the forecast and no more.

Real information is imperfect. A diagnostic test or an economic indicator changes probabilities instead of revealing the state, and its value depends on its accuracy, its cost, and above all on whether it could change your action. A test whose result would not change what you do is worth nothing for that decision, however interesting it is. This is where Bayesian updating and utility meet: update the probabilities for each possible result, choose the best action for each, and compare the average with what you would have done anyway.

## Newcomb's Problem

The deepest disagreement in decision theory comes from a puzzle invented by the physicist William Newcomb and published by the philosopher Robert Nozick in 1969. There are two boxes. Box A is transparent and contains 1000 dollars. Box B is opaque and contains either one million dollars or nothing. You may take both boxes or only box B. A predictor, who has been right in almost every past case, has already filled the boxes: if it predicted you would take only B, it put in the million; if it predicted you would take both, it left B empty.

Dominance says take both boxes. The money is already there or not; whatever B contains, taking A as well adds 1000 dollars. Expected utility, calculated in the obvious way, says take only B, because people who take one box almost always find a million in it, and people who take two almost always find it empty.

The two answers correspond to two theories. **Evidential decision theory** asks what your choice tells you about the world. Taking one box is strong evidence that the million is there, so it recommends one box. **Causal decision theory**, developed in the 1970s and 1980s by Allan Gibbard, William Harper, David Lewis and others, asks what your choice would cause. Your choice cannot change what is already in the box, so it recommends taking both. Each side accuses the other of irrationality: one-boxers point out that two-boxers end up poorer, and two-boxers reply that the predictor simply rewards a certain kind of person. More recent proposals try to model the counterfactual dependence between an agent's decision procedure and a predictor's model of it. The puzzle shows that decision theory depends on modal and causal reasoning: what would happen if I chose otherwise is not a simple question.

## Many Agents, Many Goals

When outcomes depend on other decision-makers, decision theory becomes game theory. The **Prisoner's Dilemma**, first studied at the RAND Corporation in 1950 by Merrill Flood and Melvin Dresher and named by Albert Tucker, shows two players who each do better by defecting whatever the other does, yet both do worse together than if both had cooperated. Defection dominates, but mutual defection is worse for both. Individual rationality and collective welfare can come apart.

Real decisions also involve several criteria, such as cost, safety, speed and fairness, and reducing them all to one number can hide real trade-offs. An outcome is a **Pareto improvement** if it makes at least one person better off and nobody worse off, and **Pareto optimal** if no such improvement remains. A distribution where one person has everything can be Pareto optimal, so the idea says nothing about fairness. More generally, maximizing utility is not the same as acting ethically. The utility function decides what counts, whether profit, welfare or power. Decision theory formalizes choice; ethics evaluates the goals.

## How People Actually Decide

Psychology shows systematic departures from the theory. The **sunk cost fallacy** keeps people in failing projects because "we have already invested so much", although only future consequences should matter. Daniel Kahneman and Amos Tversky's **prospect theory** (1979) describes choices relative to a reference point, with losses weighing roughly twice as much as equal gains (**loss aversion**) and small probabilities over-weighted. **Framing effects** show that the description alone can change a choice: a treatment with "90% survival" is more attractive than one with "10% mortality", though they are the same. Kahneman received the Nobel Prize in economics in 2002 for this work; Tversky had died in 1996.

Herbert Simon argued from the 1950s that real agents have limited time, memory and computing power, so they **satisfice**: they search until they find an option that is good enough. This is not necessarily irrational. When searching costs more than the improvement it is likely to bring, stopping early is the rational choice. Bounded rationality turns optimization itself into a decision with costs.

Artificial agents need all of these parts: beliefs, goals, a utility or reward signal, and a way to choose actions. Decision theory provides the formal core, and reinforcement learning builds on it. The same theory carries a warning. A system that optimizes the wrong objective very well can do more harm than one that optimizes poorly, because the quality of reasoning does not guarantee the quality of goals. This concern is at the centre of AI alignment.

With decision theory this part of the series closes. It began with the question of what logic is and moved through arguments, validity, quantifiers, proof, paradox, the modal logics, probability and now choice, where belief about what may happen and the value of what may happen meet in action. The next part steps outside these systems and asks what happens when logic itself becomes the object of formal study.
