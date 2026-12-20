---
title: 'Validity and Soundness'
date: 2025-12-09
description: "Validity asks whether a conclusion follows and soundness whether the premises are true too, shown with countermodels, modus ponens and its invalid imitations."
permalink: /nature/181-validity-and-soundness/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 181
tags:
   - validity
   - soundness
   - deduction
   - arguments
   - logic
---

Two arguments can reach the same conclusion for completely different reasons. One may be logically impeccable; the other may arrive there by accident. Logic separates these cases with two ideas that answer two different questions. **Validity** asks whether the conclusion follows from the premises. **Soundness** asks whether it follows from premises that are actually true. Much confused reasoning comes from treating these as one question.

## Validity: A Claim About Every Possible Case

A deductive argument is **valid** if it is impossible for all its premises to be true while its conclusion is false. Validity does not ask whether the premises are true. It asks what would have to be the case if they were. Consider: all mammals are animals; all whales are mammals; therefore all whales are animals. Strip the content away and the pattern remains: all A are B; all C are A; therefore all C are B. Whatever we put in place of the letters, true premises will never lead to a false conclusion. That is why validity survives any change of subject matter.

The same structure works with absurd content. "All moons are made of cheese; Europa is a moon; therefore Europa is made of cheese" is perfectly valid. The first premise is false, and so is the conclusion, but the inference itself is flawless. An argument is **sound** when it is valid *and* all its premises are true: all mammals are warm-blooded; dolphins are mammals; therefore dolphins are warm-blooded. A sound argument guarantees a true conclusion. The cheese argument is valid but unsound, and the difference shows something important: formal reasoning alone can never establish its own premises. Those have to come from observation, definition or other arguments.

Validity can also fail when every statement is true. "All dogs are animals; cats are animals; therefore cats are dogs" has true premises and a false conclusion, so it is invalid; sharing a category does not imply identity. And an invalid argument can even have a true conclusion. "Paris is in France; 2 + 2 = 4; therefore the Earth orbits the Sun" contains only true claims, yet the premises give no support to the conclusion. True statements do not rescue bad inference.

These examples point to an asymmetry. To show that an argument is valid, we must show that *no* interpretation makes the premises true and the conclusion false. To show that it is invalid, one such interpretation is enough. This is called a **countermodel**. The dogs-and-cats argument is easy to refute because the actual world already provides one. In harder cases the logician's job is to invent a situation, real or imagined, in which the premises hold and the conclusion fails.

## Valid Forms and Their Imitations

The most common errors involve "if... then". The classic valid pattern is **modus ponens**:

$$
P \rightarrow Q
$$

$$
P
$$

$$
\therefore Q
$$

Its partner **modus tollens** runs from the conditional and the denial of $$Q$$ to the denial of $$P$$. For example: if the server is online, its status page responds; the status page does not respond; therefore the server is not online. This is valid, but notice that it is only as good as the conditional premise. If the status page can fail while the server is running, the conclusion is not guaranteed, because the argument is then unsound, not invalid.

Each valid form has an invalid imitation. **Affirming the consequent** concludes $$P$$ from $$P \rightarrow Q$$ and $$Q$$: if it rains, the street is wet; the street is wet; therefore it rained. A sprinkler or a burst pipe would make the premises true and the conclusion false, which is a countermodel. **Denying the antecedent** concludes $$\neg Q$$ from $$P \rightarrow Q$$ and $$\neg P$$: it did not rain, so the street is not wet. The same sprinkler refutes it. Both errors come from reversing a condition. If $$P$$ is sufficient for $$Q$$, then $$Q$$ is necessary for $$P$$, but nothing says $$Q$$ is sufficient for $$P$$; the direction of a conditional matters.

## When Formal and Ordinary Meanings Part Ways

Formal validity depends on reading the logical words, "all", "some", "not", "if", "and", "or", in a fixed way. When ordinary language shifts their meaning, an argument that looks valid may not be. The conditional is the clearest case. In classical propositional logic, $$P \rightarrow Q$$ is the **material conditional**, defined only by truth values: it is false in exactly one case, when $$P$$ is true and $$Q$$ is false, and true in the other three.

| $$P$$ | $$Q$$ | $$P \rightarrow Q$$ |
|---|---|---|
| true | true | true |
| true | false | false |
| false | true | true |
| false | false | true |

Everyday "if" usually carries more: a causal link, relevance, or an order in time. "If the Moon is made of cheese, then 2 + 2 = 4" is true as a material conditional, because the consequent is true, but it sounds wrong in conversation because the two parts have nothing to do with each other. A related surprise is **vacuous truth**. "All square circles are blue" counts as true in classical logic, since there are no square circles to serve as exceptions. The result feels strange because ordinary speech expects a universal claim to be about something. Logicians have built relevance logics and other systems to capture the richer everyday meaning, but the classical definition remains the standard because it is simple and fully precise.

The gap works in both directions. An argument can be formally valid and still misleading in practice, and an argument can be reasonable even when it resists neat formalization. Logic provides one layer of evaluation; real reasoning also needs evidence, relevance and context.

## All or Nothing, More or Less

For a given formalization, deductive validity is all-or-nothing. An argument is valid or invalid; there is no "mostly valid" in classical logic. Inductive arguments are judged differently, on a scale from weak to very strong, because their premises make the conclusion probable rather than certain. For that reason "valid" and "sound" are normally reserved for deduction. The inductive counterparts are **strong**, for an argument whose premises give high probability to its conclusion, and **cogent**, for a strong argument whose premises are also acceptable. Keeping the vocabulary separate stops people from calling a good generalization "valid" or dismissing it for not being so.

## Soundness One Level Up

The words reappear at a higher level, in metalogic. If a conclusion is true in every model in which the premises are true, it is a semantic consequence of them. A proof system offers a different notion, derivability by rules. A proof system is called **sound** if everything it can derive is semantically valid, so that it never proves a falsehood from truths; it is **complete** if every semantically valid conclusion can be derived. Kurt Gödel proved in 1929, in his doctoral dissertation, that first-order logic has a complete proof system. Calling a whole proof system sound is related to, but different from, calling one argument sound, and later pieces will return to it.

All of this rests on keeping two questions apart: does the conclusion follow, and are the premises true? A valid deduction guarantees its conclusion only when the premises are granted. Much of science and daily life, however, has to go further than its premises, generalizing from cases or guessing at causes, and that is where deduction meets its two companions, induction and abduction.
