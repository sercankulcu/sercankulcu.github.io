---
title: 'The Value of Building Things Nobody Asked For'
excerpt: "Why personal projects nobody requested teach what professional work cannot: freedom from specifications, calibration from finishing, and permission not to scale"
date: 2025-06-28
permalink: /posts/2025/06/the-value-of-building-things-nobody-asked-for/
tags:
  - creativity
  - programming
  - projects
  - life
---

Some of my favorite personal projects started with a thought that is hard to justify: I want to see what happens if I make this. No one asked for it. No deadline. No user waiting. Sometimes no clear reason beyond the fact that the idea kept returning to my mind until I decided to try it.

I think this kind of work has value that is real but difficult to account for in professional terms.

The best-known example in our field is a newsgroup post from August 1991. A Finnish student, Linus Torvalds, told the comp.os.minix group that he was writing a free operating system for his 386 PC, "just a hobby, won't be big and professional like gnu". Nobody had asked for it. He wanted to understand his new computer and to have a Unix-like system at home. Linux is an extreme case, and that is exactly why I do not want to build the argument on it. Almost no hobby project becomes Linux, and that is not the point. The point is what the hobby gave him before anyone else cared: a deep knowledge of task switching, memory and the hardware, learned because he chose the problem himself.

## Decisions nobody makes for you

At work, most decisions are made before the code is written. A product owner decides what the feature does, an architect has chosen the database, the team has a style guide, and the deadline decides how much testing happens. These constraints are good for reliable software. They also mean a developer can work for years without choosing a data structure from scratch or deciding that a feature is not worth building.

A project nobody asked for removes all of that. Take a small PDF merger like the one in this site's apps. Before the first line of code, someone has to decide whether files are uploaded to a server or processed in the browser. The browser means no server costs and no privacy worries, but it also means the user's phone must hold every page in memory. No specification answers that, and nobody else pays for a wrong choice. That is why the lesson sticks.

The same happens with smaller questions. What should the tool show when the user has not selected anything yet? Should pages be reordered by dragging or by typing numbers? Is a dark mode worth the extra CSS? In a personal project you answer each of these alone and then live with the answer every time you use the tool. After a few rounds you develop a feel for which decisions matter, and that feel is hard to get while someone else is making them.

## The calibration that only comes from finishing things

There is a specific kind of knowledge that comes from finishing a small thing, seeing it work, and noticing what you got wrong. A small game tells you where the interaction is unclear. A personal tool tells you which features you actually use and which ones you imagined needing. A small website tells you how much maintenance even a simple site requires.

Back to the PDF merger. The core takes an hour with a good library. Then the real questions arrive: what happens with a 200-page scan that uses all the memory, with a password-protected file, with pages of different sizes, or on a phone? None of these appears in the first idea, and every one of them appears in the first week of use. Building it once teaches you how much of software is the edges around the core.

This calibration transfers to professional work. A developer who has shipped five small personal projects has a more accurate sense of what is hard, what is easy, and what is risky than one who has only worked on someone else's larger systems.

## Not everything needs to grow

A recurring temptation with personal projects that work is to scale them: add accounts, cloud storage, mobile versions, subscription options, and features for hypothetical other users. This is usually a mistake, and not just because it adds complexity. The value of a personal project that works for you is precisely that it solves your problem in your way. Turning it into a product for others changes what it is.

A one-page tool can be complete. A tiny game can be complete. A script that runs once a week can be complete.

If a small idea keeps returning to you, it probably deserves an evening. The outcome might be a useful tool, a discovered skill, or a clear understanding of why the idea wasn't quite right. Any of these is a reasonable result.

The [games](/games/) and [apps](/apps/) on this site are small projects in that spirit: a PDF merger, an image compressor, a Pomodoro timer and similar tools that each do one job in the browser and do not try to become anything bigger.
