---
title: 'The Barber Paradox'
excerpt: "The Barber Paradox retells Russell's Paradox as a village story, showing how a self-referential rule contradicts itself and why careful definitions matter."
date: 2012-01-15
permalink: /posts/2012/01/the-barber-paradox/
tags:
  - mathematics
  - paradox
---

The Barber Paradox is a simple story that carries the same logical problem as Russell's Paradox. A village has one barber, and he follows a strict rule: he shaves all men in the village who do not shave themselves, and only those men. At first, the rule seems clear.

<img width="200" height="125" alt="barber paradox" src="/images/posts/the-barber-paradox.webp" style="float: left; margin-right: 10px;" />

Then we ask one question. Who shaves the barber?

If the barber shaves himself, then he is not a man who does not shave himself. According to the rule, the barber should not shave him. But if the barber does not shave himself, then he belongs to the group of men who do not shave themselves. According to the same rule, the barber must shave him.

Both possibilities contradict the definition. The conclusion is not that shaving is mysterious. The conclusion is that such a barber cannot exist under that exact rule.

## The paradox behind the story

The story is a popular way to explain a problem Bertrand Russell found in 1901. Consider the set of all sets that are not members of themselves. Is that set a member of itself? If it is, then by its own definition it should not be. If it is not, then it meets the condition and must be. It is the barber's question, with sets in place of men.

In 1902 Russell described the problem in a letter to Gottlob Frege, who was finishing the second volume of his work on the foundations of arithmetic. Frege's system allowed any clearly stated condition to define a set, and Russell's set is defined by a perfectly clear condition. Frege added an appendix admitting that the foundation of his work had been shaken.

## Why Russell did not like the barber

The barber version is often credited to Russell, but he said it had been suggested to him by someone else, and he did not think it was a true copy of his paradox. He was right, and the difference is worth seeing.

For the barber, the contradiction has an easy exit: there is simply no such barber. Nothing forces him to exist. We can describe a village with that rule, find the contradiction, and conclude that no real village can have it. The argument is just a proof by contradiction.

Russell's set has no such exit. In naive set theory, every clear condition is supposed to define a set, so the set of all sets that are not members of themselves must exist. The contradiction is therefore not in a story about a village but in the theory itself. Mathematicians had to change the rules. Russell's own answer was a theory of types, in which a set can only contain things of a lower level, so the question "does this set contain itself?" cannot even be asked. The axioms now standard in set theory, due to Zermelo and Fraenkel, take another route: a condition can only pick out elements from a set that already exists, so the dangerous "set of all sets" is never built.

## Why I like it anyway

Even if it is not a perfect copy, the barber is a good doorway. It replaces abstract sets with people and a razor, and the structure is easy to see: a definition refers to itself and produces a contradiction. I enjoy paradoxes like this because they show that ordinary language can hide difficult logical structures.

We often accept a sentence because each individual word seems understandable. But when we test the definition carefully, the whole construction may collapse. This is useful beyond philosophy. In mathematics, programming, law and everyday communication, a poorly designed rule can create cases that were never considered. The barber never existed. But the problem he gives us is very real.

**Sources:** [Russell's Paradox (Stanford Encyclopedia of Philosophy)](https://plato.stanford.edu/entries/russell-paradox/), [Barber paradox (Wikipedia)](https://en.wikipedia.org/wiki/Barber_paradox)
