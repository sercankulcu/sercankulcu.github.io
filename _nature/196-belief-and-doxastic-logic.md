---
title: 'Belief and Doxastic Logic'
date: 2025-12-24
description: "Belief, unlike knowledge, can be false, so doxastic logic is explained through KD45, Moore's sentence, the lottery paradox, AGM revision and other minds."
permalink: /nature/196-belief-and-doxastic-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 196
tags:
   - belief
   - logic
   - epistemic-logic
   - agency
   - reasoning
---

Knowledge is factive; belief is not. A person can believe something false, and that single difference is enough to require a separate logic. **Doxastic logic**, from the Greek *doxa*, "opinion", studies reasoning about belief. Much of its machinery is borrowed from the epistemic logic of [the previous piece](/nature/195-knowledge-and-epistemic-logic/), so this piece concentrates on what is new: false belief, the strange sentences that belief allows, and above all the problem of changing one's mind.

## The Belief Operator

The usual notation is $$B_a P$$, read "agent $$a$$ believes that $$P$$". So $$B_{Alice}(Raining)$$ says that Alice believes it is raining, which may or may not be true. The whole difference from knowledge sits in one axiom. Knowledge satisfies

$$
K_a P \rightarrow P ,
$$

but for belief we do not assume $$B_a P \rightarrow P$$, because people are often mistaken. The semantics again uses possible worlds: a world is doxastically accessible for an agent if it is compatible with everything she believes, and $$B_a P$$ means that $$P$$ is true in all of those worlds. Suppose it is not raining, but Alice believes it is. All her belief-accessible worlds contain rain, and the actual world is not among them. In epistemic logic the actual world must always be one of the agent's open possibilities; in doxastic logic it can be left out entirely. That is the formal shape of a false belief.

## KD45 and Its Idealizations

The standard system is called **KD45**. It drops the factivity axiom of knowledge and replaces it with a consistency axiom, called D:

$$
B_a P \rightarrow \neg B_a \neg P
$$

If the agent believes $$P$$, she does not also believe $$\neg P$$; a belief set containing both would be inconsistent, and KD45 rules this out. Notice what D does not say. It does not stop Alice from believing something false, only from believing two things that cannot both be true. The other two axioms are the introspection principles already met for knowledge, now stated for belief:

$$
B_a P \rightarrow B_a B_a P, \qquad \neg B_a P \rightarrow B_a \neg B_a P ,
$$

so the agent is assumed to know her own mind perfectly. The same objections apply as before, and so does the problem of logical omniscience: a KD45 agent believes every consequence of her beliefs. Real people compartmentalize, forget and fail to notice contradictions, so doxastic logic is best read as a model of an ideal believer rather than a description of psychology.

Belief also produces puzzles that knowledge does not. G. E. Moore pointed out in the 1940s that the sentence "It is raining, but I don't believe it is raining" is odd to assert, although it could be perfectly true; it may well be raining while I wrongly think it isn't. KD45 explains the oddness. If I believed the whole sentence, then I would believe it is raining, and by introspection I would believe that I believe it, while also believing that I don't believe it. My beliefs would be inconsistent. Moore's sentence can be true, but it cannot be consistently believed by the person it is about.

## Binary Belief and Credence

Ordinary language uses "believe" across many degrees of confidence, but doxastic logic is binary: the agent either believes P or does not. Two well-known paradoxes show how coarse this is. In the **lottery paradox**, described by Henry Kyburg in 1961, it seems rational to believe of each ticket in a fair lottery of a thousand tickets that it will lose. Yet one ticket will win, so the set of all these beliefs contradicts something you also believe. In the **preface paradox**, described by David Makinson in 1965, an author believes each claim in her book but also, reasonably, believes that the book contains at least one error.

Probability offers a richer picture. Instead of the flat $$B_a P$$ we can write $$P_a(P)=0.8$$, meaning that the agent gives $$P$$ a **credence**, or degree of belief, of 80%. Credences can express near certainty, moderate confidence and real doubt. The lottery is no longer paradoxical: each ticket gets a credence of 0.999 of losing, and nothing forces those high credences to add up to a flat belief. A Bayesian agent updates credences with Bayes' theorem when evidence arrives, which is one formal ideal of rational belief change. [The piece on probabilistic reasoning](/nature/198-probability-and-probabilistic-reasoning/) develops that approach. Its cost is that real agents rarely have the numbers or the computing power it assumes.

## Changing One's Mind

When new evidence conflicts with what an agent believes, she should change her beliefs. But which ones? Beliefs form a network, and removing one may undermine many others. In 1985 Carlos Alchourrón, Peter Gärdenfors and David Makinson published the framework now called **AGM theory**, which treats this as a problem about operations on belief sets and states postulates that any rational operation should satisfy.

AGM distinguishes three operations. **Expansion** adds a new belief without removing anything; it is the simplest update, but it can produce inconsistency. **Contraction** removes a belief, and the difficulty is deciding what else must go with it. If I believe that all swans are white and that this bird is a swan, giving up "this bird is white" forces me to give up at least one of the other two. **Revision** adds new information while restoring consistency. The Levi identity, named after Isaac Levi, connects them: to revise by P, first contract by not-P, then expand by P. The guiding idea is minimal change. A rational agent gives up as little as possible.

To decide what to give up, AGM uses **entrenchment**. Some beliefs, such as basic assumptions about how the world works, are deeply entrenched; others, such as where I left my keys, are peripheral and change easily. When something must go, the least entrenched beliefs go first. Real people often do the opposite of minimal, evidence-driven change. **Confirmation bias** leads us to seek and favour evidence that protects existing beliefs, so the gap between rational revision and actual psychology is large here too.

It is worth keeping several dimensions apart. A belief can be true or false, and justified or unjustified, and these vary independently. Doxastic logic tracks the structure of what an agent believes; epistemology asks whether the beliefs deserve to be held.

## Beliefs About Other Minds

Belief operators can be nested: $$B_a B_b P$$ means that Alice believes that Bob believes $$P$$. Strategic reasoning in games, negotiations and deception depends on such layers. Psychologists study when children learn that someone else can hold a false belief. In the classic "Sally-Anne" test, a doll called Sally hides a marble in a basket and leaves; Anne moves it to a box; the child is asked where Sally will look. Most children answer correctly, "in the basket", only from around the age of four. Predicting another person's behaviour requires modelling her beliefs, not just the world.

Deception is the deliberate manipulation of someone else's belief state. A liar who knows $$\neg P$$ aims to bring about $$B_b P$$ in a listener $$b$$, and a skilled liar also works on the next layer, making sure that $$B_b \neg B_a \neg P$$: the listener should believe that the speaker does not disbelieve what he says. Groups add a further layer. Everyone believing P does not mean that everyone believes that everyone believes P, so **common belief** has the same hierarchy as common knowledge, except that the shared belief may be false. Rumours show the danger: a belief can spread through a network and be reinforced by each person's belief that others hold it, with no link to the truth. Doxastic logic keeps transmission and truth separate, which is exactly what is needed to think clearly about misinformation.

Belief also drives action. If I believe the restaurant is closed, I will not go, whether or not it is actually open. That is why decision theory needs belief states and not just facts. Yet the clean picture breaks down in cases of self-deception, where a person seems to believe P while at some level knowing not-P. Such cases suggest that human belief is layered, with different parts of the mind holding commitments that do not fit together. Doxastic logic describes how an idealized agent takes the world to be; part of its value is that it makes the distance between that ideal and our own minds easy to see.
