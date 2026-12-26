---
title: 'Causality: Why Correlation Is Not Enough'
date: 2025-08-17
description: "Confounders, reverse causation, Hill's criteria, randomized trials, Pearl's causal graphs and natural experiments show how to move from correlation to cause."
permalink: /nature/067-causality-why-correlation-is-not-enough/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 67
tags:
   - causality
   - statistics
   - experiment
   - possible-worlds
---

Two things move together. Does one cause the other? Sometimes it does, and sometimes it does not, and telling the two situations apart is one of the most important skills in science. A correlation reveals a pattern; a causal claim says something about the structure that produces the pattern, and in particular about what would happen if we changed part of it. Confusing the two leads to false explanations, bad policy and medicine that does not work.

## Why Things Move Together

Two variables are correlated when their values vary together in a systematic way: as X rises, Y tends to rise, or tends to fall. The relationship can be strong or weak, positive or negative, linear or curved. On its own it says nothing about why it exists, and there are several possible reasons.

The first is **confounding**. Ice-cream sales and sunburn cases both rise in summer, but ice cream does not burn anyone; hot, sunny weather drives both. The correlation is real while the causal reading is wrong. A confounder is a factor that influences both the suspected cause and the outcome. If coffee drinkers have higher rates of some disease, coffee might cause it, the illness might change coffee habits, smoking might increase both coffee drinking and disease risk, or several of these might combine. Until confounders are dealt with, the correlation cannot pick out one causal path.

The second is **reverse causation**. People who take more medication are, on average, less healthy, but it would be absurd to conclude that medicine makes people ill. Poor health leads to medication, so the outcome is driving the exposure. A third possibility is a **common cause** of two effects: a falling barometer and gathering clouds go together because both come from a change in atmospheric pressure, not because either produces the other. Genes that influence several traits, an economic shock that hits several markets and a single pathogen that produces many symptoms all create correlations of this kind.

Finally there is chance. In a dataset with thousands of time series, some pairs will move together by pure coincidence. The lesson is not that correlation is useless, but that an association has to be tested against chance and against the causal alternatives.

## Building a Causal Case

Correlation is often the first clue. John Snow's map of the 1854 cholera outbreak in London showed deaths clustered around the Broad Street water pump decades before the cholera bacterium was widely accepted as the cause. In 1950 Richard Doll and Austin Bradford Hill showed that lung-cancer patients in London hospitals were far more likely to be heavy smokers, long before the chemistry of tobacco carcinogens was understood. Correlation is evidence; it is simply not sufficient by itself.

Several other kinds of evidence strengthen a causal case, and Hill himself listed most of them in a famous 1965 lecture. A cause should come before its effect, though precedence alone proves little: sunrise precedes breakfast without deciding what anyone eats. A plausible mechanism helps. For smoking, the chain runs from carcinogens to DNA damage to mutations that disrupt the regulation of cell growth. The absence of a known mechanism, however, does not rule a cause out, because causal evidence often arrives first, as it did with smoking. A **dose-response relationship**, where more exposure brings a larger effect, also supports causation: heavier smokers had higher lung-cancer rates, and higher radiation doses cause more biological damage.

The strongest method is intervention. Change X deliberately, hold other relevant factors as constant as possible, and see whether Y changes. In a randomized controlled trial, chance decides who receives the treatment, so known and unknown confounders are spread roughly evenly across the groups. If the groups then differ mainly in the treatment, a difference in outcomes can be credited to the treatment with much more confidence. Randomization does not guarantee a perfect answer, but it removes the most common source of error.

## Counterfactuals and the Missing World

Behind all of this lies a counterfactual question: what would have happened if X had been different? A treatment caused a patient's recovery if, under the same conditions, the patient would probably not have recovered without it. Modern causal inference makes this precise with **potential outcomes**. Each person has an outcome if treated and an outcome if untreated, and the causal effect is the difference between them. The trouble, often called the fundamental problem of causal inference, is that we can only ever observe one of the two for the same person at the same time. A patient cannot both take and not take a drug under identical circumstances. Causal inference therefore always needs design and assumptions to approximate the missing world, and a well-run experiment does so by comparing groups that are alike in everything except the treatment.

## Graphs, Mediators and Colliders

Another powerful tool is the causal diagram, a directed graph in which variables are nodes and arrows show causal influence. Writing "Smoking → Lung cancer" and "Social environment → Smoking" and "Social environment → Alcohol use" on paper forces our assumptions into the open and shows which variables to adjust for. The computer scientist Judea Pearl, who developed much of this framework, stressed the difference between seeing and doing. The probability of Y among people who happen to have X is not always the same as the probability of Y if we set X by intervention, and his notation writes the second as $$P(Y \mid do(X))$$ to keep the two apart.

The graphs reveal some counterintuitive traps. A **mediator** lies on the causal path itself: exercise may lower blood pressure partly by improving cardiovascular fitness. If we statistically control for fitness, we remove part of the very effect we are trying to measure. A **collider** is a variable caused by two others, and conditioning on it can create a false association between causes that are actually independent. Selection bias is often a collider in disguise. If both a disease and an injury can put people in hospital, then among hospital patients the two will appear negatively related, simply because anyone in the sample must have at least one reason to be there. How data enter a dataset is itself part of the causal structure. More statistical adjustment is therefore not always better; controlling for the wrong variable can introduce bias rather than remove it.

## When We Cannot Experiment

Randomized experiments are often impossible or unethical, so researchers look for **natural experiments**, situations in which something outside the researcher's control assigns exposure almost at random. Lotteries, policy thresholds, borders between regions, natural disasters and the random inheritance of genes have all been used this way. In 1994 David Card and Alan Krueger compared fast-food employment in New Jersey, which had just raised its minimum wage, with neighbouring Pennsylvania, which had not, a design known as **difference-in-differences**. It assumes that the two groups would have followed parallel trends without the policy. In a **regression discontinuity** design, treatment depends on whether a score crosses a cut-off, and people just above and just below the line are compared as if they had been randomly sorted. An **instrumental variable** affects the exposure, is unrelated to the hidden confounders and influences the outcome only through that exposure. Such methods can give strong evidence, but their assumptions are strong too and often hard to check.

Time-series analysts speak of **Granger causality** when the past of one variable improves the prediction of another beyond that variable's own past. The name is misleading: predictive precedence is useful, but a hidden common cause or a badly specified model can produce it without any real causal link.

## Causation in Physics and in Probability

Physics seems to offer cleaner causal structures, with forces changing motion and fields acting on particles. Relativity even turns causality into geometry: an event can influence another only if the second lies inside or on its future light cone, so events separated in a spacelike way cannot exchange signals. Yet causation is subtle even here. Fundamental equations are largely time-symmetric, and entangled quantum particles show correlations stronger than any local hidden-variable theory allows, as John Bell showed in 1964 and experiments have since confirmed. Those correlations cannot be used to send signals faster than light, and interpretations still differ about what they mean. Quantum theory strains classical intuitions without simply abolishing causal order.

Causes also need not guarantee their effects. Smoking raises the risk of cancer, but not every smoker gets cancer; vaccination lowers the risk of disease without guaranteeing immunity. Causes often change probabilities, and deterministic causation is only one special case. It also helps to separate necessary from sufficient causes. Oxygen is necessary for ordinary combustion but not sufficient, and a genetic variant may raise disease risk while being neither necessary nor sufficient.

There is no button that turns correlation into causation. Every causal conclusion rests on assumptions about variables, pathways, sampling and background knowledge, and good causal science states those assumptions and tests them where it can. Correlation describes how things vary together; causation describes how changing one part of a system would change another under specified conditions. Moving from the first to the second takes temporal order, intervention, mechanism, explicit causal models, counterfactual reasoning and converging lines of evidence. The difference is not statistical decoration but a different kind of claim, and once we take causation that seriously, it becomes natural to ask whether everything, including quantum events and the universe itself, must have a cause at all.
