---
title: 'Book Suggestions For Software Engineers'
excerpt: "Software engineering books I recommend most, from The Pragmatic Programmer and Clean Code to design, computer fundamentals and projects, and how to use them."
date: 2019-08-12
permalink: /posts/2019/08/book-suggestions-for-software-engineers/
tags:
  - self-improvement
  - productivity
---

Software engineers spend a lot of time learning from screens — documentation, source code, issue trackers, tutorials, and online discussions. Books offer a different pace. They allow one author to develop an idea fully, without competing with notifications and search results, and without the pressure to be immediately practical that tutorials often carry.

Here are the books I find myself recommending most often, with what I think each one is actually teaching.

## On craft and habits

**The Pragmatic Programmer** (Andrew Hunt and David Thomas, 1999) is about judgment, not syntax. The "pragmatic programmer" is someone who thinks about the long-term consequences of small decisions — naming, coupling, automation, duplication. The advice about "don't repeat yourself" and "make it easy to change" sounds obvious until you see how rarely projects actually follow it. Worth rereading every few years because the lessons look different as you gain experience. A 20th anniversary edition, revised by the same authors, is available as a beta e-book this year, with the printed edition due in the autumn; if you have not read the original, it may be worth waiting for.

**Clean Code** (Robert Martin, 2008) focuses specifically on the small scale: naming variables and functions, keeping functions short, writing code that reads like prose. Not every rule is universally correct — Martin is sometimes too prescriptive — but the underlying question "is this code communicating clearly?" is one that improves your work when you ask it consistently.

**Code Complete** (Steve McConnell, 2004) is a broader and more systematic treatment of software construction. At 900 pages it is a reference as much as a reading book. The sections on naming, defensive programming, and the psychology of debugging remain practical.

## On changing existing code

**Refactoring** (Martin Fowler, 1999; second edition 2018) is a catalogue of small, safe steps for improving the structure of code without changing what it does: extract a function, rename a variable, replace a conditional with polymorphism. The second edition uses JavaScript instead of Java. Its real message is about rhythm: change the design in tiny steps, run the tests after each one, and never mix refactoring with adding features in the same step.

**Working Effectively with Legacy Code** (Michael Feathers, 2004) starts from a definition I find very useful: legacy code is code without tests. The book is a set of techniques for getting such code under test, for example finding "seams" where you can replace a dependency without editing the code around it. Most working engineers spend more time in old code than in new code, and this is the book that admits it.

**A Philosophy of Software Design** (John Ousterhout, 2018) is short and argues one main idea: the enemy is complexity, and the best defence is "deep" modules, with a simple interface hiding a lot of functionality. It disagrees with some of Clean Code, especially the preference for very small functions, and reading the two together is a good exercise in thinking for yourself.

## On design patterns and systems

**Design Patterns** (Gamma, Helm, Johnson, Vlissides — "the Gang of Four", 1994) named the vocabulary of object-oriented design: singleton, factory, observer, decorator, strategy, and eighteen more, twenty-three in all. The shared names are still the book's main gift: "use an observer here" ends a long discussion in five words. Read it with some distance, though. Singleton is now widely seen as a global variable with a nicer name, and several patterns exist mainly to work around the limits of C++ and Java in the early 1990s. Peter Norvig argued as early as 1996 that most of the twenty-three become simpler or disappear in more dynamic languages, and with lambdas in Java 8 a Strategy is often just a function.

**Introduction to Algorithms** (Cormen, Leiserson, Rivest, Stein — "CLRS", 2009 third edition) is the standard reference for algorithms and data structures at the level of analysis and proof. Not a book to read cover-to-cover, but essential to have and to understand at least the core sections: sorting, graph algorithms, dynamic programming, data structures.

**Designing Data-Intensive Applications** (Martin Kleppmann, 2017) explains how databases, replication, partitioning, transactions and stream processing actually work, and what each design gives up. It is the best book I know for understanding why a system behaves strangely under load or after a network failure. It also cites its sources carefully, so it doubles as a map of the research behind modern data systems.

## On understanding computers

**Code** (Charles Petzold, 1999) builds from Morse code and switches to transistors, logic gates, adders, and finally a working computer — conceptually, without hardware. If you have ever felt that you understand programming but not what programming is running on, this book closes that gap. Accessible and genuinely illuminating.

## On software projects and organizations

**The Mythical Man-Month** (Frederick Brooks, 1975, revised 1995) is about the social and organizational problems of large software projects. The central argument — that adding engineers to a late project makes it later — remains correct and still regularly violated. The essays on conceptual integrity, the distinction between essential and accidental complexity, and "plan to throw one away" are as relevant as when they were written.

## Where to start

If I had to choose only three for someone in their first job, I would pick The Pragmatic Programmer for habits, Working Effectively with Legacy Code for the code they will actually meet, and Designing Data-Intensive Applications once they start working on systems with a database behind them. CLRS and Code Complete are better kept nearby and opened when a specific question comes up.

## How I use this list

I do not expect anyone to read all of these. The test I use for a technical book is simple: did it change something I do on an ordinary working day? Refactoring, for example, should change the size of your commits, and Working Effectively with Legacy Code should change where you start when you meet an old system. If a book does not pass that test after a few months, it was probably the wrong book at the wrong time, and that is fine. Try its ideas in the code you are writing now, and move on.

**Sources:** [The Pragmatic Programmer, 20th Anniversary Edition (InformIT)](https://www.informit.com/store/pragmatic-programmer-your-journey-to-mastery-20th-anniversary-9780135957059), [Design Patterns in Dynamic Languages (Peter Norvig, 1996)](https://norvig.com/design-patterns/)
