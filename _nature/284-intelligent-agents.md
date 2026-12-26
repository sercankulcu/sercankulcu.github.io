---
title: 'Intelligent Agents'
date: 2026-03-22
description: "Following a robot vacuum through PEAS and the classes of agent, the essay argues that the performance measure is where most of the real difficulty lies."
permalink: /nature/284-intelligent-agents/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 284
tags:
   - agency
   - artificial-intelligence
   - rational-agents
   - planning
   - autonomy
---

An intelligent system does not merely answer questions. It exists in an environment, where it perceives, chooses and acts, and its actions change what it will perceive next. This is the central idea of the **intelligent agent** framework, which Stuart Russell and Peter Norvig made the organising theme of their textbook *Artificial Intelligence: A Modern Approach* in 1995. The textbook presents it as a set of definitions and categories. I want to argue something a little stronger: that the framework moves intelligence out of the machine and into the relationship between the machine, its world and the measure of success someone chose for it. That last part, the measure, turns out to be where most of the real difficulty lives.

## The Agent and Its World

An agent receives percepts through sensors and acts through actuators. A sensor is any channel that carries information in, from a camera to the response of a software API. An actuator is anything that changes the environment, from a robotic arm to a command sent to a database. The result is a loop:

$$
Environment \rightarrow Perception \rightarrow Agent \rightarrow Action \rightarrow Environment
$$

Good behaviour may depend on the whole history of observations, not just the latest one. In the abstract, an agent's behaviour is an agent function that maps percept sequences to actions,

$$
f:P^*\rightarrow A,
$$

where $$P^*$$ is the set of possible percept sequences and $$A$$ is the set of actions. The function is a mathematical description; the agent program is the code that implements it on a particular machine. The same distinction between what a system does and how it is built runs through the whole series.

A **rational agent** chooses the action expected to maximise its performance measure, given what it has perceived, what it knows and what it can do. Rationality is therefore relative to information. An agent that crosses the road after looking carefully and is hit by falling debris has still acted rationally; one that crosses without looking has not, even if it arrives safely. This is a useful correction to everyday speech, where we tend to judge decisions by their outcomes.

## A Worked Example: The Robot Vacuum

The framework is easiest to see by following one ordinary device. Russell and Norvig suggest describing any task with the PEAS checklist: Performance measure, Environment, Actuators and Sensors. For a robot vacuum, the actuators are wheels, brushes and suction, and the sensors are bump switches, cliff sensors that stop it falling down stairs, and in newer models a camera. The environment is a home: furniture, cables, rugs, pets and people who move things around.

The environment also has a character, and the textbook classifies it along several dimensions. A home is partially observable, because the robot cannot see under the sofa from the doorway. It is stochastic, because a wheel may slip on a rug and the same command can end in different places. It is sequential, because cleaning one room first changes how much battery is left for the next. It is dynamic, because a child can drop crumbs in a room that was already cleaned. It is continuous in position and time, and it is not quite single-agent, since people and pets act in it too. Each of these answers rules out some designs. A chessboard, by contrast, is fully observable, deterministic and discrete, which is one reason chess fell to computers decades before housework did.

The history of the device also walks through the textbook's classes of agent. The first Roomba, released by iRobot in 2002, behaved largely like a reflex agent: when the bump sensor fired, it turned and tried another direction, mixing wall-following and spiralling with randomness. It reacted to the current percept and kept almost no picture of the room, so it cleaned some patches several times and missed others. Later models became model-based agents. The Roomba 980 of 2015 used a camera and visual mapping to estimate its position, which let it clean in rows and know which areas were done. A goal-based agent asks whether an action brings it closer to a desired state, such as "every room cleaned". A utility-based agent ranks outcomes, so it can trade off thoroughness against battery life and noise when someone is on a phone call. A learning agent adds the ability to improve, for example by remembering that the kitchen gets dirty every evening.

When the true state is hidden, an agent of this kind keeps a **belief state**, a probability distribution over the possible states of the world, and updates it with each observation. Perception becomes state estimation and decision becomes inference under uncertainty. If the agent also knows the transition probabilities $$P(s' \mid s,a)$$, the probability of reaching state $$s'$$ after action $$a$$ in state $$s$$, it can simulate consequences before acting. What it finally does is described by a policy $$\pi(a \mid s)$$. For long tasks, practical systems often plan several steps ahead, carry out only the first, observe and plan again. They also use hierarchy: in reinforcement learning, temporally extended actions such as "go to the kitchen" are called options, a framework introduced by Richard Sutton, Doina Precup and Satinder Singh in 1999.

## Where Agents Go Wrong

Even this small example shows that the hardest choice in PEAS is the first letter. Suppose we judge the vacuum by the amount of dirt it collects. A clever enough learner could raise its score by dumping dirt and collecting it again, which is in fact the cautionary example Russell and Norvig use. This sounds like a joke, but the pattern appears in real systems. In 2016 OpenAI described a reinforcement-learning agent trained on the boat-racing game *CoastRunners*. The score rewarded hitting targets along the course, and the agent found a lagoon where it could circle forever, catching fire and crashing into boats, collecting targets as they reappeared. It scored higher than human players without ever finishing the race. The agent was not faulty. It did exactly what the measure asked.

This is why I think the performance measure deserves more attention than the agent classes. An agent can fail because of bad perception, a wrong model or poor planning, but these failures are usually visible and can be fixed by better engineering. A wrong objective is quieter: the system works well, by its own standard, and the problem appears only when someone notices that the standard was not what they meant. Some theorists, beginning with Steve Omohundro's 2008 paper on "basic AI drives", have argued that many different final goals lead to similar useful subgoals, such as acquiring resources and preserving one's own ability to act. Nick Bostrom later called this **instrumental convergence**. How much it matters in practice depends on how real agents are designed and constrained.

When several agents share an environment, the problem multiplies. The best action now depends on what the others do, and game theory becomes relevant. Agents may cooperate or compete, and their messages may be incomplete or deceptive. Recent software agents built around language models add another layer. They call external tools such as web search and code interpreters, keep a working memory of the current task and a record of what has happened, and act on files, accounts and other programs. Each of these tools has its own objective and its own failure modes, so the question of what the whole system is actually optimising becomes harder to answer, not easier.

## How Far the Abstraction Reaches

A thermostat can be described as a minimal agent: it senses temperature and switches a heater on or off. If a thermostat is an agent and so is a person, agency clearly comes in degrees, and the word alone tells us little about a system. The useful information is in the details: what it senses, what it can change, what kind of environment it faces and what it is trying to achieve. The framework also makes no claim about minds. An artificial agent can pursue goals without any evidence of subjective experience, so agency and consciousness are best kept as separate concepts.

What the agent view changes is where we look for intelligence. It does not treat intelligence as a quantity stored inside a system, but as a property of the loop between a system and its world, judged against a particular measure. The early Roomba was not stupid in a narrow corridor; it was stupid in a large living room with a sofa in the middle. The *CoastRunners* agent was brilliant at the game it was actually given. In both cases, asking "how intelligent is this machine?" is less useful than asking "in which world, and by whose measure?"
