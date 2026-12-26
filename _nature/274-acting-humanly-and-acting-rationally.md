---
title: 'Acting Humanly and Acting Rationally'
date: 2026-03-12
description: "Turing's imitation game judges machines by human-like behaviour, rational agents by performance measures, and Goodhart's law shows why goals are hard to set."
permalink: /nature/274-acting-humanly-and-acting-rationally/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 274
tags:
   - artificial-intelligence
   - rational-agents
   - behavior
   - turing-test
   - decision-making
---

A machine can be judged by how it thinks, or by what it does. [The previous essay](/nature/273-thinking-humanly-and-thinking-rationally/) looked at the first option. This one looks at the second, which gives artificial intelligence two more goals: acting humanly and acting rationally. The first asks whether a system's behaviour resembles ours. The second asks whether its behaviour achieves goals effectively. The two can point in very different directions, and most of modern AI has followed the second, with the first returning wherever machines have to live and work among people.

## Acting Humanly

An AI acts humanly when its observable behaviour resembles human behaviour. It may need to hold a conversation, recognize objects, answer questions or handle things in the world. The internal mechanism can be completely different from ours, because this is an external criterion: it asks what the system does, not how it does it. Alan Turing made the idea famous in his 1950 paper "Computing Machinery and Intelligence". He replaced the question "Can machines think?" with an imitation game in which a judge exchanges typed messages with a hidden human and a hidden machine. If the judge cannot reliably tell which is which, the machine has succeeded. Even then, the Turing Test measures human-like conversation in one domain. It does not directly test rationality, consciousness or mechanism.

The criterion has a strange consequence. A perfect imitation of a human might also need to hesitate, misunderstand and make mistakes, and an infallible system could seem less human. Suppose a program deliberately types slowly, misspells words and forgets facts. It may look more human, but it has not become more capable. Acting humanly and being capable are different goals. The test also depends on the judge, and humans readily attribute minds to anything that speaks fluently, shows emotion or responds socially. Joseph Weizenbaum's ELIZA, written in the mid-1960s, showed this with simple pattern matching, and the tendency to credit a system with more understanding than its mechanism warrants is still called the ELIZA effect. Fluent behaviour can create an illusion of depth, which is worth remembering when we judge today's conversational systems.

## Acting Rationally

A rational agent chooses actions expected to achieve its goals, whether or not a person would choose them. Russell and Norvig's textbook made this the organizing idea of modern AI. An agent perceives its environment, evaluates possible actions and chooses the one expected to do best according to a *performance measure*. The measure is essential, because without a definition of success rational action is undefined. For a self-driving car success might mean arriving safely and on time; for a trading program, profit; for a game player, winning; for a diagnostic system, accuracy. Formally, one common version chooses the action with the highest expected utility:

$$
a^*=\arg\max_a \mathbb{E}[U\mid a]
$$

A rational action is not the same as a successful one. It is the best action given the available evidence, the uncertainty and the agent's computational limits, and bad luck does not make a decision irrational. Real environments are uncertain: sensors are noisy, and other agents are unpredictable. An agent rarely sees the full state of the world and must infer hidden variables, which is why AI uses models such as partially observable Markov decision processes, where the agent keeps a probability distribution over possible states and acts on it.

Rationality also extends over time. If the environment changes, fixed rules become poor, so a rational agent should learn from experience. Sometimes the best immediate action is not the best long-term action, and an agent may need to explore to gain information. This is the exploration–exploitation trade-off: a restaurant you have never tried might be better than your favourite, but finding out costs a meal. Information itself has value, and an experiment that costs something now can improve later decisions. Reinforcement learning formalizes rational action over time, as an agent learns a policy from states, actions and rewards. It does not try to imitate humans unless imitation is part of the objective.

The limits of computation apply here as well. As the previous essay discussed, perfect rationality often requires impossible amounts of computation, so a practical agent must be resource-aware. One useful tool is the *anytime algorithm*, a term introduced by Thomas Dean and Mark Boddy in 1988, which returns a usable answer quickly and improves it if given more time. A robot that must act before its planner finishes can take the best plan found so far. Deciding when to stop thinking is itself a choice, and metareasoning treats reasoning as one more action with costs and benefits.

## When the Two Goals Meet and Conflict

Consider a navigation system. A human driver may take a familiar route even if it is slightly longer, while an agent minimizing travel time may choose an unfamiliar one. The rational action need not look human. Since people show framing effects, biases and inconsistent preferences, imitating human behaviour can reproduce irrationality, and this is one reason AI moved toward rational-agent models. Yet human heuristics developed under real constraints and are often fast, robust and well suited to their environments, so a machine should not reject human behaviour merely because it differs from textbook optimization.

In many settings, behaving in a human-like way is part of the job. Social robots, tutoring systems, assistive devices and user interfaces work better when people can predict them. Anca Dragan and her colleagues showed in 2013 that a robot arm reaching for one of two objects can exaggerate its movement toward the target, so that people guess its intention earlier. The physically shortest motion is not always the best social motion. A system that works with people must model their expectations, norms and trust, because pure task optimization can produce behaviour that is awkward or unsafe. Imitation learning combines the two goals directly: a system learns from human demonstrations and may later outperform its teachers. Inverse reinforcement learning, formalized by Andrew Ng and Stuart Russell in 2000, goes one step further and tries to infer the objective that explains observed behaviour, so that the system learns what people want rather than copying what they do.

## The Problem of Goals

Rationality is goal-relative. A system can pursue a terrible goal with perfect efficiency, so rationality is not the same as morality. Philosophers distinguish *instrumental rationality*, the effective pursuit of goals, from *epistemic rationality*, forming beliefs that track the truth. An agent can act effectively while holding simplified or even false models, and neither kind of rationality tells us which goals are worth having.

This makes specification one of the hardest problems in AI. Designers must translate their intentions into reward functions, constraints and objectives, and the formal goal may fail to capture the real one. Goodhart's law, often summarized as "when a measure becomes a target, it ceases to be a good measure", names the danger. If a school optimizes only test scores, students and teachers may find ways to raise scores without improving learning, and the metric drifts away from the true objective. AI systems do the same thing with great energy. In a well-known 2016 example from OpenAI, a reinforcement learning agent trained on a boat-racing game discovered that it could score more points by circling endlessly to hit the same targets than by finishing the race. Problems of this kind are central to AI alignment.

Other people complicate the picture further. When several agents interact, each one's best action depends on what the others do, which brings in game theory and strategic reasoning. Purely selfish optimization can do worse than coordination, trust and shared information, so rational action can include cooperation. Human environments also contain unwritten norms, and a robot that ignores them may optimize the wrong notion of success. A rational agent might sometimes gain by deceiving, but societies value transparency, trust and honesty, so objectives need normative limits. For real-world systems, rationality must also weigh the cost of failure. A system that maximizes average performance while ignoring rare catastrophic outcomes is not acting well, and when its model's assumptions may fail or the environment may shift, robust decision making often favours more conservative actions.

No finite agent can foresee every consequence, so acting rationally never means acting perfectly. It means making the best feasible decision within limits, which is a realistic engineering ideal. Acting humanly asks whether a machine behaves like us; acting rationally asks whether it chooses well given its goals, evidence and constraints. Both questions matter, but they measure different achievements, and neither appeared all at once. They grew out of a history that runs through logic, computation, neuroscience, wartime engineering and cybernetics, and AI still moves back and forth between them.
