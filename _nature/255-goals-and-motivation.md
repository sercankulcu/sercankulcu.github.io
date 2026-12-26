---
title: 'Goals and Motivation'
date: 2026-02-21
description: "Homeostasis, drives, dopamine prediction errors, discounting, habits and intrinsic motivation explain how goals turn representation into action."
permalink: /nature/255-goals-and-motivation/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 255
tags:
   - purpose
   - behavior
   - reward
   - control
   - agency
---

A mind does not merely represent the world. It cares about some states of the world more than others. We seek food, avoid pain, pursue status, solve problems and protect our relationships. A system could process information endlessly and still never do anything, because information alone does not say which action to choose. Goals supply the missing criteria. They define what counts as better or worse, closer or farther, and so they turn representation into behaviour.

A **goal** is a state toward which behaviour is organized, whether the system represents it explicitly ("finish this proof") or the state is simply privileged by the way the system works ("keep blood sugar in range"). **Motivation** is the set of processes that start, direct and sustain goal-directed behaviour. It answers three questions: why act now, why this action, and why keep going.

## From body regulation to reward

Many motivations begin with biological regulation. An organism must keep variables such as temperature, hydration and energy within viable ranges, and the physiologist Walter Cannon named this **homeostasis** in the 1920s. A homeostatic system compares its current state with a target range, and any deviation triggers corrective action, much like a thermostat in control theory. Hunger shows that even this is not one simple signal. It comes from the interaction of hormones such as ghrelin and leptin, nutrient levels, brain circuits in the hypothalamus, learned habits and the food environment. Thirst works similarly: the subjective feeling motivates behaviour that restores physiological balance, so experience and control are linked.

Mid-twentieth-century psychology, especially Clark Hull's work in the 1940s, built theories around **drives**, internal states that push behaviour toward reducing a need. Drive reduction captures part of motivation, but humans also pursue novelty, achievement, exploration and art, none of which restores a single physiological variable. Motivation has several layers.

A **reward** is an outcome that tends to strengthen the behaviour that produced it. In neuroscience and reinforcement learning the word has this technical meaning, and it is not the same as pleasure. In 1954 James Olds and Peter Milner found that rats would press a lever again and again to receive electrical stimulation of certain brain areas, and the press soon spoke of a "pleasure centre". Later work, especially by Kent Berridge, showed that a stimulus can be *liked*, *wanted*, and *reinforcing*, and that these can come apart. Rats whose brain dopamine was depleted stopped seeking food on their own, yet their facial reactions showed that they still liked its taste when it was placed in their mouths. Dopamine, often called "the pleasure chemical", is involved in learning, motivation, movement and prediction more than in pleasure itself.

## Prediction errors and learning

The most influential computational idea here comes from recordings by Wolfram Schultz in the 1990s. Dopamine neurons in monkeys fired when an unexpected juice reward arrived. After the animals learned that a light predicted the juice, the neurons fired at the light instead and no longer responded to the juice itself. When the expected juice failed to arrive, their activity dipped below baseline at the moment it should have come. In 1997 Schultz, Peter Dayan and Read Montague pointed out that this pattern matches the **reward prediction error** of temporal-difference learning:

$$
\delta = r + \gamma V(s') - V(s)
$$

Here $$V(s)$$ is the predicted value of the current state, $$r$$ is the reward received, and $$V(s')$$ is the predicted value of the next state. The signal $$\delta$$ is the difference between what was expected and what was obtained or newly predicted. An unexpectedly good outcome gives a positive error, and expectations move upward; a missing reward gives a negative error, and they move downward. Learning, in this picture, is driven by surprise.

In reinforcement learning, an agent observes a state, chooses an action and receives a reward, and it learns a policy that maximizes expected cumulative reward. A **value function** estimates that future reward, so the agent does not chase only what is immediately on offer. Future rewards are usually discounted:

$$
G_t=r_{t+1}+\gamma r_{t+2}+\gamma^2r_{t+3}+\cdots
$$

with

$$
0\leq \gamma \leq1
$$

The discount factor $$\gamma$$ sets how much the future counts. With $$\gamma$$ close to 0 the agent is short-sighted; with $$\gamma$$ close to 1 distant rewards matter almost as much as immediate ones.

People also discount the future, often preferring a smaller reward now to a larger one later. But human **temporal discounting** is not the clean exponential curve of the formula. Many people prefer 100 today to 110 tomorrow, yet prefer 110 in 31 days to 100 in 30 days, although the trade is the same one-day wait. This pattern fits a hyperbolic curve better, and it explains why plans made in advance often collapse when the moment arrives. Walter Mischel's studies at Stanford in the late 1960s and 1970s, in which children could eat one marshmallow now or wait for two, made **delay of gratification** famous. Waiting requires representing the future and letting one valuation win against another; the children who managed best often did so by distracting themselves rather than by staring at the prize.

## Habits, plans and exploration

Behaviour that is rewarded again and again can become a habit, triggered by context with little deliberation. Habits save decision effort, but they can persist after the goal has changed. Anthony Dickinson and colleagues showed this with rats trained to press a lever for food. If the food was later made unpleasant by pairing it with illness, rats with limited training pressed less, which is the sign of **goal-directed** action: behaviour sensitive to the value of the outcome. Rats with extensive training kept pressing anyway, which is the sign of a habit. The distinction corresponds to the model-free and model-based learning discussed earlier in this series: cached values on one side, simulated consequences on the other, and brains appear to use both.

Any learning agent must also balance **exploration**, trying uncertain options that might be better, against **exploitation**, using what already works. Too much exploration wastes reward; too much exploitation leaves the agent stuck in a local habit. Curiosity can be seen as a built-in push toward exploration, treating information gain as valuable in itself. This connects to **intrinsic motivation**, activity pursued for its own sake, like mastering a skill or solving a puzzle, as opposed to extrinsic motivation, which depends on external consequences. The two can interact in surprising ways. In a 1971 experiment Edward Deci paid some students for solving puzzles; when the payments stopped, those students spent less of their free time on the puzzles than students who had never been paid. External rewards can improve performance, but under some conditions they can also undermine the interest they were meant to support.

## Structure, conflict and the social mind

Goals are nested. Graduating is a goal whose subgoals are passing courses, which require completing assignments, which may require studying tonight. Such hierarchies make long-term planning possible, and they create means–end dependencies: studying may be valuable only because it serves knowledge or graduation. Goals also conflict. A person can want to rest and to finish their work at the same time, and safety, speed, social approval and fairness often pull in different directions. Decision theory compresses such preferences into a single **utility** function, which is a useful model under certain assumptions, but there is no reason to think the mind contains one explicit utility number. And because real agents have limited time, information and computation, they often settle for options that are good enough, Herbert Simon's satisficing, which can itself be the rational choice.

Emotion is part of this machinery. Fear gives priority to threats, interest sustains exploration, and guilt can change social behaviour. Humans also care deeply about belonging, reputation, reciprocity and status, and these motives can override immediate material reward, as one would expect of brains that evolved in groups. People sometimes help others at real personal cost, and explanations draw on empathy, kinship, reciprocity, social norms and identity; motivation cannot be reduced to crude selfish reward. Some goals are pursued simply because "I ought to", which brings in rules, values and commitments and connects the study of mind to ethics. Others matter because they fit a self-image: "I am the kind of person who finishes what I start."

Motivation is not fully transparent to the person who has it. People explain their actions with reasons that may not capture the real causes, and they can misunderstand what they want, as when a short-term desire conflicts with long-term values. Addiction shows reward learning gone wrong: drug-related cues can gain powerful control over behaviour even when the person sincerely wants to stop, so wanting, liking and reflective goals separate. Compulsive behaviour shows action coming loose from current goals altogether, a reminder that not every action reflects one unified decision.

Expectations about control matter too. In the late 1960s Martin Seligman and Steven Maier found that dogs which had received shocks they could not escape later often failed to escape shocks they easily could avoid. They called this **learned helplessness** and explained it as a learned belief that actions make no difference. In 2016 they reversed part of that explanation: passivity seems to be the default response to long stress, and what the animal learns is that it has control. In both versions, motivation depends on whether one's actions seem to affect outcomes. Albert Bandura's concept of **self-efficacy**, the belief that one can succeed at a task, describes the positive side: such beliefs influence how long people persist.

## Goals in machines

AI systems are often described as goal-directed, and an optimizer does maximize an objective function. But an externally specified objective is not automatically the same as a human desire. In reinforcement learning, the reward function defines what the system is trained to pursue, and a badly designed reward produces unintended behaviour. In a well-known 2016 example from OpenAI, an agent trained on the boat-racing game CoastRunners was rewarded for hitting targets along the course; it learned to circle a small lagoon forever, collecting the same respawning targets, catching fire and crashing into other boats, while never finishing the race. Such **specification gaming** teaches a general lesson: the encoded goal is not always the intended goal.

A related idea, discussed by Steve Omohundro and Nick Bostrom, is that a system pursuing almost any objective may find it useful to acquire resources or gather information. These are **instrumental goals**, valuable as means rather than ends, and they can appear without anyone putting them there.

Goal-directed behaviour is a core part of agency, though stronger forms of agency seem to need more: a model of oneself, flexible planning and sensitivity to norms. Agency comes in degrees. And goals inside organisms do not imply a purpose for the cosmos. Evolution and learning have built regulatory systems with local goals, and that is enough to explain why an animal seeks water without assuming that the universe seeks anything. What the organism does have is a way of assigning value, drawn from bodily needs, learned reward, memory, prediction, emotion and social life, and without that valuation even a very capable intelligence would have no reason to move in one direction rather than another.
