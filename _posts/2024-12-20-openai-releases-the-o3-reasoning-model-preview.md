---
title: OpenAI Releases the o3 Reasoning Model Preview
excerpt: "OpenAI's December 2024 o3 preview: its 87.5% ARC-AGI score, the inference-compute cost trade-off, other benchmarks, and debates about contamination."
date: 2024-12-20
permalink: /posts/2024/12/openai-releases-the-o3-reasoning-model-preview/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

OpenAI ended its "12 Days of OpenAI" event today, December 20, 2024, with an announcement rather than a product. It showed results for o3, the successor to o1, which was released in full only two weeks ago. (OpenAI skipped the name "o2", reportedly to avoid a clash with the British mobile operator O2.) Nobody outside OpenAI can use o3 yet. Safety researchers can apply for early access, and OpenAI said a smaller o3-mini should arrive around the end of January, with the full model after that.

So all we have today are numbers. But some of them are striking.

## The ARC-AGI result

The number everyone is talking about comes from ARC-AGI, a benchmark created by François Chollet in 2019. Each task shows a few small coloured grids with a hidden rule, and the solver has to apply the rule to a new grid. Humans find most tasks easy. Language models have found them very hard, because each task needs a new rule rather than something remembered from training data. The ARC Prize team notes that it took four years to go from 0% with GPT-3 in 2020 to 5% with GPT-4o in 2024.

On the semi-private test set, o3 scored **75.7%** in a high-efficiency setting, at about $20 of compute per task. In a low-efficiency setting, using about 172 times more compute, it scored **87.5%**. The exact cost of that run has not been published, but Chollet puts it in the order of thousands of dollars per task. For comparison, the ARC Prize team estimates that a smart person could score over 95% without training, and that you could pay a human about $5 per task.

Chollet, who has long argued that scaling up language models alone would not solve ARC, called the result "a genuine breakthrough", not just an incremental improvement. He also wrote that he does not think o3 is AGI, that passing ARC-AGI does not equal achieving AGI, and that o3 still fails some very easy tasks. Early tests on the coming ARC-AGI-2 suggest o3 might score under 30% there.

## Other benchmarks

OpenAI showed a series of other results:

- **SWE-bench Verified** (real GitHub issues): 71.7%, against 48.9% for o1.
- **Codeforces**: a rating of 2727, which would place it among the best few hundred human competitors.
- **AIME 2024**: 96.7%, against 83.3% for o1.
- **GPQA Diamond**: 87.7% on PhD-level science questions.
- **FrontierMath**, a new set of very hard research-level problems: 25.2%, where earlier models had stayed around 2%.

## The cost question

The ARC numbers show the main trade-off of the o-series more clearly than anything before. With o1, the idea was that a model can get better by thinking longer. With o3, we see the price of that: the best score costs thousands of dollars per task, and even the cheaper setting costs about four times what a human would charge.

Training cost is paid once. Inference cost is paid on every request. If the best answers require this much compute, then deciding how much thinking a question deserves becomes a central engineering and business problem, not a detail.

## What to be careful about

There are also reasons for caution. The o3 version tested on ARC was trained on 75% of the public ARC training set, which is allowed by the rules but means the model had seen many examples of this kind of task. We do not know how the model behaves outside benchmarks. And all of these results come from a model no one outside OpenAI can test yet. The usual question about contamination, whether training data included problems close to the test, will only be answered when others can examine it.

## My view

I think this is an important result, and I also think the cost numbers are the real story. A system that solves hard puzzles for thousands of dollars each is a research milestone, not yet a practical tool. What I take from today is that reasoning-by-compute keeps working much further than many people expected, including some of its strongest critics. The next question is how fast that cost falls.

## Afterwards

OpenAI released o3-mini for public access in January 2025 and o3 in April 2025. The ARC Prize team later raised its cost estimates for the December runs, to about $26 and $4,560 per task, and noted that the released o3 was not the version it had tested.

**Sources:** [OpenAI o3 Breakthrough High Score on ARC-AGI-Pub (ARC Prize)](https://arcprize.org/blog/oai-o3-pub-breakthrough), [OpenAI announces new o3 models (TechCrunch)](https://techcrunch.com/2024/12/20/openai-announces-new-o3-model/)
