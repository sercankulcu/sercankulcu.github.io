---
title: 'Probability and Probabilistic Reasoning'
date: 2025-12-26
description: "Kolmogorov's axioms, rival readings of probability, base-rate neglect, the Sally Clark case and calibration frame careful reasoning under uncertainty."
permalink: /nature/198-probability-and-probabilistic-reasoning/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 198
tags:
   - probability
   - uncertainty
   - bayesian-reasoning
   - reasoning
   - statistics
---

Logic asks whether a conclusion follows. Probability asks how uncertainty should be spread across the possibilities. Many real questions are not "true or false?" but "how likely?", "how confident should I be?" and "how much should this new evidence change my mind?" These are the questions of **probabilistic reasoning**, and the most common mistakes people make with them are not about difficult mathematics but about asking the wrong conditional question.

## The Rules of Probability

A probability is a number between

$$
0
$$

and

$$
1
$$

assigned to an event; near 1 means very likely and near 0 very unlikely. The modern theory rests on three axioms published by Andrey Kolmogorov in 1933. For any event $$A$$,

$$
P(A) \geq 0
$$

The whole sample space, the set of all possible outcomes, has probability one:

$$
P(\Omega)=1
$$

The third axiom is **countable additivity**. If $$A_1, A_2, A_3, \ldots$$ are events that exclude one another in pairs, then

$$
P\left(\bigcup_{i=1}^{\infty} A_i\right)=\sum_{i=1}^{\infty} P(A_i)
$$

The familiar rule for two mutually exclusive events,

$$
P(A \cup B)=P(A)+P(B)
$$

follows as a special case. Kolmogorov's insistence on the infinite version matters: it is what allows probability to handle continuous quantities, limits and the great theorems of the subject. Some Bayesians, notably Bruno de Finetti, argued for finite additivity only, and that disagreement is still discussed.

From the axioms come the working rules. The probability that A does not happen is

$$
P(\neg A)=1-P(A)
$$

so a 0.3 chance of rain means a 0.7 chance of no rain. The joint probability

$$
P(A \land B)
$$

is the probability that both happen. The conditional probability of A given B is

$$
P(A \mid B)=\frac{P(A \land B)}{P(B)}
$$

defined when

$$
P(B)>0
$$

and it is the foundation of rational updating. Events are independent if

$$
P(A \land B)=P(A)P(B)
$$

which means that learning B does not change the probability of A. For a fair coin

$$
P(H)=\frac12
$$

and two independent heads have probability

$$
P(HH)=\frac12 \times \frac12=\frac14
$$

Real systems are rarely this clean, and independence is always an assumption that has to be justified.

## What Probability Means

Probability is not possibility. An event can be possible yet extremely unlikely; possibility asks whether something can happen, probability asks how likely it is under a model. Even probability zero does not mean impossible. If a real number is chosen uniformly from an interval, every exact value has probability zero, yet some value is chosen. Likewise an event can happen "almost surely", with probability 1, without being true in every conceivable case.

What the numbers mean is philosophically contested. The **frequentist** view ties probability to long-run frequencies: a fair coin has probability 1/2 for heads because the proportion of heads approaches 1/2 over many tosses. This suits repeatable experiments. The **Bayesian** view treats probability as a rational degree of belief, so it can also apply to single events such as "will it rain tomorrow?" or "is this hypothesis correct?" A third view treats some probabilities as **objective chances**, physical features of the world; quantum mechanics is the usual example, where probability may describe genuine indeterminism rather than ignorance. In classical mechanics, by contrast, a system has a definite state and probability expresses only what we do not know about it.

## Bayes' Theorem and the Base Rate

Bayes' theorem tells us how to update belief in a hypothesis H after seeing evidence E:

$$
P(H \mid E)=\frac{P(E \mid H)P(H)}{P(E)}
$$

The **prior**

$$
P(H)
$$

is the belief before the evidence and can encode background knowledge and base rates. The **likelihood**

$$
P(E \mid H)
$$

asks how expected the evidence would be if H were true. The **posterior**

$$
P(H \mid E)
$$

combines the two.

A medical test shows why priors matter. Suppose a disease affects 1% of people, the test detects 99% of true cases, and it gives a false positive for 5% of healthy people. Out of 10,000 people, 100 have the disease and 99 of them test positive. Of the 9,900 healthy people, 495 also test positive. So of the 594 positive results, only 99 are real, about 17%. A positive result from a "99% accurate" test leaves the patient more likely healthy than ill. The common mistake is to focus on $$P(\text{positive} \mid \text{disease})$$ and ignore $$P(\text{disease})$$; this is **base-rate neglect**, and at heart it confuses a conditional probability with its inverse.

The same confusion in a courtroom is the **prosecutor's fallacy**: treating

$$
P(E \mid Innocent)
$$

as if it were

$$
P(Innocent \mid E)
$$

A tiny chance of the evidence arising if the defendant were innocent does not mean a tiny chance that the defendant is innocent. In the English case of Sally Clark, convicted in 1999 of killing her two baby sons, an expert witness told the jury that the chance of two cot deaths in such a family was about 1 in 73 million. The figure wrongly treated the two deaths as independent, and it was presented in a way that invited the jury to read it as the chance of innocence. The Royal Statistical Society publicly criticised its use, and her conviction was overturned in 2003, mainly because medical test results had not been disclosed to the defence.

Bayes' rule is often easier to use in odds form: posterior odds equal prior odds times the **likelihood ratio**,

$$
\frac{P(E \mid H_1)}{P(E \mid H_2)}
$$

In the medical example, the prior odds of disease are 1 to 99, and the likelihood ratio of a positive result is 0.99 divided by 0.05, about 20. The posterior odds are about 20 to 99, or roughly 1 in 6, which agrees with the count above. The likelihood ratio measures how strongly evidence discriminates between hypotheses, and in odds form one can watch evidence accumulate step by step. This is also how induction and inference to the best explanation become quantitative. Instead of saying that evidence "supports" H, we ask how much it should change $$P(H)$$. A hypothesis that predicts the evidence strongly gains support, though prior plausibility and simplicity still matter.

Intuition fails in other places too. The Monty Hall problem, discussed earlier in the series, shows that the process generating information matters, not just the number of doors left. And in a group of only 23 people, the probability that two share a birthday is just over 50%, under the usual simplifying assumptions, because 23 people form 253 pairs. With enough opportunities, rare events become expected, which is worth remembering whenever a coincidence seems too strange to be chance.

## Decisions, Calibration and Limits

Probability guides decisions through **expected value**. If outcome $$i$$ has value $$v_i$$ and probability $$p_i$$, then

$$
E[V]=\sum_i p_i v_i
$$

Because people do not value money linearly, and most care more about losing 1000 dollars than about gaining the same amount, decision theory uses utility in place of raw value. The economist Frank Knight, in *Risk, Uncertainty and Profit* (1921), separated risk, where the probabilities are known, from uncertainty, where they are not. Most real decisions involve some of the second, so probability models still need judgment.

Probabilities can be checked. A forecaster is **well calibrated** if, of all the events she gives 70%, about 70% happen. People are generally overconfident: the ranges they give are too narrow. The **Brier score**, proposed by the meteorologist Glenn Brier in 1950, measures forecast quality as the mean squared difference between the forecast probability and the outcome, 1 or 0. It rewards both calibration and resolution, the ability to give different forecasts to different situations. Weather services and forecasting tournaments use such scores to make probabilities accountable.

Two theorems explain why probability connects to the observed world. The **law of large numbers** says that, under suitable conditions, averages of independent observations approach the expected value as observations accumulate, which is why frequencies stabilise. The **central limit theorem** says that sums of many small independent contributions, suitably scaled, tend toward a normal distribution, which is why bell curves appear so often.

Probability also has limits. Correlation, which probability describes well, does not establish causation. Modern causal inference, associated especially with Judea Pearl, adds structure that asks what would happen under intervention, separating seeing X from doing X. And every probability is relative to a model. Are the observations independent, identically distributed, stable over time? If the assumptions change, the numbers change, and mathematical precision does not remove the need for judgment.

Some formal systems combine logic and probability directly, replacing "P is true" with "P has probability at least 0.9", which is useful for uncertain knowledge bases. Modern machine learning is probabilistic through and through: models estimate probabilities of classes, sequences and hidden variables, and even deterministic neural networks are usually trained with probabilistic objectives. Across all of these uses, probability does not remove uncertainty. It gives it a structure, so that conditioning correctly, respecting base rates and stating assumptions openly become the measures of reasoning well.
