---
title: "The Algorithm for Asking Someone for Directions"
excerpt: "Why picking the 'best' person to ask for directions turns a trivial task into a search problem, and what overthinking has in common with endless loops in code."
date: 2010-05-15
permalink: /posts/2010/05/the-algorithm-for-asking-someone-for-directions/
tags:
   - programming
   - university
   - humor
   - overthinking
   - memories
---

Some problems exist only because you decided to think about them too much. Asking someone for directions is a good example. You are somewhere unfamiliar, you do not know where to go, and there are people around. The sensible solution is obvious: ask one of them. Input: lost person. Process: ask a nearby person. Output: direction. Complexity: almost constant.

## Turning a simple task into a search problem

Years ago, I wrote about the problem of choosing the right person to ask. My conclusion was that the selection process would probably crash with a segmentation fault or enter an endless loop, and even if it survived, its complexity would be so terrible that anyone designing it deserved to fail Data Structures and Algorithms. That was the joke. It was also a fairly accurate description of overthinking, because the moment you stop asking "who is nearby?" and start asking "who is the best person to ask?", you have created a search problem.

That man looks local, but he is walking quickly. That woman looks approachable, but maybe she is lost too. The older man might know the area, unless he is visiting. That group looks like students, and students know everything around here, except they give directions based on landmarks that no longer exist. Now assign weights: local knowledge 0.7, probability of answering 0.8, walking-speed penalty -0.3, headphone penalty -0.5, eye-contact bonus +0.2. Congratulations. You are still lost.

The beautiful thing about overthinking is that it feels productive. You are evaluating, optimising, avoiding error. From the outside, you are standing on a pavement looking at strangers.

## Why programmers are especially bad at this

We are trained to think about efficiency, correctness and edge cases. In software that training matters: a solution that works for ten elements may collapse at a million, and a bad data structure causes problems everywhere. Then the habit escapes the computer. Now you are choosing a restaurant, a route, a phone or a person to ask for directions, and you begin optimising decisions whose cost of failure is almost zero.

What if I ask the wrong person? Then they say, "I don't know." That is the whole failure mode. You survive and ask someone else.

This is an important category: problems where trying the wrong solution is cheaper than thinking about the perfect one. We treat them as the opposite because thinking feels safer than acting. Asking a stranger may be mildly embarrassing: they do not hear you, they misunderstand, or you discover you were standing fifty metres from the place all along. Analysis promises to remove that risk, and it does, by making sure you never ask anyone. A flawless system: no wrong answers, and no right answers either.

## Move first, adjust later

The old entry ended with practical advice: ask the nearest breathing woman, and even if she gives the wrong answer, the important thing is to begin. The gendered joke belonged very much to the younger version of me and the tone of those entries. The advice is better simplified: ask the nearest available person. The first answer does not need to be perfect. You can check it, ask again, look for a sign. Movement gives you new information. Standing still does not.

Software has the same trap. Some developers try to design the entire system before building the smallest working piece. What if we need ten million users, seventeen protocols, or a version that runs on a refrigerator in 2042? Soon the design is magnificent and the software does not exist. A small, imperfect program that runs teaches you things that a perfect imaginary one cannot.

## Fear loves optimisation

If there is one perfect choice, delaying the decision looks responsible. You are not avoiding action; you are searching for the optimum. The search may continue forever. In a program, an endless loop is easy to recognise: it keeps running and nothing useful changes. Human loops are quieter. Should I? Maybe. But what if? Back to the beginning. The processor is your brain, and the electricity bill is your life.

That is why I still like describing social hesitation with programming errors. A segmentation fault happens when a program reaches for memory it should not touch. An endless loop happens when it never reaches its exit condition. Sometimes we crash because we reach too far, and sometimes we stay stuck because we refuse to move.

The cure is embarrassingly simple: reduce the problem. What do I need? Directions. Who can provide them? Someone nearby. Ask. Good engineering is not about the most sophisticated solution but about matching the solution to the problem. If choosing whom to ask takes longer than recovering from a bad answer, the algorithm has failed.

So ask someone. If they do not know, ask another person. The important thing is not finding the perfect first node in the search graph. It is finally moving.
