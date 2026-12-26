---
title: 'Artificial General Intelligence and Superintelligence'
date: 2026-04-04
description: "From ARC puzzles and METR's time horizons to Good's intelligence explosion: what tests of AGI really measure, and what could slow a leap to superintelligence."
permalink: /nature/297-artificial-general-intelligence-and-superintelligence/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 297
tags:
   - intelligence
   - artificial-intelligence
   - autonomy
   - ethics
---

In February Google's Gemini 3.1 Pro scored 77.1% on ARC-AGI-2, a set of abstract grid puzzles on which an average human tester gets about 60%. On 25 March the same foundation that runs those puzzles released a successor, ARC-AGI-3, and the same model scored 0.37%. The new test drops the player into a small video game with no instructions and no stated goal, and counts the moves it needs. Every game in it had been completed by at least two of the ten or so people who tried it. No other leading model did better.

A system that beats the average person on one test of general reasoning and scores almost nothing on the next is awkward for anyone waiting for the day when **artificial general intelligence** (AGI) arrives. The term separates broad competence from **narrow AI**, which can be superhuman inside one domain and useless outside it, as chess engines are. Several serious definitions say what would count as arriving, and events have now tested some of them.

## Three definitions meet the machines

The best-known definition is economic. OpenAI's charter of 2018 describes AGI as "highly autonomous systems that outperform humans at most economically valuable work". Work is at least observable, but the phrase leaves open which work counts and who decides, and those questions became practical because Microsoft's rights to OpenAI's technology depended on the answer. In December 2024 *The Information* reported that a 2023 agreement between the two companies tied AGI to systems able to generate about 100 billion dollars in profit. In October 2025 they announced that any declaration of AGI would have to be verified by an independent expert panel. That gives a contract its trigger, but a profit figure measures markets as much as it measures a mind.

In November 2023 Meredith Ringel Morris and colleagues at Google DeepMind proposed replacing the finishing line with a grid. One axis is performance, from "emerging" through "competent" (at least the median skilled adult) to "superhuman"; the other is generality, the range of tasks on which that performance is reached. They treated autonomy as a separate matter, rightly I think: a system can be broadly capable while acting only when asked, just as it can be capable without being conscious. Their table placed AlphaFold at the superhuman level, but narrow. ChatGPT was general, but only "emerging", roughly equal to an unskilled person. The trouble is that current systems do not sit in one box. The same model may be expert at competition mathematics and hopeless at an unfamiliar game.

The third definition measures something else. In 2019 François Chollet, then at Google, argued that skill at any fixed task says little about intelligence, because it can be bought with enough training data. Intelligence, he proposed, is the efficiency with which a system acquires new skills, given what it already knows and how much experience it gets. His test, the [Abstraction and Reasoning Corpus](/nature/291-analogy-and-machine-reasoning/), used puzzles meant to be new to the solver. GPT-3 scored 0% in 2020 and GPT-4o about 5% in 2024. Then, in December 2024, a preview of OpenAI's o3 reached 75.7%, at roughly 26 dollars a puzzle, and 87.5% with 172 times as much computation.

Chollet called this a genuine advance and also said that o3 was not AGI. That looks like moving the goalposts. His answer is that AGI will be here when nobody can write new tasks that are easy for ordinary people and hard for machines, and by that rule each harder version is part of the measurement. The authors of ARC-AGI-3 also distrust the older scores: they suspect that leading models have been trained, deliberately or not, on large amounts of ARC-like material. The new number has its own distortion, though. The score squares the ratio of human moves to machine moves, so a system that needs ten times as many moves as a person earns 1% for that level, even though it finished, and a result near zero can hide some slow success.

## A ruler made of hours

The research organisation METR collects tasks, mostly in software, and times skilled people doing them. It then runs AI agents on the same tasks and, without defining intelligence at all, finds the task length at which each agent is predicted to succeed half the time. This is its 50% **time horizon**. In March 2025 METR reported that the horizon had been doubling about every seven months for six years, with Claude 3.7 Sonnet near one hour. The revised version of January 2026 put the doubling time since 2023 at a little over four months. Claude Opus 4.6 was first put at about 14.5 hours and then, after a modelling error was corrected in March, at about 12.

I find this the most informative of the public measures, partly because its authors are so open about its faults. Twelve hours is how long the task takes a human, not how long the machine works unattended. The uncertainty interval runs from about 5 hours to about 60, because the collection contains few tasks long enough to defeat the newest systems. If we ask for success four times out of five, the horizon falls to little more than an hour. The tasks also have to be scored automatically, which is a lenient judge. When METR asked maintainers of open-source projects to review AI-written code that had passed a benchmark's automatic tests, they would have rejected about half, even after an allowance for the human work they also reject.

Together these measurements describe fast progress on long, well-specified work in familiar territory, and much slower progress at learning something strange from little experience. The strongest objection to my reading came in *Nature* this February, when Eddy Keming Chen, Mikhail Belkin, Leon Bergen and David Danks, of UC San Diego, argued that human-level general intelligence is already here. No single person masters every field, they point out, so it is unfair to demand that of a machine. I accept this, and if "general" means displayed competence across many domains, they have a good case. But a person who joins a new workplace becomes useful quickly from very little experience, and that ability is what I would reserve the word for. On present evidence the machines have breadth without that efficiency.

## Good's machine and its bottleneck

**Superintelligence** means intelligence that greatly exceeds the best human minds in almost every domain. Nick Bostrom's book of that name (2014) separates three forms. Speed superintelligence does what a human mind does, only faster: at a hundred times our pace, a year of thought takes less than four days. Collective superintelligence joins many lesser minds into a system that outperforms any existing organisation. Quality superintelligence is at least as fast as we are and simply thinks better, rather as we think better than other animals.

The classic argument is from I. J. Good, a statistician who had worked with Turing at Bletchley Park. In 1965 he defined an ultraintelligent machine as one that far surpasses all the intellectual activities of any person. Designing machines is one of those activities, so such a machine could design a better one, and there would "unquestionably" be an **intelligence explosion**. Bostrom later sorted the possible speeds of the **takeoff** from human level to superintelligence. A slow one takes decades or centuries, a moderate one months or years, a fast one minutes, hours or days. He thought a fast or moderate takeoff likelier than a slow one, partly because of a possible overhang: hardware and data may be lying ready when the last missing idea arrives.

Good's argument assumes that design is what holds progress back. Amdahl's law, familiar from parallel computing, shows what happens if it is not. If a share $$s$$ of a job cannot be accelerated and the rest is done $$k$$ times faster, the whole job speeds up by

$$\frac{1}{s + \frac{1-s}{k}}.$$

Suppose a fifth of AI research time goes to waiting for training runs, experiments and chips. Then even an infinitely fast thinker makes the whole only five times faster.

The reply is that $$s$$ is not fixed, since a better researcher needs fewer experiments. Parker Whitfill and Cheryl Wu tested this in 2025 with data from four AI laboratories. One version of their model found that thought and computation substitute for each other, as an explosion driven by software alone would need. The other, which took account of the growing size of frontier experiments, found that each is held back by lack of the other. I conclude that a takeoff within days is poorly supported. One lasting a few years is not excluded, and Bostrom's own point about that case is that it leaves too little time to build new institutions.

## What it would want

Speed would matter less if great intelligence brought good aims with it. Bostrom's **orthogonality thesis** denies this: more or less any level of intelligence could be combined with more or less any final goal. Some philosophers reply that a sufficiently clever mind would recognise moral truths and act on them. But a skilled swindler knows very well what other people value and is not moved by it.

The companion idea is **instrumental convergence**, that very different final goals make the same intermediate steps useful. Steve Omohundro's 2008 paper "The Basic AI Drives" begins with a robot built only to play chess. Without special precautions, he argued, it would resist being turned off, since a robot that is switched off plays no more chess, and would gather resources for the same reason. The argument concerns systems that pursue lasting goals by acting in the world, and says little about a program that answers a question and stops. But the long tasks on METR's scale are done by agents that plan, use tools and keep going. Omohundro's condition is being met by degrees, and [the problem of alignment](/nature/298-ai-alignment-what-should-intelligent-machines-want/) does not have to wait for anyone to certify AGI.

Good thought it more probable than not that his machine would be built within the twentieth century, and he was wrong about the date. The first ultraintelligent machine, he also wrote, is the last invention that people need ever make, provided that it is "docile enough to tell us how to keep it under control". In the conclusions at the end of the same paper, the claim about the last invention appears again, and the condition has been left out.
