---
title: 'The Comfort Of Long Forum Conversations'
excerpt: "Why slow, messy forum threads still matter next to Stack Overflow: they capture uncertainty, keep searchable archives and build trust between people."
date: 2009-08-09
permalink: /posts/2009/08/the-comfort-of-long-forum-conversations/
tags:
  - internet
  - life
---

How do I convert a string to an integer in Python? You write `int(s)`. On Stack Overflow, which opened last September and has grown quickly, a question like this gets its answer in minutes, the best answer rises to the top, and everybody goes back to work. I use the site, and it is genuinely useful.

Still, for some things I keep returning to the older and messier forums, where the same question might take three days.

## The same question on a forum

Let us imagine how the thread would go. The first reply says `int(s)`, as it should. Then the person who asked comes back: he tried it, it worked on his machine, and now the program stops on a customer's.

Somebody asks where the string comes from. From a text file, it turns out, which is exported from an accounting program. Could he show a few lines? He shows them, and the third one contains `3,5`. That customer's computer writes decimals with a comma, and `int("3,5")` raises a `ValueError`. So does the empty line at the end of the file, as somebody else points out.

Now there are opinions. One person would replace the comma with a point. Another says that this will do terrible things to `1,000`. A third would catch the error and skip the line, which starts an argument about whether a program that works with money may skip lines. Somebody finds a thread from 2004 about the same accounting program.

The first answer was correct, and it would have been voted to the top, quite rightly. But the question was not really about converting strings. Nobody knew that at the beginning, not even the person who asked.

## Room for "it depends"

Stack Overflow is built for a clear transaction: a precise question, a good answer, finished. Long discussion is discouraged there, and so are questions of opinion. For a large class of problems it is simply the better design, and most of the time I do not even have to ask, since somebody already has.

The price is that you must know your question before you come. A forum lets you arrive with a vague complaint. It also has room for several adequate answers that depend on the situation, and for two people who disagree about them in public. While they argue, a reader learns what the choice depends on, and that is often worth more to me than knowing who won.

## Threads from 2003

Such threads have a second life. More than once I have had some obscure configuration problem and found a long chain of replies from 2003 or 2004 with exactly the information I needed, because years ago somebody had the same strange combination of hardware, software and version numbers.

Nobody had voted for those threads, and no green mark said that they were solved. They were useful because they were full of details that seemed unimportant at the time: the version of the driver, the things that had been tried without success, the message that appeared on the second attempt. A tidy answer leaves these out, but for the next person with the same bad luck they are the most valuable part of the page.

I think about this when I see conversation on the internet moving to Twitter and status updates. Some problems show themselves only after twenty replies and three days of trying, and I do not see where the record of that would be kept.

## People you have never met

The other thing I would miss is harder to describe. If you read the same forum for a while, you begin to recognize the people. One of them gives careful, long answers. Another is always confident and occasionally wrong. There is one who asks the question that everybody else forgot, and one who can turn any subject into a quarrel.

These people have probably never been in the same room, and the whole community consists of text. Even so, a kind of trust grows in it, and an answer from a familiar name reads differently from the same answer by a stranger.

It also changes the tone. Behind a technical question there is often an evening of failed attempts, or the worry of a beginner who suspects that everyone else knows this already. A short, correct answer solves the problem. A patient one that begins with "this confused me as well" does something more, and forums have more room for it.

I do not think that one of the two will or should replace the other. When I know what my question is, I am glad that the fast place exists. When I do not, I would rather go where somebody asks me to show the file.
