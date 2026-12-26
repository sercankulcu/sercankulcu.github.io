---
title: 'What Are The Latest Trends In Software Development?'
excerpt: "A September 2022 view of software trends sorted into normal, still developing and overstated, from TypeScript and Rust to Web3, the metaverse and AI coding."
date: 2022-09-13
permalink: /posts/2022/09/what-are-the-latest-trends-in-software-development/
tags:
  - career
  - software
---

Every autumn there are lists of the latest trends in software development, and every autumn they put very different things side by side: a programming language, a business model, a word that somebody invented in the spring. Then people ask which of them they should learn. So here is my own list for September 2022, sorted in another way: what has already become normal, what is real but not finished, and what I think is oversold.

## Already normal

Nobody should call the **cloud** a trend any more. A new project today usually starts on somebody else's servers, with a managed database and storage that is rented by the gigabyte, and a team that wants its own machines has to explain why. Kubernetes belongs to this group too, although many small projects that use it would be happier without it.

**TypeScript** has made the same journey. A few years ago you had to argue for it. Now, when more than one person works on a JavaScript project, the argument is needed for leaving it out. The reason is practical: if you rename something in a large program, the compiler tells you everything you have broken, and JavaScript lets your users tell you.

**Automated tests and builds** are in the same place. A project without them feels like a project without version control ten years ago. And cloud settings are increasingly written down in files, with Terraform or something like it, and not clicked together on a web page. The advantage appears on the day something breaks and somebody asks what was changed, and by whom.

## Real, but not finished

GitHub opened **Copilot** to everyone in June for $10 a month. It suggests the next lines while you type, and developers who use it say much the same thing: it is good at code they have written many times before and helpful in a language they do not know well, and it must be watched, because it is wrong with great confidence and knows little about the rest of the project. I believe this will change how we work. I do not yet know whether it will make programs better or only longer.

**Rust** is growing slowly, which I take as a good sign. Developers have voted it the most loved language in the Stack Overflow survey seven years in a row, and AWS, Microsoft and the Linux kernel developers are putting real work into it. It promises to remove a whole class of memory errors without a garbage collector. In return the compiler refuses your program for reasons that take weeks to understand.

**Platform engineering** is the least glamorous item here. When dozens of teams each invent their own way to put software into production, a company pays for the same work dozens of times. Giving them one good, prepared road is not exciting, but in a large organization it may matter more than the choice of language.

## Oversold

A year ago we were told that **Web3** would replace the web we have. Since then the Terra currency has collapsed in a few days in May, Celsius has gone bankrupt, and many projects that promised decentralization have delivered mainly complexity. There may be good uses for the technology. I would still ask of every project what an ordinary database would have done worse.

The **metaverse** has the opposite problem: the money is there and the visitors are not. Meta lost $2.8 billion on this part of its business in the second quarter alone. The headsets are heavy, and a meeting in one is still a meeting.

**Low-code tools** are useful, and I would not laugh at them. For an internal form or a report they save weeks. But they are sold as the end of programming, and that has been announced often. When the rules become complicated, somebody has to think them through, and that was always the hard part.

## What I am watching

Two things interest me more than most items on such lists. The first is how much a small team can do now. With rented infrastructure, automatic tests and some help from tools like Copilot, two or three people can run a service that needed a department fifteen years ago.

The second is less cheerful. Last December a hole was found in Log4j, a small logging library, and half the industry spent the holidays finding out whether it was hidden somewhere in its own programs. Most teams could not answer. We build on thousands of packages written by strangers, and we are only beginning to keep a list of them.

As for what to learn, I would not follow the list, mine included. A trend is worth your time when it solves a problem you have. If you do not have the problem yet, learn how the things underneath work. They change more slowly.
