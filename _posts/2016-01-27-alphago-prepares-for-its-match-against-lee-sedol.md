---
title: AlphaGo Prepares for Its Match Against Lee Sedol
excerpt: "AlphaGo's Nature paper and the announced Lee Sedol match: how policy and value networks with Monte Carlo tree search beat Fan Hui 5-0."
date: 2016-01-27
permalink: /posts/2016/01/alphago-prepares-for-its-match-against-lee-sedol/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

DeepMind has published a paper in *Nature* today with two pieces of news in it. The first is that its program AlphaGo has beaten a professional Go player, 5–0, on a full board and without a handicap, which no computer had done before. The second is that in March it will play Lee Sedol, who has won 18 world titles and is widely considered the best player of the last ten years.

The first match was kept secret for months. Fan Hui, the European champion, played it at DeepMind's office in London between October 5 and 9. He is a professional of 2 dan, and Lee Sedol is 9 dan. That is a long way, and it is why the match in March is interesting and not just a ceremony.

## Why Go was left over

Chess fell in 1997, when Deep Blue beat Kasparov. Go did not follow, for two reasons. In chess a player has about 35 legal moves to choose from, and in Go about 250, so looking ahead becomes hopeless much sooner. The second reason is worse. In a chess position you can count the pieces and get a rough idea of who is winning. In Go all the stones are worth the same, and a group that looks strong may be dead twenty moves later. Good players say that a shape "looks right", and nobody has managed to write that feeling down as a formula.

The best programs until now, such as Crazy Stone and Zen, avoided the question. They played a position to the end thousands of times with nearly random moves and counted how often each side won. This method, Monte Carlo tree search, was good enough to beat strong amateurs, but against professionals the programs still needed a start of about four stones. Many people expected the real thing to take another ten years.

## Two networks and a search

AlphaGo keeps the tree search and gives it a kind of intuition, in the form of two neural networks.

The *policy network* suggests moves. It first learned from about 30 million positions played by strong humans on the KGS server, until it could guess the human's next move 57 percent of the time; earlier programs reached 44 percent. Then it played against older versions of itself and was adjusted towards the moves that won. The improved version beat the one that had only copied humans in 80 percent of their games.

The *value network* answers the question nobody could write a formula for: given this board, who is likely to win? It was trained on another 30 million positions, each taken from a different game that the program played against itself. The detail matters. Positions from the same game are almost alike, and a network fed with them simply remembers the game and does not learn to judge the board.

During play the two divide the work. The policy network keeps the search from wasting time on silly moves, and the value network lets it stop and judge without playing every line to the end. Quick random games are still used too, and the two opinions are averaged. The result is a program that looks at far fewer positions than Deep Blue did, thousands of times fewer according to the paper, but chooses them better.

It is not a small program. The version that met Fan Hui ran on 1,202 processors and 176 graphics cards. A single machine with 48 processors and 8 graphics cards also plays, though less strongly.

## What March will show

It is too early for predictions. Five games against a 2-dan professional say that AlphaGo is a professional; they do not say how strong a professional. In the faster, informal games played in the same week, Fan Hui won two out of five. Lee Sedol has said that he is confident of winning, at least this time.

The more interesting point is that very little of this is about Go. Deep Blue was full of chess knowledge that grandmasters had helped to write. AlphaGo was given the rules, some human games and a great deal of practice. If the same recipe works at the highest level, it is worth asking which other problems have a clear result, a huge number of choices and nobody who can explain how the experts do it.

The [AI courses](/teaching/ai-courses/?lang=en) on this site introduce the ideas behind systems like this one.

## Afterwards

The match was played in Seoul on March 9–15, 2016, and AlphaGo won 4–1. DeepMind gave the prize of $1 million to UNICEF, STEM charities and Go organizations. In May 2016 Google revealed that AlphaGo had run on its own Tensor Processing Units in the match.

**Sources:** [AlphaGo: using machine learning to master the ancient game of Go (Google Blog)](https://blog.google/innovation-and-ai/products/alphago-machine-learning-game-go/), [AlphaGo's ultimate challenge (Google Blog)](https://blog.google/innovation-and-ai/products/alphagos-ultimate-challenge/), [Google supercharges machine learning tasks with TPU custom chip (Google Cloud Blog)](https://cloud.google.com/blog/products/ai-machine-learning/google-supercharges-machine-learning-tasks-with-custom-chip), [AlphaGo: Mastering the ancient game of Go with Machine Learning (Google Research)](https://research.google/blog/alphago-mastering-the-ancient-game-of-go-with-machine-learning/)
