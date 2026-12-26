---
title: 'Probability, Bayesian Reasoning, and Uncertainty'
date: 2026-05-16
description: "Conditional probability, Bayes' theorem, a medical test in natural frequencies, the prosecutor's fallacy and scoring rules show how belief should change."
permalink: /nature/339-probability-bayesian-reasoning-and-uncertainty/
chapter: 18
chapter_title: 'Belief, Patterns, and Uncertainty'
order: 339
tags:
   - probability
   - bayesian-reasoning
   - uncertainty
   - statistics
   - epistemology
---

Most important questions do not come with certain answers. Will it rain tomorrow? Does this treatment work? Is this hypothesis correct? We still have to act, and we still form beliefs of different strengths. Probability gives us a language for reasoning when knowledge is incomplete, and Bayesian reasoning, in particular, tells us how belief should change when new evidence arrives. The previous essays described the ways intuition goes wrong. This one describes the tool that most clearly shows what going right would look like.

## What a Probability Means

A probability is a number between zero and one:

$$
0 \leq P(A) \leq 1
$$

where 0 means impossible and 1 means certain, both within the model being used. Everything in between expresses uncertainty. What that number actually *refers to* is a philosophical question with several answers. A frequentist reads probability as long-run frequency: saying a fair coin has probability one half of landing heads means that in many flips about half will be heads. On this view probability belongs to repeatable trials. A Bayesian reads probability as a rational degree of belief, which allows it to apply to one-off events such as whether a particular candidate will win an election. A third view treats probability as a propensity, a physical tendency of the system itself, as when a radioactive atom has a definite tendency to decay within a given time. In many practical problems these interpretations use the same mathematics and differ only in how they explain it.

The basic rules are simple. For any event $$A$$, the probability lies between 0 and 1, and the probability that it does not happen is

$$
P(\neg A)=1-P(A)
$$

If $$A$$ and $$B$$ cannot both happen, the probability of one or the other is

$$
P(A \cup B)=P(A)+P(B)
$$

and if they can overlap, the overlap must be subtracted so it is not counted twice:

$$
P(A \cup B)=P(A)+P(B)-P(A \cap B)
$$

These rules look modest, but they constrain belief. Someone whose degrees of belief break them can, in principle, be offered a set of bets that loses money whatever happens.

The idea that matters most for evidence is conditional probability, the probability of $$A$$ given that $$B$$ is known:

$$
P(A \mid B)=\frac{P(A \cap B)}{P(B)}
$$

provided that

$$
P(B)>0
$$

Two events are independent when

$$
P(A \cap B)=P(A)P(B)
$$

or, equivalently,

$$
P(A \mid B)=P(A)
$$

which says that learning $$B$$ tells us nothing about $$A$$. Independence is assumed far too easily. Medical symptoms, economic indicators and social behaviours often share hidden causes, and treating related pieces of evidence as independent makes us much more confident than we should be.

## Bayes' Theorem

From the definition of conditional probability follows the theorem named after Thomas Bayes, an eighteenth-century English minister whose essay on the subject was published in 1763, two years after his death:

$$
P(H \mid E)=\frac{P(E \mid H)P(H)}{P(E)}
$$

Each term has a name. $$P(H)$$ is the prior, the probability of the hypothesis before the new evidence. $$P(E \mid H)$$ is the likelihood, how probable the evidence would be if the hypothesis were true. $$P(H \mid E)$$ is the posterior, the updated probability after seeing the evidence. $$P(E)$$, the overall probability of the evidence, makes the probabilities of all competing hypotheses add up to one.

In practice, the theorem is easiest to use in odds form, which compares two hypotheses directly:

$$
\text{Posterior Odds}
=
\text{Prior Odds}
\times
\text{Likelihood Ratio}
$$

This separates two things that intuition tends to mix up: how plausible the hypothesis was to begin with, and how strong the new evidence is. The likelihood ratio for hypotheses $$H_1$$ and $$H_0$$ is

$$
LR=\frac{P(E \mid H_1)}{P(E \mid H_0)}
$$

If

$$
LR=10
$$

the evidence is ten times more expected under $$H_1$$ than under $$H_0$$. This makes the deepest lesson of Bayesian reasoning visible: evidence is comparative. A hypothesis is not supported just because it predicts the evidence. The question is always whether the alternatives predict it too. Evidence that every hypothesis expects equally has a likelihood ratio of one and should change nothing, however dramatic it looks.

## The Medical Test

The classic example shows how far intuition can be from the right answer. Suppose a disease affects 1 per cent of the population. A test for it has a sensitivity of 99 per cent, meaning it correctly detects 99 per cent of people who have the disease, and a specificity of 95 per cent, meaning it correctly clears 95 per cent of people who do not. You test positive. What is the probability that you have the disease, that is,

$$
P(\text{disease} \mid \text{positive})?
$$

Many people, including many doctors in published surveys, answer something close to 99 per cent. The easiest way to find the real answer is to use natural frequencies, an approach championed by Gerd Gigerenzer. Picture 10,000 people. About 100 of them have the disease, and 99 of those test positive. Of the 9,900 healthy people, 5 per cent, or 495, also test positive. That gives 594 positive results, of which only 99 are true. So

$$
P(\text{disease} \mid \text{positive})
\approx
\frac{99}{594}
\approx
16.7\%
$$

The test is excellent, yet a positive result means about a one-in-six chance of disease, because healthy people vastly outnumber sick ones and even a small false-positive rate among them produces many false alarms. Ignoring the 1 per cent prior is base-rate neglect, and it is not a minor slip: it changes the answer by a factor of six.

A closely related mistake appears in courtrooms. Suppose a DNA profile would match a random innocent person with probability one in a million. It is tempting to conclude that the probability the defendant is innocent is one in a million. That confuses

$$
P(E \mid \text{innocent})
$$

with

$$
P(\text{innocent} \mid E)
$$

In a city of several million people, a handful of innocent people would match by chance, so the match alone, without other evidence, may leave considerable doubt. This error is known as the prosecutor's fallacy, and it played a part in the wrongful conviction of Sally Clark in England in 1999, where a misleading statistic about cot deaths was presented to the jury; her conviction was overturned in 2003. The general rule is that, in general,

$$
P(A \mid B) \neq P(B \mid A)
$$

and Bayes' theorem is exactly the bridge between the two. The same applies to everyday cases. If dark clouds appear before 90 per cent of rainy days, it does not follow that 90 per cent of cloudy days bring rain. We also need to know how common rain is and how often dark clouds come without it.

## Priors, Updating and Dependence

The most common objection to Bayesian reasoning is that priors are subjective. The answer is that ignoring the prior does not remove it; it simply hides an assumption, usually a bad one. Some methods try to choose priors objectively, using symmetry or "reference" priors, and others use historical frequencies, but there is no universal rule. Good practice is to test how sensitive the conclusion is to reasonable changes in the prior. If small changes reverse the conclusion, the evidence is weak. If many reasonable priors lead to similar posteriors, the evidence is robust. Strong evidence, repeated, tends to overwhelm initial disagreement, so that people who start from different reasonable priors converge. This is one reason why replication matters so much in science.

The exception is a prior of exactly zero. Since the posterior is proportional to the prior, a belief assigned zero probability can never rise, whatever evidence appears. The statistician Dennis Lindley named the warning against this "Cromwell's rule", after Oliver Cromwell's 1650 plea to the Church of Scotland: "think it possible you may be mistaken". Probabilities of 0 and 1 should be kept for logical truths and contradictions, not for claims about the world.

It is also important to separate confirmation from acceptance. Evidence confirms a hypothesis when

$$
P(H \mid E)>P(H)
$$

which only means the hypothesis has become more probable than before, not that it has become probable. If a hypothesis starts at odds of about one in a thousand and evidence multiplies those odds by ten, it is strongly confirmed, yet it remains unlikely, at roughly one in a hundred. "The evidence supports H" can simply mean that H has become less improbable. This is exactly why extraordinary claims require extraordinary evidence. A coincidence might be ten times more likely if a particular conspiracy were real, but if conspiracies of that kind have a prior of one in a million, the posterior is still around one in a hundred thousand. Some evidence is highly diagnostic, sharply separating the hypotheses; other evidence fits almost anything. Diagnostic power matters far more than drama.

Updating is repeated: today's posterior becomes tomorrow's prior. If the evidence is handled correctly, the order in which it arrives does not affect the final result, though human judgement often shows strong order effects. Dependence must be handled with care. Two news reports that both copy the same source are not two independent pieces of evidence, and multiplying their likelihoods overcounts.

Bayesian networks represent this kind of structure explicitly, with variables as nodes and arrows showing which depend on which. Rain affects both wet grass and the number of umbrellas on the street, so those two are correlated, but once we know whether it rained the link between them largely disappears. Networks also capture a pattern called explaining away, from Judea Pearl's well-known example. A burglar alarm can be set off by a burglary or by an earthquake. Hearing the alarm makes burglary more likely; learning that there was an earthquake then makes burglary less likely again, because the alarm has already been explained. Probabilities alone, however, do not settle causal questions. Observing that X and Y go together, $$P(Y \mid X)$$, is not the same as asking what would happen if we intervened to change X, and answering the second question needs additional causal assumptions.

## Kinds of Uncertainty

Not all uncertainty is the same. Aleatoric uncertainty comes from genuine randomness in the process, such as the result of a fair die, and more data will not remove it. Epistemic uncertainty comes from lack of knowledge, such as an unknown parameter, and more information can reduce it. On top of both sits model uncertainty, the question of whether the model itself is right, which is regularly underestimated. We can manage known unknowns, the parameters we know we are unsure about; the unknown unknowns, variables and failure modes nobody thought of, are harder, and planning has to leave room for them.

Statistics expresses uncertainty in different ways depending on the school. A frequentist 95 per cent confidence interval describes a procedure: if we repeated the study many times, about 95 per cent of such intervals would contain the true value. It is often misread as saying there is a 95 per cent probability that the true value lies in this particular interval, which is not its standard meaning. A Bayesian credible interval does make that direct statement, but only given the model and the prior.

## Scoring Beliefs and Making Decisions

Probabilistic beliefs can be checked. A forecaster is well calibrated if, among all the events to which they gave 70 per cent, about 70 per cent happened. Calibration is not enough on its own: someone who always says 50 per cent may be calibrated and useless. Good forecasts are also sharp, meaning they commit to probabilities near 0 or 1 when the evidence allows. Scoring rules measure both. The Brier score, introduced by the meteorologist Glenn Brier in 1950, takes for each binary event

$$
(\text{forecast probability}-\text{outcome})^2
$$

and averages it over many forecasts, with lower scores better. The logarithmic score punishes confident errors even more harshly, since assigning a tiny probability to something that then happens costs a great deal. Both are "proper" scoring rules, meaning a forecaster gets the best expected score by reporting their honest beliefs. Philip Tetlock's forecasting tournaments, described in his 2015 book *Superforecasting* with Dan Gardner, showed that some people do consistently well, and that their habits, such as breaking problems into parts, starting from base rates and updating often in small steps, can be learned. The starting point for many of them is the "outside view": before looking at the details of a case, ask what usually happened in comparable cases.

Probability tells us what is likely; decisions also need to know what matters. Expected value combines the two:

$$
EV=\sum_i P_i V_i
$$

so a low-probability event with an enormous impact can dominate the calculation. When the value of outcomes is not linear, for instance when losing everything is far worse than twice losing half, decision theory uses utility instead:

$$
EU=\sum_i P_i U(x_i)
$$

which can represent attitudes to risk. In 1921 the economist Frank Knight distinguished risk, where probabilities are known, from uncertainty, where the probabilities themselves are unclear. Many real decisions, from climate policy to new technologies, are of the second kind, and there a single precise number can create false precision. Ranges and scenarios are often more honest than one confident figure when we have to [decide without knowing](/nature/340-how-should-we-think-when-we-do-not-know/).

Several practical techniques follow from this. A Fermi estimate breaks an unknown quantity into parts that can each be guessed, which shows which assumptions drive the uncertainty. Monte Carlo simulation samples many plausible combinations of inputs and looks at the spread of outcomes rather than a single point estimate. Sensitivity analysis asks which assumption, if changed, would change the conclusion, and that tells us where new information is worth most. Information has value only if it could change a decision; a test can be scientifically interesting and still irrelevant to what we should do.

Communication matters too. Words like "likely", "possible" and "almost certain" mean very different things to different people, and numbers can make this clearer. But numbers can also mislead: "67 per cent" suggests more evidence than "roughly two-thirds", and the precision of a figure should match the knowledge behind it. A good statement of uncertainty gives the estimate, the range around it and the assumptions it rests on. Hiding uncertainty only damages trust when predictions fail.

Bayesianism is not a machine for producing precise numbers. Poor priors and poor models produce poor posteriors, and the framework disciplines assumptions rather than removing them. Nor is it the enemy of Karl Popper's falsificationism: a bold prediction that fails has a tiny likelihood under the hypothesis, and the posterior drops sharply, which is how a severe test should work. Science rarely puts literal numbers on its theories, but the Bayesian ideal captures something true about it, that the strength of a belief should follow the record of its predictions. The greatest change probability offers is that belief no longer has to be all or nothing. We can hold degrees of confidence, compare how well rival hypotheses predicted what we saw, and move a little at a time. The aim is not certainty, which is rarely available, but beliefs whose strength matches the evidence.
