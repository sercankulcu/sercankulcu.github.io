---
title: 'Temporal Logic'
date: 2025-12-22
description: "Prior's tense logic and Pnueli's use of it lead to LTL and CTL, safety and liveness, fairness and model checking, with uses in chips and distributed systems."
permalink: /nature/194-temporal-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 194
tags:
   - modal-logic
   - time
   - verification
   - computation
---

Ordinary logic treats propositions as if their truth never changed. Many claims are not like that. "The door is open" may be true now, it was false earlier, and it may be true again later. "The server is running" can flip between true and false many times in a day. Classical propositional logic has no way to express this, so **temporal logic** adds operators for time. The idea goes back to the philosopher Arthur Prior, who developed "tense logic" in the 1950s and 1960s. In 1977 the computer scientist Amir Pnueli saw that the same tools could describe how programs behave over time, and the field changed direction. Pnueli received the Turing Award for this work in 1996.

## The Basic Operators

Notation varies, but four future-time operators are standard. **G P** means P is always true from now on. **F P** means P will eventually be true. **X P** means P is true at the next moment. **P U Q** means P stays true until Q becomes true.

$$
G P
$$

says that P holds at every future point. "The safety valve is never open at the same time as the ignition valve" is a property of this kind.

$$
F P
$$

says that at some future point P holds, as in "every submitted request is eventually answered".

$$
X P
$$

says that P holds in the next state. "Next" makes sense for discrete systems such as software states or digital circuits, where the system moves from one state to the following one in steps. For continuous time it is less natural unless time is cut into steps.

$$
P\ U\ Q
$$

says roughly that P continues to hold until Q becomes true. "The warning light remains on until the fault is cleared" is an example. Until is the most expressive of the four: F can be defined from it, since "eventually P" is the same as "true until P".

Temporal logic can also include past-time operators such as "previously", "always in the past" and "since". Prior's original tense logic used them, but many applications in computing manage with the future alone.

## Linear and Branching Time

In **Linear Temporal Logic**, or LTL, time is one path of states: state 0, then state 1, then state 2, and so on forever. There is one unfolding history, and a formula is evaluated along it. A system satisfies an LTL property if every one of its possible runs, taken separately, satisfies it.

But futures may branch. From one state, several next states may be possible, for example because two processes can be scheduled in either order. **Branching-time logics** represent the future as a tree. The best known is **Computation Tree Logic**, or CTL, introduced by Edmund Clarke and Allen Emerson in 1981. CTL combines temporal operators with path quantifiers: **A** means "on all paths" and **E** means "on some path". So **AG P** says that P always holds on every path, and **EF P** says that there is some path on which P eventually holds.

The difference matters in nondeterministic systems. "On every possible future, the request is eventually answered" is a guarantee. "There is some future where the request is answered" only says that success is possible. EF P is useful for checking that a state is reachable at all, for instance that a reset state can always be reached again, and this is something LTL cannot say. In the other direction, some LTL properties, especially fairness conditions, cannot be written in CTL. The logic CTL* contains both.

These choices reflect assumptions about time itself. Is there one future or many possible futures? Is time discrete or continuous? A formal language must choose, and the choice is partly metaphysical and partly an engineering decision about what the model needs to capture. Temporal logic does not compete with physics, which studies time as part of spacetime; it only formalizes the order and persistence of propositions.

## Safety, Liveness and Fairness

The most useful distinction in practice is between two kinds of property. A **safety property** says that something bad never happens: two trains never occupy the same block of track, a locked account never authorizes access. Safety is about forbidden states, and a violation can always be shown by a finite run that ends in a bad state. A **liveness property** says that something good eventually happens: a request eventually receives a response, a process waiting to enter its critical section eventually gets in. A violation of liveness can only be shown by an infinite run in which the good thing never comes.

Both are needed. A system that never does anything is perfectly safe and perfectly useless. Deadlock is the classic liveness failure: two processes each hold a resource and wait forever for the other's. Every individual state may look correct, yet nothing ever progresses. A property such as "whenever a process requests the resource, it eventually gets it" exposes the problem, and only a logic that talks about sequences of states can express it.

Verification often also needs **fairness assumptions**. In a model, one process might in theory be postponed forever while the others keep running. A real scheduler usually guarantees that every ready process eventually runs. Fairness constraints remove these unrealistic paths, so that the checker does not report failures that cannot happen.

## Model Checking

Temporal logic became powerful because formulas can be checked automatically against a model of a system's states and transitions. This is **model checking**, developed independently around 1981 by Clarke and Emerson in the United States and by Jean-Pierre Queille and Joseph Sifakis in France. The tool asks a precise question: does every allowed execution satisfy the property? If not, it produces a counterexample, a concrete run that breaks the rule, which is often more useful to an engineer than a yes. Clarke, Emerson and Sifakis shared the 2007 Turing Award for this.

The main obstacle is the **state explosion problem**. A system with n components that each have a few states can have a number of global states that grows exponentially in n. Practical tools rely on clever representations, such as binary decision diagrams, on abstraction, and on checking only the part of the state space that matters.

In hardware design, temporal properties such as "a request implies an eventual grant", "reset eventually clears the state" and "forbidden signal combinations never occur" are written as machine-checkable requirements. After the Pentium division bug of 1994 cost Intel hundreds of millions of dollars, formal verification became a standard part of chip design. Software verification applies the same ideas to concurrent and distributed programs, which are temporal by nature: messages arrive late, out of order or not at all, and correctness depends on the sequence of events, not on any single state. Leslie Lamport's TLA+, based on a temporal logic of actions, is used for this; Amazon engineers have described using it since 2011 to find subtle bugs in the designs of services such as DynamoDB and S3.

## Beyond Verification

Temporal specifications also appear outside verification. A planning agent may be told "eventually reach the destination while always avoiding hazards", and planning then becomes a search for a path that satisfies the formula. A robot may be told to visit room A, then room B, while never entering zone C, and LTL is one way to turn such instructions into a controller. AI systems more broadly need guarantees about sequences rather than single actions: never reveal secret data, eventually complete the assigned task, do things in the required order.

Human language is full of temporal words such as "yesterday", "soon", "always" and "until", but they are vague and depend on context. Temporal logic keeps only a few of these ideas and makes them exact. Once truth can change from moment to moment, a logic needs to say what holds now, next, eventually and always, and that small vocabulary turned out to be enough to describe much of what we want from machines that run for a long time. Time, though, is not the only thing that makes truth relative; what is true can also differ from what a given agent knows, which is the subject of the next piece.
