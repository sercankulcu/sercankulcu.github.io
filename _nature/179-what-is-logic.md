---
title: 'What Is Logic?'
date: 2025-12-07
description: "Logic is presented as the study of what follows from what, covering validity by form, the Wason selection task, proof and the family of logics."
permalink: /nature/179-what-is-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 179
tags:
   - logic
   - reasoning
   - inference
   - validity
   - philosophy
---

Logic is often described as the study of correct reasoning. That is a good beginning, but it is not precise enough. Logic asks a narrower question: what makes a conclusion *follow* from premises? It studies the structure of inference while setting aside much of the subject matter, and this abstraction is exactly what makes it useful in philosophy, mathematics, computer science, the sciences and everyday thinking alike. My claim in this piece is that one idea carries almost all of the weight: an argument is good in the logical sense when its form leaves no room for true premises and a false conclusion. Most of what follows is that idea seen from different sides.

## Form Before Content

Reasoning moves from some claims to another claim. Take a familiar example: all mammals are warm-blooded; whales are mammals; therefore whales are warm-blooded. Now replace the content with letters: all A are B; C is an A; therefore C is a B. The pattern still works, whatever A, B and C stand for. Logic studies this form. The same insight goes back to Aristotle, whose syllogistic in the fourth century BCE was the first systematic attempt to classify which patterns of "all", "some" and "no" produce reliable conclusions.

An **inference** is a step from premises to a conclusion. Some inferences guarantee their conclusions if the premises are true; this is **deduction**, as in the old example of Socrates: all humans are mortal, Socrates is human, so Socrates is mortal. Others only make the conclusion probable, as when we generalize from observed cases (**induction**) or propose the most plausible explanation for what we see (**abduction**). The difference is not a matter of confidence but of what could go wrong. If all humans are mortal and Socrates is human, there is no way left for Socrates to escape. If every swan you have seen is white, a black swan can still turn up, as it did for Europeans when Dutch explorers reported black swans in Western Australia in 1697. Induction and abduction are indispensable, but their conclusions stay open to revision, and "logic" in the broad sense covers all three kinds of support.

In logic an **argument** is not a quarrel but a structured set of claims: premises offered as reasons, and a conclusion they are meant to support. Its building blocks are usually **propositions**, contents that can be true or false. "Snow is white" and its translation into Turkish or German are different sentences, but they express the same proposition, and logic generally cares about the proposition rather than the wording.

## What Logic Is Not

Logic is not psychology. People reason with shortcuts, biases and mistakes, and psychologists study how that actually happens. The best-known demonstration is Peter Wason's selection task from 1966. Four cards show E, K, 4 and 7, and each has a letter on one side and a number on the other. The rule to test is: if a card has a vowel on one side, it has an even number on the other. Which cards must be turned over? Most people choose E, or E and 4. The correct answer is E and 7, because only a vowel hiding behind the 7 could break the rule, while the 4 can break nothing whatever is behind it. In typical runs of the experiment only about one person in ten gets it right. The task shows how far ordinary reasoning can drift from the standard, and also why the standard is needed: without logic we would have no way to say that the common answer is wrong. Nor is logic rhetoric. An invalid argument can be very persuasive, and a valid one can leave an audience cold. Rhetoric asks what convinces; logic asks whether the conclusion follows.

Most importantly, logic is not simply about truth. Consider: Paris is in France; therefore Rome is in Italy. Both claims are true, yet the premise gives no support at all to the conclusion. Truth and inference must be kept apart. Logic captures the link between them with the idea of **validity**: an argument is valid when there is no possible situation in which all the premises are true and the conclusion is false. A valid argument with true premises is called **sound**. Validity is therefore a claim about possibility, about every case consistent with the form, and not about how the world happens to be. An argument can be valid with false premises (all fish can fly; a whale is a fish; so a whale can fly) and invalid with true ones, as the Paris example shows.

## Symbols, Consequence and Proof

Natural language is ambiguous, so formal logic introduces controlled symbols that make the structure explicit. The relation between premises and conclusion is called **logical consequence**. We write

$$
P_1, P_2, \ldots, P_n \models C
$$

to say that $$C$$ follows semantically from the premises: it is true in every interpretation that makes them all true. There is also a second, syntactic route. A conclusion may be derivable from the premises by mechanical rules of proof, written

$$
P_1, P_2, \ldots, P_n \vdash C
$$

The two symbols ask different questions. The first is about all possible interpretations, which may be infinitely many; the second is about a finite chain of steps that anyone can check line by line. For ordinary first-order logic, Gödel proved in 1929 that the two coincide: whatever follows semantically can also be derived. That this needed a proof at all shows that they are genuinely different notions.

The simplest rules of proof are familiar from daily life. **Modus ponens** says that from $$P \rightarrow Q$$ and $$P$$ we may conclude $$Q$$: if the alarm is set, it will ring; it is set; so it will ring. **Modus tollens** says that from $$P \rightarrow Q$$ and $$\neg Q$$ we may conclude $$\neg P$$. Tempting patterns that look similar but are not valid are called **fallacies**; the best known is concluding $$P$$ from $$P \rightarrow Q$$ and $$Q$$, which is called affirming the consequent. The definition of validity shows exactly why it fails. We only need one situation with true premises and a false conclusion. Suppose the alarm was not set but rang anyway, because someone ran a test. Then $$P$$ is false and $$Q$$ is true, so $$P \rightarrow Q$$ is true, $$Q$$ is true, and the conclusion $$P$$ is false. One counterexample is enough to sink the form, whatever the content. This is the practical value of the definition: to show that an argument is invalid, you do not argue about the topic, you build a single case. **Formal logic** studies such patterns in symbolic systems with explicit rules, while **informal logic** studies arguments as they appear in ordinary language, where context and unstated assumptions matter. Both are needed: one gives precision, the other handles the mess of real discussion.

## Many Logics, Many Uses

**Classical logic** rests on a few principles. Every proposition is either true or false (bivalence), a proposition and its negation cannot both be true (non-contradiction), and for every proposition either it or its negation holds (excluded middle). Other logics keep the core idea of validity but change the language or the assumptions. Modal logic adds necessity and possibility, temporal logic adds time, deontic logic adds obligation and permission, and fuzzy logic allows degrees of truth. Intuitionistic logic, which grew out of L. E. J. Brouwer's work in the early twentieth century, drops the law of excluded middle: showing that it is impossible for every number to fail a test no longer counts as proof that some particular number passes it. Logic is not one fixed system but a family of formal tools, and choosing among them is partly a question of what kind of reasoning you want to model.

Whether logic describes reality itself or only the structure of our thinking and representations is an old philosophical question. Some see logical laws as norms of rational thought; others see them as abstract truths about structure. Either way, logic has become part of our machinery. In 1854 George Boole published an algebra of logical operations, and in 1937 Claude Shannon showed in his master's thesis that Boolean algebra could describe electrical switching circuits. Every digital circuit since then implements logical operations, programming languages are built on conditions, and automated theorem provers manipulate formal statements directly.

Logic also became the foundation of mathematics, which depends on proof. In the late nineteenth and early twentieth centuries, Frege, Russell and Hilbert tried to formalize axioms, derivations and theorems completely. In 1931 Kurt Gödel showed that this project has built-in limits, and logic turned to examining itself. All of this rests on the plain question this piece began with. Good reasoning needs two things, reliable premises and reliable inference, and logic is the discipline that studies the second. In my view that division of labour is its real strength. Logic cannot tell you whether your premises are true; that is the job of observation, testimony and experiment. What it can do is guarantee that nothing is lost on the way from premises to conclusion, and show you, with a single counterexample, when something has been.
