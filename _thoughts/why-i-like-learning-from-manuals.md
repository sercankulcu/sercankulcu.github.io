---
title: 'Manuals Teach the Questions I Did Not Know to Ask'
date: 2007-11-18
description: "Manuals teach questions we did not know to ask. Search answers a known question, while a manual shows how a whole tool fits together."
tags:
  - learning
  - technology
---

In a Unix terminal you can send the output of `sort` into `uniq` for years and be perfectly happy. The first puts the lines in order, the second drops the duplicates, and nothing is wrong. Then one day, waiting for something else to finish, you read the manual page of `sort` and find `-u`, which does both jobs in one step. Nobody had hidden the option. It was there every time you typed the longer version.

This has happened to me with one programming tool after another. I use a command for months, believe I understand it well enough, then read a few pages of documentation and discover that my clever workaround was never needed. What embarrasses me is the habit I'd built around half an understanding, and how complete that half had come to feel after enough repetition.

My first instinct with a new program or language is still to search for the exact thing I need. It works. You find an example, adapt it, and the immediate problem disappears. You can even [learn a good deal from Stack Overflow answers](/posts/2009/02/learning-from-stack-overflow/) if you read them properly. But a search box needs a question, and you can only type the questions you already have. What you never thought to ask stays invisible, and nothing on the results page tells you so.

A manual comes at the problem from the other side. It describes the tool in its own order and its own words, whether or not you asked. Even the plain Unix manual page does this. Its [conventional sections](https://man7.org/linux/man-pages/man7/man-pages.7.html), from NAME and SYNOPSIS through DESCRIPTION and OPTIONS to SEE ALSO, walk you past every option a command offers, including the ones you'd never have guessed at. SEE ALSO, at the very end, points to the neighbouring tools.

Reading like that feels slow, and it is. The speed comes later. When a new problem turns up, I may not remember the answer, but I remember that a certain part of the tool exists and roughly where it was described. Search tends to scatter my attention as well: one result, another tab, a third explanation by someone whose setup is slightly different from mine. A manual keeps me inside one structure long enough to see how the pieces fit together.

Plenty of manuals are bad, of course. They're out of date, or complete to the point of exhaustion, or arranged around the author's mental model instead of the reader's. Reading one from cover to cover can become a ritual that teaches very little, and I don't recommend it. The distinction I use is between **answer retrieval** and **model building**. If I need a date format in thirty seconds, I search. If a tool has become part of my daily work, I want to know its shape as well as today's error message, and then I open the manual.

The two fill different gaps. Search helps when I know what I don't know. The other gap, where I have no idea that there's anything to know, is the one that has cost me the most time over the years, partly because from inside it feels exactly like competence.

If there's a tool you use every day, try reading its options once, quickly, without memorising anything. Then look at SEE ALSO. For `sort`, it mentions `shuf`, which does the opposite job: it puts the lines in random order.
