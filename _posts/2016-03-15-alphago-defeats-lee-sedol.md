---
title: AlphaGo Defeats Lee Sedol
excerpt: "How AlphaGo beat Lee Sedol 4-1 in March 2016 with policy and value networks plus Monte Carlo Tree Search, including Move 37, Lee's game-four win and AlphaZero."
date: 2016-03-15
permalink: /posts/2016/03/alphago-defeats-lee-sedol/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

The match is over. AlphaGo, the program developed by Google's DeepMind, beat Lee Sedol 4–1 in a five-game match in Seoul, played between March 9 and today, March 15, 2016. Lee is a 9-dan professional and one of the strongest players of the past decade, with a long list of international titles. Before the match he predicted that he would win, perhaps 5–0 or 4–1. The score came out as he said, only the other way round.

## Why this was not supposed to happen yet

Computers beat the world chess champion in 1997, but Go was a different problem. The board is 19×19, and the number of legal positions is around 10^170, far more than in chess. A move in Go usually has a few hundred legal options, and a simple evaluation of who is winning is very hard to write by hand. Until recently the best Go programs played at a strong amateur level, and many experts expected that a top professional would stay ahead of computers for another decade.

The first sign of change came in January, when DeepMind published a paper in *Nature*: AlphaGo had beaten the European champion Fan Hui 5–0 in October 2015. Fan Hui is a professional, but Lee Sedol is in a different class, and many Go players believed the gap would be too large.

## How AlphaGo plays

According to the *Nature* paper, AlphaGo combines two deep convolutional neural networks with a search:

- A **policy network** suggests promising moves. It was first trained on about 30 million positions from games played by strong humans on the KGS Go server, then improved by playing against versions of itself.
- A **value network** looks at a position and estimates the probability of winning from it, trained on positions from self-play.
- A **Monte Carlo Tree Search** uses both networks. The policy network limits the search to a few sensible moves, and the value network judges positions without playing every game to the end.

The version that played Fan Hui ran on a distributed system with 1,202 CPUs and 176 GPUs. The idea is close to how a strong human plays: intuition picks a few candidate moves, and reading checks them.

## Move 37 and Move 78

Two moments will be remembered. In game two, AlphaGo played Move 37, a shoulder hit on the fifth line. The commentators, including the 9-dan professional Michael Redmond, first thought it was a mistake; top players almost never play there at that stage. Lee left the room for a while and then thought for a long time over his reply. As the game went on, the move turned out to be strong. According to DeepMind, AlphaGo's own policy network gave a human about a 1 in 10,000 chance of playing it. AlphaGo won the first three games and with them the match.

In game four, Lee answered with a move of his own. Move 78, a wedge in the centre, was a move AlphaGo had also rated as very unlikely. After it, AlphaGo played a series of weak moves, and Lee won. It was a useful reminder that a learned evaluation can have blind spots that no one knows about until a strong player finds one. AlphaGo won the fifth game today.

## My view

The result is impressive, but what interests me most is how it was achieved. Nobody wrote Go knowledge into AlphaGo as rules. It learned from human games and then from playing itself, and in at least one game it found a move that experienced professionals did not consider. That is new. At the same time, the method needs huge amounts of computation and a perfectly defined game with clear rules and a clear result. The real world rarely offers that. I would also not want the story of this week to be only about the machine. Lee Sedol lost the match, but his win in game four, against a program that had not lost a formal game before, was the most human moment of the week.

## Afterwards

The match accelerated investment in deep reinforcement learning beyond games. AlphaGo Master (December 2016–January 2017) went 60–0 against top online professionals under tournament conditions. AlphaGo Zero (October 2017) was trained entirely from self-play without any human game data and was stronger than all previous AlphaGo versions. AlphaZero (December 2017) generalized the same algorithm to chess and shogi, achieving superhuman performance in both from scratch in under 24 hours of training.

**Sources:** [AlphaGo (Google DeepMind)](https://deepmind.google/research/breakthroughs/alphago/), [Mastering the game of Go with deep neural networks and tree search (Silver et al., Nature, January 2016)](https://www.nature.com/articles/nature16961)
