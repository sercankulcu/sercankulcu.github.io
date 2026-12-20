---
title: 'Deduction, Induction, and Abduction'
date: 2025-12-10
description: "Peirce's three modes of inference are compared through wet streets, Le Verrier's Neptune and Vulcan, Hume's problem and Bayes' theorem."
permalink: /nature/182-deduction-induction-and-abduction/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 182
tags:
   - deduction
   - induction
   - abduction
   - inference
   - reasoning
---

A detective sees wet pavement. A scientist sees an unexpected measurement. A mathematician begins from axioms. All three are reasoning, but they may be using different kinds of inference. Since the American philosopher Charles Sanders Peirce, who wrote about this third kind of inference from the 1860s onwards and later named it "abduction", it has been common to distinguish three: **deduction**, **induction** and **abduction**. They answer different questions, and good reasoning usually needs all of them.

## Deduction: What Must Follow

Deduction asks what must be true if the premises are true. All copper conducts electricity; this wire is copper; therefore this wire conducts electricity. A valid deduction cannot lead from true premises to a false conclusion, so deduction is **truth-preserving**. But it only preserves; it does not create. The certainty of the conclusion is conditional on the premises, and a perfectly valid deduction from false premises tells us nothing about reality.

Mathematics is the purest deductive domain: from axioms, definitions and earlier theorems, valid rules derive new theorems. Science uses deduction too, mainly to connect theory with observation. A theory plus initial conditions implies predictions: if the model is right and the parameters have these values, the measured trajectory should fall within this range. Without that deductive step, a theory could never be tested.

Deduction is often described as moving from the general to the particular, but that is only a rough picture. "Socrates is a man and Socrates is mortal, so someone is a mortal man" is deductive and moves from particular to particular. What defines deduction is necessity, not direction.

## Induction: Going Beyond the Cases

Induction moves from observed cases to broader claims. This metal expanded when heated, so did that one, and so did every metal tested, so metals generally expand when heated. Prediction works the same way: the sun has risen every morning on record, so it will rise tomorrow. Induction is **ampliative**: the conclusion says more than the premises. That is its power, and also its weakness, because new evidence can overturn it. Europeans held for centuries that all swans are white, until Dutch explorers recorded black swans in Western Australia in 1697.

David Hume set out the classic difficulty in the eighteenth century. Past regularity does not logically guarantee future regularity, and any defence of induction that says "induction has worked before" is itself an inductive argument. Philosophers still debate how best to answer this **problem of induction**. In practice, modern induction is mostly statistical: we observe a sample and infer properties of a population, relying on assumptions about how the sample was drawn and how the data are distributed. Probability makes inductive support measurable. And "particular to general" is too narrow a description, since induction also covers estimating parameters, predicting individual events and inferring causes.

## Abduction: The Best Explanation

Abduction, often called **inference to the best explanation**, starts from evidence and asks which hypothesis would best explain it. The lawn is wet, the sky is cloudy, and the rain gauge contains water, so it probably rained. This is not deduction. From "if it rained, the lawn would be wet" and "the lawn is wet" we cannot deduce that it rained; that would be affirming the consequent. Abduction does not prove one explanation but chooses among several.

Medical diagnosis is a clear example. A patient with fever, cough and fatigue is consistent with many conditions, and the physician's job is not to find any condition that fits but the best-supported one. Science works this way at its most creative moments. In 1846 Urbain Le Verrier explained irregularities in the orbit of Uranus by proposing an unseen planet, and Johann Galle found Neptune within about a degree of the predicted position. Abduction is not free guessing. Good explanations are judged by how well they fit the evidence, how simple and coherent they are, and whether their predictions succeed. Simplicity is the idea behind **Ockham's razor**, named after the fourteenth-century philosopher William of Ockham: if two hypotheses explain the same data, prefer the one with fewer assumptions. The difficulty is that "simpler" is itself hard to define.

An elegant explanation can still be wrong. Le Verrier later used the same reasoning to explain the odd orbit of Mercury with another unseen planet, which he named Vulcan. No such planet exists; the anomaly was finally explained by Einstein's general relativity in 1915. Explanatory power is evidence, not a guarantee.

## The Same Wet Street, Three Ways

One situation shows how the three modes differ. Deductively: if heavy rain fell, the open street is wet; heavy rain fell; so the street is wet. Inductively: after every storm of this kind the street has been wet; a similar storm is coming; so the street will probably be wet. Abductively: the street is wet; rain would explain this better than the alternatives; so it probably rained. The domain is the same, but the questions differ. Deduction asks what must follow, induction asks what to expect, and abduction asks what happened.

## Bayes: Weighing Explanations with Numbers

Bayesian reasoning gives a common framework for much of induction and abduction. A hypothesis $$H$$ starts with a prior probability, and evidence $$E$$ updates it according to Bayes' theorem:

$$
P(H \mid E)=\frac{P(E \mid H)P(H)}{P(E)}
$$

The term $$P(E \mid H)$$, the **likelihood**, measures how well the hypothesis explains the evidence, which is the heart of abduction. But the formula shows that a good fit is not enough; the prior $$P(H)$$ matters as well. Suppose a disease affects 1 person in 1,000, and a test detects it 99 percent of the time but also gives a false positive in 5 percent of healthy people. A positive result fits the disease hypothesis very well, yet out of every 1,000 people tested about 50 healthy people test positive against roughly 1 who is ill, so the probability of disease after one positive test is only about 2 percent. Ignoring the prior in this way is a well-documented error called **base-rate neglect**. Repeated observations update the probabilities step by step, which gives one formal account of inductive learning. It does not remove the philosophical questions, though: where the priors come from and which hypotheses are on the list in the first place are still matters of judgment.

## How the Three Work Together

Machines handle the three modes very differently. Formal deduction suits computers well: theorem provers and proof assistants follow explicit rules and can check long proofs that no human would trust themselves to verify. Induction and abduction are harder because they depend on uncertainty, relevance and choosing among models. Machine learning is mainly large-scale induction, generalizing from training data, guided by assumptions built into the model's structure; when a trained model fails, the engineer's search for the cause is a piece of abduction.

In science the three usually form a cycle. Surprising observations suggest a hypothesis through abduction; the hypothesis implies predictions through deduction; and the results of repeated tests raise or lower confidence through induction. None of the three can replace the others. Deduction alone cannot reach beyond its premises, induction alone cannot propose new ideas, and abduction alone cannot test them. The lesson of induction in particular is worth keeping: reasoning without certainty is not irrational, as long as we know how much our conclusions are worth. To make any of this precise, logic needs units smaller than whole arguments, and the next piece begins building that vocabulary with propositions and predicates.
