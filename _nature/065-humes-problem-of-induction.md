---
title: "Hume's Problem of Induction"
date: 2025-08-15
description: "Hume's argument that induction cannot be justified without circularity is set out, with replies from Popper, Bayes and Reichenbach and Goodman's grue puzzle."
permalink: /nature/065-humes-problem-of-induction/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 65
tags:
   - philosophy
   - induction
   - epistemology
   - causation
   - philosophy-of-science
---

Science depends on a simple expectation: the future will, in relevant ways, resemble the past. Water boiled at a hundred degrees yesterday and boils today, so we expect it to boil tomorrow under the same conditions. Electrons measured in one laboratory behave like electrons measured in another, and gravitational laws worked out in our corner of the solar system are applied to galaxies billions of light years away. Without this kind of generalization science would collapse into a list of past events. In *A Treatise of Human Nature* (1739–40) and again in *An Enquiry Concerning Human Understanding* (1748), the Scottish philosopher David Hume asked a question that has never been fully answered: **what justifies that expectation?**

## The Gap Between Past and Future

[The essay on the three ways of reasoning](/nature/064-three-ways-of-reasoning-deduction-induction-and-abduction/) described induction as the move from observed cases to a broader pattern. Hume's point is about the structure of that move. We have seen many instances of A followed by B, and we infer that the next A will probably be followed by B. But the conclusion says something the premises do not contain. Past regularity does not logically entail future regularity, and the space between them is the problem.

The rising sun is the standard example. The sun has risen every day in recorded history, and that record strongly supports the expectation that it will rise tomorrow. Yet nothing contradictory follows from imagining that tomorrow is different. The conclusion is highly reasonable, but it is not deductively certain. Bertrand Russell gave the point a darker form in *The Problems of Philosophy* (1912): a chicken fed every morning by the farmer comes to expect food whenever he appears, until the morning he wrings its neck. The chicken's induction was perfectly sound by its own lights. It simply did not know what kind of world it lived in.

Hume then showed that both obvious defences fail. Could induction be justified deductively? A proof would have to show that nature must continue uniformly, but we can conceive of a universe whose laws suddenly change, and conceiving it involves no contradiction. So the uniformity of nature is not a truth of logic. Could induction be justified by experience instead? Induction has worked well in the past, so it will probably keep working. But that argument is itself inductive: it infers future reliability from past reliability, and so assumes the very principle it is meant to prove. The common reply that "nature is uniform, similar causes produce similar effects" runs into the same wall. We believe nature is uniform because it has behaved uniformly in the cases we observed, which is again a move from past to future.

## Habit, Not Reason

Hume's scepticism reaches causation itself. Strike billiard ball A and ball B moves. After seeing this many times we expect the second motion as soon as we see the first. But what do we actually perceive? Hume argued that experience gives us constant conjunction, one kind of event regularly followed by another, and never a visible power or necessity linking them. The feeling that B *must* follow comes from us, not from anything we observe in the balls.

His positive account is psychological. Human beings naturally form expectations from repeated patterns; after seeing A followed by B many times, the mind anticipates B when A appears. Hume called this custom or habit. It is unavoidable, since no one can stop expecting the floor to hold them, and it is practically indispensable. But it is not a rational proof from first principles. Nature trains our expectations; reason does not justify them.

This does not mean Hume destroyed science, and he did not think so himself. He showed that the justification of induction is philosophically hard, not that induction is useless. Science can be extraordinarily successful while lacking a non-circular proof that future regularities must resemble past ones. A practice can be rationally indispensable without being deductively grounded, and that distinction is the key to most of the replies that followed.

## Attempts at an Answer

Karl Popper tried to sidestep induction altogether. On his view scientists never prove universal theories from repeated observations; they propose bold conjectures and try to refute them, and one black swan can do what a million white ones cannot. [The essay on Popper and falsifiability](/nature/072-popper-and-falsifiability/) treats this view in detail. As an answer to Hume it has two weak points. Deciding which part of a failed test to blame (the theory, the instrument, the initial conditions) depends on broader evidential judgement, not on logic alone. And even Popperian scientists trust a theory that has survived many tests more than one that has never been tested, which means past success shapes future confidence. That looks very much like induction coming back through the side door.

Bayesian epistemology gives induction a mathematical structure. We begin with prior probabilities for our hypotheses, observe evidence and update them with Bayes' theorem:

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

As long as the prior is not zero, each successful prediction that was not already certain raises the posterior probability $$P(H \mid E)$$ of the hypothesis that made it. This is a precise account of how confidence should grow, but it does not fully escape Hume. Why trust the probabilistic model? Why assume that future data come from the same process as past data? Some assumption of regularity is built in from the start.

Hans Reichenbach, in *Experience and Prediction* (1938), offered a pragmatic defence instead. If any method can find the stable frequencies in nature, induction will eventually converge on them; if nature has no stable regularities, no method will succeed anyway. So induction is justified not because it is guaranteed to work, but because it is the best strategy available in any world where prediction is possible at all. Naturalized epistemology adds that our brains evolved in environments regular enough for learning to pay off, and organisms that ignored persistent patterns did badly. That explains why we trust induction, but evolutionary success is not philosophical justification. It tells us where the trust came from, not why it is warranted. A further reply argues that the continuing success of science is best explained by nature really having stable structure, since arbitrary laws would make systematic prediction unlikely. But that argument is abductive, an inference to the best explanation, and gives no deductive certainty either. Appealing to laws of nature does not close the gap: if laws persist, induction is reliable, but we know laws persist only through repeated evidence.

## Grue and the Choice of Categories

In *Fact, Fiction, and Forecast* (1955) Nelson Goodman showed that the problem goes deeper than Hume suspected. Suppose every emerald examined before some future time T has been green, and we infer that all emeralds are green. Now define a new predicate: an object is **grue** if it is green when observed before T, or blue otherwise. Every emerald observation so far supports "all emeralds are grue" exactly as well as "all emeralds are green", yet the two predict different colours after T. Why do we project green and not grue?

Goodman's answer introduced the idea of **projectibility**. Some properties, such as green, mass or electric charge, seem fit for generalization, and others, like grue, look artificially constructed. Possible reasons appeal to natural kinds, to simplicity, to how entrenched a concept is in our language, to causal structure or to the support of scientific theory. Whatever the answer, the lesson is that past evidence alone does not mechanically fix one generalization. Induction depends on how we describe the world as well as on what we observe.

## Induction in Machines and Laboratories

Machine learning faces the same problem in a modern form. A model trained on past data must generalize to new cases, and it does so only because we assume the training data and the future data share relevant structure. When the data-generating process changes, generalization fails. Medical data from one hospital may not transfer to another, economic patterns shift, and language changes from year to year. Statisticians call this **distribution shift**. Machine learning does not escape induction; it mechanizes it, and its failures are a daily reminder that inductive success depends on stability.

Science itself rarely makes the crude claim that the future must be identical to the past. Its generalizations are conditional: under sufficiently similar conditions, and within the domain that has been tested, we expect similar behaviour. That is a weaker and more disciplined claim, and it admits boundaries. Scientists seldom stop an experiment to debate Hume, and they do not need to. But philosophy asks what makes the practice rational, and Hume's answer is that empirical knowledge rests on a bridge that cannot be built from deduction alone. We trust regularity because it has worked, because the alternatives are worse, because prediction keeps succeeding and because our whole way of knowing depends on it. None of these is a proof.

The most realistic response is fallibilist. Induction does not guarantee truth; it is a strategy that can be corrected. Expectations stay open to revision, evidence moves confidence up or down, and when a regularity fails, models change. Scientific laws are trusted because they survive increasingly severe tests, not because anyone has proved that nature cannot change. That is enough for powerful knowledge, though not for certainty. It is also not the whole of what science wants. Knowing that an eclipse or a drug's effect will recur is prediction; knowing why it happens is explanation, and the two are not the same thing.
