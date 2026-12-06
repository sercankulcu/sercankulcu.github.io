---
title: 'Grady Booch, A Pioneer Of Computing Technology'
excerpt: "Grady Booch's work beyond UML: the Booch method, the Three Amigos, why modeling still helps design, and his case for software that people can understand."
date: 2021-09-12
permalink: /posts/2021/09/grady-booch-a-pioneer-of-computing-technology/
tags:
  - career
  - software
---

Grady Booch is one of the most influential people in the history of software engineering, but his contributions are often reduced to "he helped create UML". That understates both what he built and what he argued for, so I want to give his work more space.

## From the Air Force Academy to Rational

Booch was born in Texas in 1955. He studied at the United States Air Force Academy, graduating in 1977, and later earned a master's degree in electrical engineering at the University of California, Santa Barbara. His early work was on large defense software, and his first book, *Software Engineering with Ada* (1983), came out of that world. Ada was designed for big, long-lived systems, and the questions it raised — how to divide a program into packages, how to hide details behind interfaces — became the central questions of his career.

He joined Rational, a young company building tools and environments for Ada, in 1981 and served for many years as its chief scientist. When IBM bought Rational in 2003, he became an IBM Fellow, and today he is IBM's Chief Scientist for Software Engineering.

## The Booch method

In the late 1980s, object-oriented programming was spreading fast, but there was no agreed way to describe object-oriented systems on paper. James Rumbaugh's OMT focused on data and class structure. Ivar Jacobson's Objectory put use cases at the center. Booch's method, described in *Object-Oriented Design with Applications* (1991, later retitled *Object-Oriented Analysis and Design with Applications*), had its own notation and its own view of process.

The notation is remembered for its dashed "cloud" shapes for classes, but the diagrams covered more than classes: object diagrams, state transition diagrams, interaction diagrams, and module and process diagrams that showed how the logical design mapped onto files and processors. On the process side, Booch separated a "macro process" — the project's overall plan, organized around a stable architecture — from a "micro process" of small, repeated cycles of identifying classes, defining their relationships and implementing them. The method was iterative at a time when many organizations still followed a strict waterfall. The 1991 book is also often cited as the first use of the term "continuous integration", although the practice he described was much less frequent than what the term means now.

## The Three Amigos and UML

Rumbaugh joined Rational in 1994 and Jacobson in 1995, when Rational bought his company. The three, soon called the "Three Amigos", began to merge their methods. The result was the Unified Modeling Language, adopted as a standard by the Object Management Group in 1997.

Each brought a different emphasis:
- **Rumbaugh** contributed OMT's strong data modeling and class diagram notation
- **Jacobson** contributed use case diagrams — describing behavior from the point of view of actors who interact with a system
- **Booch** contributed the architectural view, and his module and process diagrams fed into UML's component and deployment diagrams

UML gave the industry a common visual vocabulary: class diagrams for structure, sequence diagrams for interactions over time, state diagrams for behavior, component diagrams for physical architecture. A developer in one country could read a diagram drawn by a team in another. A class diagram in UML might look like this in text form:

```
┌─────────────────┐         ┌─────────────────┐
│    Order        │         │   Customer      │
├─────────────────┤  places │─────────────────┤
│ - id: int       │◄────────│ - name: String  │
│ - date: Date    │         │ - email: String │
├─────────────────┤         ├─────────────────┤
│ + total(): int  │         │ + orders(): List│
└─────────────────┘         └─────────────────┘
```

It shows that a customer places orders, and the attributes and methods of each, without a line of code.

## The argument about modeling that still matters

UML's reputation became complicated. In the 2000s, heavyweight processes that demanded extensive diagrams before any code was written fell out of favor, and the Agile movement reacted against documentation for its own sake. Some developers concluded that UML itself was the problem.

Booch's position was always more careful. He never argued for diagramming everything before coding. His point was that a model is useful when it helps people think together about a design before decisions become expensive to reverse. A whiteboard sketch that helps two engineers agree on the structure of a module is a model. The real question is which representation helps at which stage.

I think he was largely right, and the point was lost in the reaction against heavyweight process. Informal models — architecture sketches, data flow diagrams, a sequence diagram for a tricky interaction — remain useful even in teams that would never call themselves UML users.

## His later work

Since the UML years, Booch has written mostly about architecture. He started a long project to collect and document the architectures of real, important software systems, and he wrote the "On Architecture" column in *IEEE Software* for several years. He has also worked with the Computer History Museum on *Computing: The Human Experience*, a documentary project about how computing changed human life. He received the BCS Lovelace Medal in 2012 and the IEEE Computer Society's Computer Pioneer Award in 2016.

The idea that runs through all of this is that software is not only made to run. It is made to be understood, maintained and changed by people over many years. A system that works but that nobody on the team can confidently describe is fragile. The next change is more likely to break something, and the next person to join will be slower to contribute.

Making software understandable — which is not the same as making it simple — is a design goal he has argued for throughout his career. In 2021, with larger systems and teams that change faster than ever, I find that argument more relevant than any particular diagram notation.

The [Object-Oriented Programming with Java course](/teaching/object-oriented-programming-with-java/?lang=en) works through the same object-oriented ideas in practice.
