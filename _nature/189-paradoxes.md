---
title: 'Paradoxes'
date: 2025-12-17
description: "Quine's veridical, falsidical and antinomy types are illustrated with Zeno, Russell's set, Berry, Monty Hall, Simpson's reversal and Newcomb's problem."
permalink: /nature/189-paradoxes/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 189
tags:
   - paradox
   - logic
   - self-reference
   - infinity
   - reasoning
---

A paradox is a puzzle in which apparently reasonable assumptions lead, by apparently reasonable steps, to a result that is surprising, impossible or contradictory. That makes it different from a contradiction, which is simply $$P \land \neg P$$. A paradox may end in a contradiction, but it may also end in a conclusion that is true and only feels wrong. What makes a paradox valuable is the question it forces on us: which assumption failed, which definition was too loose, which levels were confused, or which intuition should not be trusted? Many paradoxes appear in other essays of this series, including the Liar, the Ship of Theseus and the sorites, so this essay mentions them only briefly and concentrates on what kinds of paradox there are and what each kind teaches.

## Three Kinds of Paradox

W. V. O. Quine, in his 1962 essay "The Ways of Paradox", proposed a classification that is still useful. A **veridical paradox** reaches a conclusion that seems absurd but is actually true; the surprise comes from intuition, not from the reasoning. A **falsidical paradox** appears to prove something false because of a hidden error, and it is solved by finding the bad step; the many fake "proofs" that $$1=2$$, which usually hide a division by zero, belong here. An **antinomy** is the serious case: it derives a contradiction from principles that everyone accepted as legitimate, so resolving it means changing the principles themselves.

The ancient paradoxes of Zeno of Elea show how a puzzle can move between these categories over time. To cross a room you must first cover half the distance, then half the remainder, then half again, without end. Achilles, racing a tortoise with a head start, must first reach the point where the tortoise was, by which time it has moved on a little, and so on forever. Zeno concluded that motion is impossible. The modern answer is that an infinite series can have a finite sum:

$$
\frac12+\frac14+\frac18+\cdots=1
$$

so infinitely many intervals can fit into a finite distance and a finite time. Once limits were defined rigorously in the nineteenth century, by Cauchy and Weierstrass among others, Zeno's argument looked falsidical: it assumed that infinitely many steps must take infinitely long. Some philosophers still ask whether completing infinitely many separate acts makes sense physically, but the mathematical core of the paradox is settled. It took more than two thousand years to say clearly what was wrong.

## Antinomies and Self-Reference

The most important antinomies of modern logic involve self-reference. Russell's paradox, discovered in 1901, asks whether the set of all sets that are not members of themselves is a member of itself; either answer implies the other. It showed that the unrestricted rule "any condition defines a set" is inconsistent, and modern set theory avoids it by allowing sets to be formed only inside sets that already exist. The barber who shaves all and only those men who do not shave themselves has the same structure, but here the lesson is simpler: no such barber can exist, and that is all. The difference is instructive. The barber is a description that nothing satisfies, while Russell's set came from a principle that mathematicians had good reason to trust.

A family of related paradoxes uses definitions that turn back on themselves. In the Grelling–Nelson paradox (1908), call an adjective *autological* if it describes itself ("short" is short, "polysyllabic" is polysyllabic) and *heterological* if it does not ("long" is not long). Is "heterological" heterological? If it is, it describes itself, so it is autological; if it is not, it does not describe itself, so it is heterological. The Berry paradox, which Russell published in 1906 and credited to the Oxford librarian G. G. Berry, considers "the smallest positive integer not definable in under twenty words". That phrase has fewer than twenty words, so it seems to define the number it says cannot be defined that briefly. Richard's paradox (1905) imagines listing all real numbers definable in English and then, by changing the $$n$$-th digit of the $$n$$-th number, defining a new real number that is not on the list.

What these puzzles share is that "definable in English" is not a precise mathematical notion. When definability is made precise inside a formal language, the paradoxes turn into theorems about limits. The Berry paradox, for instance, is closely related to results in algorithmic information theory showing that a formal system cannot prove that specific strings have high complexity beyond a certain bound. The same diagonal trick, used carefully, gives Cantor's 1891 proof that the real numbers cannot be listed at all, which means there are different sizes of infinity. That conclusion is surprising, but the argument is valid; it is a veridical paradox, not a contradiction. Self-reference also leads to Gödel's incompleteness theorems and to Turing's undecidability results, where a system represents itself and the representation is fed back into the system's own rules.

## Veridical Surprises

Infinity produces veridical paradoxes because our intuitions grew up with finite things. In Hilbert's hotel, an idea David Hilbert used in a 1924 lecture, every one of infinitely many rooms is occupied, yet a new guest can be accommodated: move the guest in room $$n$$ to room $$n+1$$, and room 1 is free. The Banach–Tarski paradox (1924) is the extreme case: a solid ball can be cut into finitely many pieces and reassembled, using only rotations and translations, into two balls each the size of the original. Nothing physical is duplicated; the pieces are sets so irregular that they have no volume at all, and their existence depends on the axiom of choice. The result is a theorem, which is why it unsettles people.

Probability gives the best-known everyday examples. In the Monty Hall problem, you choose one of three doors, and the host, who knows where the prize is and always opens a losing door, opens one of the other two. Should you switch? Under these rules, yes: switching wins with probability $$\frac{2}{3}$$. Your first choice was right only one time in three, and the host's action, which he could always perform, does not change that; switching wins exactly when your first choice was wrong. When Marilyn vos Savant gave this answer in *Parade* magazine in 1990, thousands of readers, including some mathematicians, wrote to tell her she was wrong. The birthday paradox is similar: in a group of only 23 people, the chance that two share a birthday is just over one half.

Simpson's paradox shows that a trend can hold in every group and reverse when the groups are combined. A 1986 study of kidney-stone treatments found that open surgery had a higher success rate than a newer, less invasive method for small stones (93% against 87%) and also for large stones (73% against 69%), yet a lower rate overall (78% against 83%). The reason is that open surgery was used mostly on the harder, large-stone cases. The arithmetic is correct; the trap is in interpreting the combined numbers.

## Paradoxes of Time, Knowledge and Choice

Some paradoxes press on concepts rather than formal rules. The grandfather paradox asks how you could travel back and prevent your grandparents from having children, since then you would not exist to make the trip. The bootstrap paradox imagines receiving a book from your future self and later carrying it back to give to your younger self, so that nobody ever wrote it. These puzzles test our assumptions about causation and consistency in time, although physics gives us no ordinary backward time travel to check them against.

The unexpected hanging is a puzzle about knowledge. A prisoner is told he will be hanged on a weekday next week and that the day will come as a surprise. He reasons that it cannot be Friday, because by Thursday evening he would know; then it cannot be Thursday either, and so on back to Monday, so he concludes the hanging cannot happen. It happens on Wednesday, and he is surprised. Quine wrote about it in 1953, and philosophers still disagree about exactly where the prisoner's reasoning breaks down.

Newcomb's problem, introduced to philosophy by Robert Nozick in 1969, is a puzzle about choice. A transparent box holds 1,000 dollars; an opaque box holds either a million dollars or nothing. A predictor with an excellent record has already put the million in the opaque box only if it predicted you would take that box alone. Causal reasoning says the money is already there or not, so take both boxes; evidential reasoning says that people who take one box almost always find a million. Decision theorists remain divided. The prisoner's dilemma is sometimes called a paradox too, because individually rational choices produce a collectively bad result, but nothing contradictory happens in it. In everyday speech "paradox" often just means a deeply counterintuitive result.

## What Paradoxes Are For

Looking across these cases, a few sources keep returning. Infinity defeats intuitions built for finite collections. Self-reference lets a system talk about itself and then trips over its own rules. Many paradoxes also come from confusing levels: object language and metalanguage, a set and an informal collection, a model and the reality it describes. The distinction between using a word and mentioning it exists largely to prevent such confusions.

A paradox often shows that a theory allows too much. Naive set theory allowed sets to be formed without restriction; a language that contains its own truth predicate allows unrestricted talk about truth. In this sense a paradox works like a stress test, and paradoxes have pushed forward calculus, set theory, logic, probability and the foundations of quantum mechanics. Not every strange result deserves the name, though. A surprising fact is just a surprising fact, and an error caused by an obvious mistake is not profound. A genuine paradox shows a real tension among assumptions we had good reason to accept, which is why it is worth taking seriously rather than dismissing as a trick.
