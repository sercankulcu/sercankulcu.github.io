---
title: 'About Social Network Analysis'
excerpt: "Social network analysis explained: graphs, centrality measures, scale-free networks and applications, plus the ethical risks of analysing connections."
date: 2016-11-12
permalink: /posts/2016/11/about-social-network-analysis/
tags:
  - career
  - software
---

Imagine an office with two teams of four people. Inside each team everybody talks to everybody. The teams themselves have no contact, except that Deniz from the first team and Ece from the second both have lunch with Mert, who works alone at the end of the corridor. Who is the most important person in this office?

If you had a table with the nine names, their ages and their salaries, you could not even begin to answer. The answer lies between the people. Social network analysis draws them as a graph, with a node for each person and an edge for each contact, and asks questions about the drawing.

## Four answers for nine people

The difficulty is that "important" has several meanings, and each has its own measure.

**Degree centrality** counts contacts. Deniz and Ece have four each, their teammates three, and Mert has two. By this measure he is the least important person in the building.

**Betweenness centrality** counts how often somebody lies on the shortest path between two others. Mert is on the path of all 16 pairs that consist of one person from each team. Deniz is on 15 paths and her teammates on none. If Mert changes jobs, the office falls into two halves.

**Closeness centrality** looks at the average distance to everybody else. For Mert it is 1.75 steps, for Deniz 1.88 and for her teammates 2.5. News told to Mert reaches the whole office soonest.

**Eigenvector centrality** gives you credit for having important friends. Here Deniz and Ece lead, and Mert is last again. Google's PageRank is a relative of this measure, applied to web pages.

So Mert is first twice and last twice, and none of the four answers is wrong. Before calculating anything, you have to decide what you want to know: who hears the most, who connects the groups, or who can spread a message. Python's `networkx` library does the arithmetic in a few lines, and Gephi draws the picture. With millions of nodes this becomes expensive, because betweenness needs the shortest paths between all pairs. The [Dijkstra's Algorithm simulator](/files/data_structures/slides/Chapter_14_Dijkstras_Algorithm_Simulator.html) shows step by step how such a path is found.

## Older than Facebook

In the 1930s the psychiatrist Jacob Moreno made what he called sociograms, maps of who liked whom in classrooms and communities. In 1967 Stanley Milgram asked people to send a letter towards a distant stranger, using only personal acquaintances. The experiment gave us the first evidence for what became known as "six degrees of separation".

Mark Granovetter explained in 1973 why somebody like Mert matters. In "The Strength of Weak Ties" he observed that new information often comes from acquaintances and not from close friends. Your close friends know each other and have already heard what you have heard. The person you only meet at lunch sits in another circle.

## When the network is large

Real networks are less tidy than this one. In 1999 Barabási and Albert described a pattern that they found in many of them: most nodes have few connections, while a small number of hubs have very many. If connections were made at random, most nodes would have about the same number. Their explanation is that a newcomer prefers to connect to somebody who is already well connected, so those who have many links get more. The model has been applied to web pages, scientific citations and social platforms.

The shape of a network decides how things travel through it, whether the thing is a good idea, a rumour or the flu. That is why epidemiologists, marketing departments and security analysts have ended up using much the same mathematics. LinkedIn uses the graph to suggest people who could introduce you to somebody. A recommendation system connects you to strangers who chose the same films.

## What the drawing gives away

Mert has not told anybody that he connects the two teams. He may not know it himself. We learned it from a list of who has lunch with whom, which looks harmless, and it might interest a manager who is planning to move the desks, or to save a salary.

On a larger scale the same thing is less amusing. The pattern of somebody's contacts can suggest a political opinion, a sexual orientation, an illness or money problems, and nobody has to write a single word about it. Whoever analyses such data should therefore be able to say what it is for, because the people in the drawing were probably never asked.
