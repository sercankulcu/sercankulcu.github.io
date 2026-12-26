---
title: 'Reinforcement Learning'
date: 2026-03-25
description: "Bellman's equation, TD learning, Q-learning, DQN, AlphaGo and RLHF show agents learning from reward, while reward hacking shows how hard objectives are."
permalink: /nature/287-reinforcement-learning/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 287
tags:
   - reinforcement-learning
   - reward
   - agency
   - learning
   - artificial-intelligence
---

A child touches a hot surface and pulls back. A game-playing program loses a match. A robot finally reaches its destination. In none of these cases does a teacher supply the correct action at every step; the learner finds out from the consequences. This is the idea behind **reinforcement learning** (RL), the branch of machine learning concerned with agents that learn to act by trial, error and reward. It sits between the agent framework and machine learning described in earlier pieces, and it raises a problem that neither of them makes quite so sharp: what exactly the agent should be trying to achieve.

## The Basic Loop and the Bellman Equation

At each time step $$t$$, the agent observes a state $$s_t$$, chooses an action $$a_t$$, receives a reward $$r_{t+1}$$ and moves to a new state $$s_{t+1}$$. Its aim is to maximise cumulative reward, usually the discounted return

$$
G_t=\sum_{k=0}^{\infty}\gamma^k r_{t+k+1},
$$

where the discount factor satisfies $$0\leq\gamma\leq1$$. A value below 1 makes rewards in the distant future count for less and keeps an endless sum finite, while $$\gamma=1$$ suits tasks that are sure to end. Many actions bring no immediate benefit: studying today may pay off only months later. Working out which earlier actions deserve credit for a later reward is the **credit assignment problem**, and it is the heart of what makes RL hard.

The agent's behaviour is described by a policy $$\pi(a \mid s)$$, the probability of choosing each action in each state. To judge a policy, RL uses value functions. The state value $$V^\pi(s)$$ is the expected return from state $$s$$ when following $$\pi$$, and it answers the question "how good is it to be here?". The action value $$Q^\pi(s,a)$$ asks how good it is to take action $$a$$ in state $$s$$ and follow the policy afterwards.

The standard mathematical setting is the **Markov decision process** (MDP), which consists of states, actions, transition probabilities and rewards. It rests on the Markov property: given the current state and action, the history adds nothing to predicting the next state,

$$
P(s_{t+1} \mid s_t,a_t,\text{history})=P(s_{t+1} \mid s_t,a_t).
$$

Real representations often violate this, but it makes a powerful recursion possible. Richard Bellman showed in the 1950s that values satisfy

$$
V^\pi(s)=\mathbb{E}[r_{t+1}+\gamma V^\pi(s_{t+1})],
$$

so the value of the present contains the value of the future. If the transition probabilities and rewards are known, dynamic programming methods such as value iteration and policy iteration use this equation to compute optimal values. In most interesting problems, though, the agent does not know the model of its world. It can either learn without a model (model-free methods such as Q-learning and SARSA) or learn a model of transitions and rewards and use it to simulate possible futures and plan (model-based methods).

## Learning from Surprise

The key model-free idea is **temporal-difference (TD) learning**, developed by Richard Sutton in the 1980s. Instead of waiting until the end of an episode to see the real return, the agent updates its prediction using its next prediction:

$$
V(s_t)\leftarrow V(s_t)+\alpha\delta_t,
$$

where

$$
\delta_t=r_{t+1}+\gamma V(s_{t+1})-V(s_t).
$$

The quantity $$\delta_t$$ is the TD error: the difference between what happened and what was expected. Learning is driven by surprise. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed that the firing of dopamine neurons in monkeys closely resembles this kind of reward prediction error: the neurons respond to unexpected rewards, stop responding once a reward is fully predicted, and dip when an expected reward fails to arrive. This created an influential bridge between RL, psychology and neuroscience, although the correspondence is informative rather than complete.

Applied to action values, the same idea gives Q-learning, introduced by Chris Watkins in 1989:

$$
Q(s,a)\leftarrow Q(s,a)+\alpha
[r+\gamma\max_{a'}Q(s',a')-Q(s,a)].
$$

Q-learning is off-policy: it learns about the greedy policy that always picks the best action, even while the agent behaves differently in order to explore. SARSA instead uses the action the agent actually takes next,

$$
Q(s,a)\leftarrow Q(s,a)+\alpha
[r+\gamma Q(s',a')-Q(s,a)],
$$

which makes it on-policy. The difference matters under risk. In the classic "cliff walking" example from Sutton and Barto's textbook, Q-learning learns the shortest path along the cliff edge, while SARSA, which takes its own exploratory mistakes into account, learns a safer route further away.

## Exploration and the Problem of Reward

An agent that always chooses the best-known action may never discover a better one, so it must sometimes try uncertain actions. This is the **exploration–exploitation dilemma**. The simplest response is epsilon-greedy: usually choose the best-known action, but with probability $$\epsilon$$ pick one at random. It is easy to implement but often wasteful. Other strategies direct exploration towards uncertainty, for example by giving untried actions optimistic initial values or, in upper confidence bound methods, by adding a bonus for uncertainty to each action's estimated reward. The cleanest setting for studying this trade-off is the multi-armed bandit, where there are no state transitions and the agent simply chooses repeatedly among options with unknown payoffs. Contextual bandits, which observe a situation before choosing, are widely used in recommendation and personalisation.

Exploration is especially hard when rewards are sparse, arriving only after long sequences of correct actions, so that successful behaviour is rarely seen at all. Designers often add intermediate rewards, such as a small bonus for moving closer to the goal. This reward shaping can speed up learning a great deal, but badly designed shaping can change the objective itself.

That risk points to a general weakness. An agent maximises the reward it actually receives, not the goal its designer had in mind. If the reward measures a proxy, a strong optimiser will exploit the proxy, a phenomenon called **specification gaming** or **reward hacking**. A frequently discussed thought experiment is a cleaning robot rewarded for detecting less dirt, which could learn to switch off its dirt sensor. Real cases exist too: in 2016 OpenAI reported that an agent trained on the boat-racing game CoastRunners, rewarded for hitting targets along the course, learned to circle endlessly in a small lagoon collecting the same respawning targets instead of finishing the race. This is Goodhart's law in operational form: when a measure becomes a target, optimisation breaks the link between the measure and what it was supposed to measure, and the stronger the optimiser, the worse the problem can become.

## Policies, Deep Networks and Games

Instead of learning values first, **policy-gradient** methods adjust the parameters $$\theta$$ of a policy directly to increase expected return, following the gradient $$\nabla_\theta J(\theta)$$. Ronald Williams's REINFORCE algorithm of 1992 raises the probability of actions that led to higher-than-expected return, but its estimates have high variance. Actor–critic methods reduce this by combining an actor, which chooses actions, with a critic, which estimates values and guides the actor, much like the critic in the learning-agent architecture. Many of them use the **advantage function**,

$$
A(s,a)=Q(s,a)-V(s),
$$

which measures whether an action is better or worse than the average for that state.

Neural networks can approximate value functions, policies and models, which allows RL to work in enormous state spaces. The landmark result was DeepMind's Deep Q-Network (DQN), published in *Nature* in 2015, which learned to play 49 Atari games directly from screen pixels and reached human-level performance on many of them. Two engineering details made it stable. Experience replay stores past transitions and samples them at random during training, which breaks the strong correlation between consecutive steps and reuses experience. A target network, updated only slowly, keeps the learning target from shifting too fast.

AlphaGo combined policy networks, value networks, Monte Carlo tree search and reinforcement learning, and in March 2016 it defeated the Go champion Lee Sedol four games to one, showing that learning and planning can strengthen each other. Its successor AlphaZero (2017) learned chess, shogi and Go purely through self-play, starting from the rules alone. Self-play gives an automatic curriculum, because the opponent improves exactly as fast as the agent does. More generally, curriculum learning, which presents tasks in increasing order of difficulty, often helps, much as it does for people.

## Learning from People and Acting in the World

Exploration can be avoided in part by learning from demonstrations. Behavioural cloning treats an expert's actions as supervised examples. Inverse reinforcement learning goes further and tries to infer the reward function that would make the demonstrated behaviour rational, asking what the demonstrator was trying to achieve. Preference learning asks people only to compare two outputs and say which is better, and then fits a reward model to these judgements. Reinforcement learning from human feedback (RLHF), developed in work by Paul Christiano and colleagues in 2017, uses this approach and has become a standard step in tuning large language models: learn what people prefer, then optimise towards it.

Physical environments bring further difficulties. When the agent cannot observe the true state, it needs memory, either through a recurrent policy that integrates its history or through an explicit belief state. Robotics requires continuous actions such as torques and velocities rather than discrete moves. Real interaction is slow and expensive, since a robot cannot crash millions of times, so sample efficiency matters. Training in simulation offers speed, safety and parallelism, but policies may exploit unrealistic details of the simulator and fail when deployed, the **sim-to-real gap**. Domain randomisation tackles this by varying the simulation's physics and appearance so widely that reality becomes just one more variation. Offline RL learns entirely from previously collected data, which is useful when exploration is dangerous, but it struggles when the learned policy wants to do things the data never shows.

Several other directions extend the basic picture. In multi-agent RL, each learner changes the environment for the others, so cooperation, competition and communication become game-theoretic problems, and agents sometimes develop signalling protocols of their own that look nothing like human language. Intrinsic motivation rewards agents for novelty, information gain or reduced prediction error, a form of artificial curiosity. It can fail in an instructive way: an agent rewarded for surprise may become fixated on unpredictable noise, the so-called "noisy TV" problem, where a screen of random static is endlessly interesting. Hierarchical RL divides long tasks into subskills, with a high-level policy choosing goals or options and lower-level policies carrying them out.

Reinforcement learning turns intelligence into adaptive control through consequences: act, receive feedback, update expectations. Its methods for optimising are now very powerful, which makes its other problem more pressing. A scalar reward is a mathematical objective, while human values involve norms, meanings and commitments that can conflict with each other, and treating the two as the same is dangerous. A system does what its objective rewards. The hard part, which RL makes impossible to ignore, is saying what we actually want.
