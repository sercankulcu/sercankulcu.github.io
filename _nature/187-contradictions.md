---
title: 'Contradictions'
date: 2025-12-15
description: "Contradiction, explosion and triviality are explained with Russell's letter to Frege, then compared with how science, law and paraconsistent logics cope."
permalink: /nature/187-contradictions/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 187
tags:
   - contradiction
   - consistency
   - logic
   - reasoning
---

A contradiction occurs when a claim and its negation are both accepted: $$P$$ and $$\neg P$$ at once. In ordinary life a contradiction is usually a sign of confusion, changing beliefs or missing information, and we deal with it without much drama. In classical logic it is far more dangerous. A single contradiction can bring down the whole system, and understanding why tells us a lot about how inference works.

## What Counts as a Contradiction

Classical logic assumes that a proposition and its negation cannot both be true in the same respect at the same time. This is the **principle of noncontradiction**. Aristotle, in Book IV of the *Metaphysics*, called it the firmest of all principles, one that anyone must already rely on even to argue against it. Without it, the ordinary difference between one alternative and another starts to collapse.

It helps to be precise about where a contradiction lives. If one person says $$P$$ and another says "not $$P$$", they disagree, but neither of them holds contradictory beliefs. A contradiction arises only when the same system, whether a person, a theory or a database, endorses both. Some contradictions are explicit: "the door is open" and "the door is not open", asserted under the same conditions. Many are hidden and appear only through inference. Someone who believes that all mammals are warm-blooded, that whales are mammals, and that whales are not warm-blooded has never said "$$P$$ and not $$P$$", but the contradiction follows in two steps. For this reason consistency is a property of a whole collection of claims. A set of statements is **inconsistent** if a contradiction can be derived from it, even when no single sentence in it looks contradictory.

Many apparent contradictions disappear once the hidden qualifiers are made explicit. "This object is moving" and "this object is not moving" can both be true relative to different frames of reference. "The store is open" and "the store is closed" can both be true at different times. "That person is tall" and "that person is not tall" may reflect a borderline case of a vague word rather than a real logical conflict. A genuine contradiction needs the same proposition under the same relevant conditions; ambiguity of frame, time or meaning can imitate it.

## Explosion

Why should one contradiction matter so much? Perhaps it reveals a single false assumption, and the rest of the theory is fine. In classical logic, however, the damage spreads everywhere because of the principle of **explosion**, known in Latin as *ex contradictione quodlibet*, "from a contradiction, anything follows". Symbolically,

$$
P,\ \neg P \vdash Q
$$

for any proposition $$Q$$ whatsoever. The standard derivation, which C. I. Lewis presented in the 1930s but which goes back to medieval logicians, takes only two steps. From $$P$$ we may infer $$P \lor Q$$, since a disjunction is true if either part is. Then, since $$\neg P$$ also holds, disjunctive syllogism removes the first option and leaves $$Q$$. The exact rules differ between proof systems, but the result is standard in all classical ones.

The consequence is **triviality**. A formal system is trivial if every statement is provable in it. In a trivial system $$2+2=4$$ and $$2+2=5$$ are both theorems, and the system no longer separates truth from falsehood at all. This is the deepest reason mathematicians care about consistency. If the axioms of arithmetic or set theory were inconsistent, every theorem and its negation would be provable, and ordinary proof would mean nothing. Foundations therefore ask whether a system can be shown to be consistent, a question that turns out to be surprisingly subtle, as later essays on Gödel show.

History offers one famous case. In 1902, just as the second volume of Gottlob Frege's *Basic Laws of Arithmetic* was going to press, Bertrand Russell wrote to him showing that Frege's rule for forming sets led to a contradiction. Frege added an appendix admitting the problem, and the episode forced mathematicians to rebuild set theory on more careful axioms. The paradox itself is discussed in [the essay on paradoxes](/nature/189-paradoxes/); what matters here is that a contradiction hidden in a natural-looking assumption was enough to threaten a whole foundation.

## Living With Inconsistency

Real reasoning rarely explodes. Scientific models sometimes give contradictory predictions: one part of a climate or engineering model says a temperature will rise, another part, under the same conditions, says it will fall. Nobody concludes that anything at all follows. The conflict is treated as a diagnosis, pointing to a bad assumption, incompatible approximations or a model used outside its valid range. Contradictory evidence works the same way. If one experiment finds an effect and another finds none, reality is not logically inconsistent; there may be measurement error, different conditions or simple sampling variation. We have to distinguish inconsistent reports from contradictory facts.

Large databases contain conflicting records all the time, such as two different addresses for the same customer, and a useful system has to keep working anyway. Legal systems face conflicts between rules and resolve them with principles of priority: a later law overrides an earlier one (*lex posterior*), a specific rule overrides a general one (*lex specialis*), and courts interpret the texts to reduce the conflict. People, too, hold beliefs that cannot all be true together and still reason quite well, apparently by keeping the conflicting beliefs in separate compartments. This is one reason classical logic is better seen as a standard for good reasoning than as a description of how minds work. Psychologists have studied the other side: Leon Festinger's theory of **cognitive dissonance** (1957) describes the discomfort conflicting beliefs cause and the ways people respond, by changing a belief, rationalising, or avoiding the conflict. Logic asks whether beliefs are consistent; psychology asks how minds cope when they are not.

Some logicians have built this tolerance into formal systems. **Paraconsistent logics**, developed by Stanisław Jaśkowski in 1948 and Newton da Costa in the 1960s among others, reject explosion: they do not allow an arbitrary $$Q$$ to be inferred from $$P$$ and $$\neg P$$. This makes it possible to reason inside inconsistent information, keeping a local conflict local, something classical logic cannot express because its explosion is global. A more radical view, **dialetheism**, defended especially by Graham Priest, holds that some contradictions are actually true, with the Liar sentence ("this sentence is false") as the main candidate. Most logicians do not accept dialetheism, but paraconsistent logic is useful whether or not one does.

## Contradiction as a Tool

A contradiction is not only a failure; it can also carry information. Proof by contradiction deliberately assumes the opposite of what we want to prove and shows that this assumption leads to inconsistency, so the same phenomenon that threatens a system can also establish theorems. In science, anomalies that conflict with a theory mark the edge of its validity. In philosophy, paradoxes expose commitments we did not know we had.

A few distinctions keep the idea clear. A contradiction is a logical conflict of the form $$P$$ and $$\neg P$$, while a paradox is broader: it may produce a contradiction, but it may also produce a true but counterintuitive result, so not every paradox is a contradiction. Impossibility is not the same thing either. The phrase "a square circle" describes something that cannot exist, but a system only becomes inconsistent if it actually asserts that something is both square and circular. Finally, consistency is not truth. A carefully written novel can describe a perfectly consistent world that does not exist, and a consistent scientific theory can still be false. Consistency is necessary for most serious reasoning, but it is far from sufficient. Classical logic treats a contradiction as a catastrophe, alternative logics soften that response, and either way a contradiction forces us to look closely at how our rules of inference are built.
