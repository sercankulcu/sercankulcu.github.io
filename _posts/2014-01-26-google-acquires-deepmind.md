---
title: Google Acquires DeepMind
excerpt: "Google's 2014 purchase of DeepMind: its founders, the DQN Atari agent, and how the deal led to AlphaGo, AlphaFold and a Nobel Prize for Demis Hassabis."
date: 2014-01-26
permalink: /posts/2014/01/google-acquires-deepmind/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Google has agreed to buy DeepMind, a London artificial intelligence company with no products and no revenue, for a reported price of between $400 million and $500 million. The deal was reported on January 26, 2014, and it is one of the largest purchases of an AI company so far. Reports also say Facebook had been in talks to buy DeepMind, and that the agreement requires Google to set up an ethics board to oversee how the technology is used. That condition is unusual, and it says something about how the founders think about their own work.

## Who they are

DeepMind was founded in 2010 by three people with very different backgrounds. Demis Hassabis was a chess prodigy as a child, co-designed and programmed the game Theme Park at Bullfrog Productions as a teenager, studied computer science at Cambridge, ran his own games studio, and then completed a PhD in cognitive neuroscience at UCL. Shane Legg is a machine learning researcher who wrote his PhD under Marcus Hutter on the theory of universal intelligence. Mustafa Suleyman came from policy and social enterprise work rather than research.

The company's stated goal is general-purpose learning: systems that learn many tasks from experience instead of being programmed for one. Its main technical bet is to combine deep neural networks with reinforcement learning, where an agent learns by trial and error from a reward signal. Both ideas are decades old. What has changed is that GPUs and recent progress in deep learning, such as the 2012 ImageNet results, make large networks practical to train.

## The Atari paper

The clearest picture of what DeepMind does comes from a paper it posted in December 2013, "Playing Atari with Deep Reinforcement Learning". The system, called DQN (Deep Q-Network), learned to play seven Atari 2600 games using only the screen pixels and the score.

The input was the last four frames, reduced to 84×84 pixels and stacked so the network could see motion. A convolutional network estimated the Q-value of each joystick action, meaning the expected future score if the agent takes that action now. The agent improved those estimates with Q-learning, but not from its latest moves alone. It stored up to a million recent transitions in a replay memory and trained on random samples from it. That detail matters: consecutive frames are strongly correlated, and training a neural network on them in order tends to make learning unstable. Sampling from a large memory breaks those correlations.

The same architecture and the same settings were used for every game, with a separate network trained for each. DQN beat earlier learning methods on six of the seven games and did better than an expert human player on three of them: Breakout, Enduro and Pong. It was far from human level on Q*bert, Seaquest and Space Invaders, games that require planning over longer periods.

## Why Google wants this

Seven old video games are a modest result in commercial terms. What Google is buying is a team of researchers, a method that learns from raw input without hand-made features, and a head start in a field it expects to matter for search, recommendations and much else. Google already has a strong deep learning group in Google Brain, so this is also a way to gather more of the small number of people who can do this work.

My own view is that the Atari result is more important than it looks. A single learning recipe that handles several different games from pixels is a small but real step away from systems built for one task. Whether it scales to problems that need long-term planning is the open question, and Google has just paid a lot of money to find out.

## Afterwards

DQN was published in Nature in February 2015, extended to 49 games, with a separate target network (updated every 10,000 steps), and reaching more than 75% of a professional human tester's score on 29 of them. The acquisition gave DeepMind access to Google's TPUs, data centers, and engineering resources that made experiments at scale practical. DeepMind published AlphaGo in January 2016 (defeating European champion Fan Hui 5–0) and then defeated 9-dan professional Lee Sedol 4–1 in the famous March 2016 matches broadcast worldwide, years before many experts had expected a computer to reach that level. DeepMind went on to publish WaveNet (generative audio model, 2016, adopted as Google Assistant's voice), AlphaFold 2 (protein structure prediction, CASP14 competition 2020, widely described as solving the 50-year-old protein-folding problem), and AlphaCode (competitive programming, 2022). DeepMind and Google Brain merged into Google DeepMind in April 2023. Demis Hassabis received the Nobel Prize in Chemistry in 2024: he and John Jumper shared one half for protein structure prediction with AlphaFold, and David Baker received the other half for computational protein design.

**Sources:** [Google Acquires Artificial Intelligence Startup DeepMind For More Than $500M](https://techcrunch.com/2014/01/26/google-deepmind/), [From Pixels to Actions: Human-level control through Deep Reinforcement Learning](https://research.google/blog/from-pixels-to-actions-human-level-control-through-deep-reinforcement-learning/), [The Nobel Prize in Chemistry 2024 (NobelPrize.org)](https://www.nobelprize.org/prizes/chemistry/2024/press-release/)
