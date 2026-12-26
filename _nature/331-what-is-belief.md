---
title: 'What Is Belief?'
date: 2026-05-08
description: "Belief appears as a propositional attitude with mind-to-world fit, graded by credences, woven into Quine's web, often fragmented, and possibly held by machines."
permalink: /nature/331-what-is-belief/
chapter: 18
chapter_title: 'Belief, Patterns, and Uncertainty'
order: 331
tags:
   - belief
   - epistemology
   - representation
   - cognition
   - philosophy
---

You believe that the Earth orbits the Sun. You believe that your keys are on the table. You may believe that a friend will keep a promise. These three beliefs differ in source and confidence, but they share something: each one shapes how you will act. If you believe the keys are on the table, that is where you walk when you need them. A belief, then, is not just a sentence you might say aloud. It is a state that guides how an agent interprets the world and moves through it.

This essay opens a new part of the series, about belief, knowledge, skepticism and uncertainty. Its central question is how a finite mind should decide what to believe. Before we can ask that, we need a clearer idea of what a belief is.

## Attitudes, representations and kinds of belief

Philosophers usually call belief a **propositional attitude**. A proposition is the content that can be true or false, such as *it will rain tomorrow*. Different sentences, including translations into other languages, can express the same proposition. Toward that content a person can take different attitudes: believe it, doubt it, deny it, hope for it. Belief is the attitude of taking the content to be true. This already shows a basic point of epistemology: belief is a psychological state, while truth is a feature of the world. You can believe something false, and the belief is no less a belief for that.

Another way to describe the same thing is as **representation**. To believe the door is locked is to carry a model of the world in which the door is locked, and that model guides action: you look for the key or choose another exit. Elizabeth Anscombe, in *Intention* (1957), gave a famous illustration of what makes such states special. A man goes shopping with a list, and a detective follows him writing down what he buys. If the two lists differ, the error is in different places. The detective's record should be changed to match the world; the shopper's purchases should be changed to match the list. Beliefs are like the detective's record: they have a **mind-to-world direction of fit**. Desires are like the shopping list, with a **world-to-mind** direction of fit. Intentions add a commitment to act. *The door is closed* is a belief, *I want it open* is a desire, and *I will open it* is an intention.

Most of our beliefs are not active at any given moment. You believe that Paris is in France even while you think about something else; this is a **dispositional** belief. When the thought "the meeting is at three" suddenly comes to mind, that is an **occurrent** belief. Some beliefs are **explicit**, so you can state them; others are **implicit** and show up only in behavior. Implicit bias is the hard case. A person may sincerely endorse equality while showing automatic biased associations, and philosophers disagree about whether such associations count as beliefs at all. It is also useful to separate belief from nearby states. A scientist who says "assume an ideal gas" is **accepting** a claim inside a model, not believing that real gases are ideal. A guess, such as "heads", is a weak commitment that you would not call a belief. Imagining a dragon, or crying over a character in a novel, involves representing something without believing it. Children pretending that a cardboard box is a spaceship hold two models at once and do not confuse them.

## Degrees of belief

Ordinary language treats belief as on or off. Real cognition seems graded: you can be 55 percent sure of one thing and 95 percent sure of another. Bayesian epistemology models this with **credences**, degrees of belief that behave like probabilities:

$$
P(\text{rain tomorrow}) = 0.7
$$

How do on-off beliefs relate to credences? The simplest answer is a threshold: believe a claim when your credence is above, say, 0.8. Henry Kyburg's **lottery paradox** (1961) shows why this is harder than it looks. In a fair lottery with a million tickets, your credence that any given ticket will lose is above the threshold, so you should believe of each ticket that it will lose. But you also believe that one ticket will win. The set of beliefs that the threshold produces is inconsistent. Later essays return to lotteries for other purposes; here the point is only that the link between graded and all-out belief is not straightforward.

## How real minds hold beliefs

Ideally, beliefs would be consistent and would respond to evidence. Human belief systems are not tidy databases. When beliefs and actions clash, people feel what Leon Festinger called **cognitive dissonance** (1957), and they often reduce it by changing the belief rather than the behavior. Beliefs can survive after their original evidence has been discredited, and desire can shape what we accept: you want the test result to be good, and soon you believe it probably is. [A later essay on why humans believe strange things](/nature/336-why-humans-believe-strange-things/) looks at these biases closely. What matters here is that belief formation is often motivated, not purely logical.

Beliefs also never stand alone. To trust a thermometer reading, you rely on a background belief that the thermometer works. W. V. O. Quine argued in "Two Dogmas of Empiricism" (1951) that our beliefs form a **web**, and that experience tests the web as a whole rather than one statement at a time. When something goes wrong, we can revise at different points. Beliefs near the edge of the web are easy to give up; beliefs near the center, tied to identity or to a whole theory, resist change. Formal belief-revision theory, especially the AGM framework of Alchourrón, Gärdenfors and Makinson (1985), studies how a rational agent should expand, contract or revise a set of beliefs with minimal disruption.

Much of the web comes from other people. You believe things about distant countries, history and science that you have never checked. No one can verify everything, so knowledge is social and trust in experts, records and institutions is central to it. Authority is a legitimate source when it is competent and reliable, but it can be abused, and belief should not become obedience. Some beliefs also work as signals of group membership. For these, correcting a fact can feel like an attack on identity, which is one reason factual disputes become so heated. Memory, the other great source, is reconstructive rather than a recording, and beliefs built on it inherit its distortions.

Inconsistency in real minds may be more organized than it looks. David Lewis described his own case: he believed that Nassau Street in Princeton ran roughly east to west, that the railway ran roughly north to south, and that the two were parallel. Each belief was active in different situations, and they never met. This suggests that belief is **fragmented**: the mind contains partly separate clusters, and contradictions survive because the clusters are rarely activated together. A person may reason one way at work and another way at home. Herbert Simon's idea of **bounded rationality** gives the background. With limited memory and time, agents "satisfice" rather than optimize, and the rationality of their beliefs is approximate.

Pathology shows the limits from another side. A **delusion** is a firmly held belief that resists strong counterevidence. A **hallucination** is a perception without a matching external cause. They can come apart: a person can hallucinate and know it is a hallucination, just as you can look at the Müller-Lyer illusion, see one line as longer, and still believe the lines are equal. Confidence alone never guarantees truth.

## Can machines believe?

A simple program can store `door_locked = true`. Is that a belief? A functionalist may say yes in a minimal sense, if the stored value plays the role of a belief in guiding behavior. Others ask for more: a database holds information, but it does not act on it, update it on its own, or care whether it is true. Artificial agents in uncertain environments come closer. They maintain a **belief state**, often a probability distribution over possible states of the world, for example

$$
P(s_1)=0.6,\quad P(s_2)=0.4
$$

and choose actions with this uncertainty in mind. A robot with a wrong map behaves according to a false representation, which is functionally very like a false belief. What such systems may still lack is understanding, but humans also hold many beliefs they understand only shallowly.

Modern predictive-processing theories in neuroscience blur the line further. On these views the brain constantly predicts its sensory input, and perception itself is a hypothesis about causes, so the border between perceiving and believing is less sharp than it seemed. Either way, a loop appears. Beliefs guide actions, actions produce new observations, and observations update beliefs. A good agent does not just hold beliefs but manages that loop, asking what evidence it has, how confident it should be, and what would change its mind.

Belief is cheap, in the sense that anyone can believe anything, sincerely and with great confidence, and still be wrong. It can be explicit or implicit, graded or all-out, consistent or fragmented. What it cannot do on its own is guarantee that the world is as it says. Something more has to be added before a belief deserves to be called knowledge.
