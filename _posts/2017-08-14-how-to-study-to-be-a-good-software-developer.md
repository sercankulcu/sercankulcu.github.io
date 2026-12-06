---
title: 'How To Study To Be A Good Software Developer'
excerpt: "A practical study path for software developers: learn one language, then data structures, then build projects, plus debugging habits and books worth reading."
date: 2017-08-14
permalink: /posts/2017/08/how-to-study-to-be-a-good-software-developer/
tags:
  - career
  - self-improvement
  - productivity
---

Learning software development can easily become overwhelming because there is always another topic to study. A programming language leads to a framework. The framework leads to databases, networking, testing, operating systems, design, and security. Each topic reveals three more.

The best response is not to learn everything at once. The best response is to build something, find where your understanding stops, and study exactly that.

## The sequence that works

Start with one programming language and learn it well enough to solve problems without constantly fighting syntax. Python and Java are both reasonable starting points in 2017: Python for its readability and accessible ecosystem, Java for its explicit types and wide use in production systems. The specific choice matters less than going deep enough to feel fluent.

Then study data structures and algorithms — arrays, linked lists, trees, hash tables, sorting, searching. Not to memorize every detail, but to understand when each structure makes sense and roughly how fast each operation is. This knowledge shapes how you design solutions. The [Data Structures course](/teaching/data-structures/?lang=en) and the [Algorithms course](/teaching/algorithms/?lang=en) on this site cover these topics.

Then build something. A project that matters to you is better than a tutorial project, because you will have to make decisions the tutorial does not cover. Building something real creates gaps in your knowledge that are specific and concrete — which are much easier to study than a general sense that you do not know enough.

Repeat: build until you find what you do not know. Study that thing. Build more.

## The debugging habit

When an error appears, read it carefully before searching. Try to form a hypothesis about what is wrong. Check the simplest possible cause first. Add print statements or use a debugger to verify what values actually are, rather than what you think they should be.

Only after you have a hypothesis that you cannot verify yourself should you search for the exact error message. Only after a genuine attempt at solving it yourself should you ask for help. This process is not a failure of learning — it is the core of learning. The frustrating period before an error makes sense is where most skill development actually happens.

## Tools that pay back early

Learn Git in the first months, not after your first lost file. Commit small changes with honest messages, and look at your own history now and then. A repository with a year of commits shows you how your thinking changed better than any notebook. Putting projects on GitHub also gives you something concrete to show later, which is worth more than a list of courses.

Write tests for the parts of your code you are afraid to touch. They do not need to be elegant at first. A handful of checks that run in a second will tell you whether yesterday's change broke something, and they force you to state what a function is supposed to do.

## Read other people's code

Most beginners only read their own code, so they only learn their own habits. Pick a small, well-maintained open-source library in your language and read it. How are files organised? How are errors handled? Where are the comments, and where are there none? You will not understand everything, and that is fine; you are building a sense of what good code looks like.

Code review works the same way. If you can find someone more experienced to look at your code, take every comment seriously, even the ones about naming. Naming is where unclear thinking shows first.

A practical note for readers in Turkey: get comfortable reading technical English. Documentation, error messages, Stack Overflow answers and most good books appear in English first, and many never appear in Turkish at all. Reading slowly with a dictionary for a few months is a cheap investment compared with years of depending on translations.

## Books worth reading slowly

Some books are dense enough that reading twenty pages builds more than reading two hundred ordinary pages. *The Pragmatic Programmer* (Hunt and Thomas, 1999) collects principles that remain useful at any career stage. *Clean Code* (Robert Martin, 2008) is an opinionated but useful treatment of what makes code readable. *Introduction to Algorithms* (CLRS, MIT Press) is the standard reference for data structures and algorithms — not necessary to read cover-to-cover, but worth consulting. *The Mythical Man-Month* (Fred Brooks, 1975) is about software projects and people, not code, and is useful earlier than most students expect.

## On collecting resources vs. studying

MIT OpenCourseWare, Coursera, edX, and similar platforms offer high-quality material. Stack Overflow answers daily specific questions. GitHub repositories contain more real code than anyone could read. These are useful resources.

But the feeling of progress from collecting resources is unreliable. Saving a tutorial to read later, following a playlist of lectures, bookmarking a GitHub repository — none of these change what you can do. They are preparation, not the thing itself.

At some point the browser needs to close and the code needs to begin. A plan that produces one hour of actual writing per day is more useful than a plan that covers all of programming and produces none.
