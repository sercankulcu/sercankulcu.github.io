---
title: OpenAI Releases the o1 Reasoning Model
excerpt: "OpenAI's o1 trained models to think before answering. Its benchmark gains over GPT-4o and why test-time compute became a second axis of AI scaling."
date: 2024-09-15
permalink: /posts/2024/09/openai-releases-the-o1-reasoning-model/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

For most of the summer there were reports about a secret OpenAI project called "Strawberry", said to be a model that could reason through hard problems. On September 12, 2024 it arrived under a less playful name: o1. It is a different kind of release from the GPT-4 updates of the past year.

## What was released

Two models went out on the same day. **o1-preview** is an early version of the full o1 model, and **o1-mini** is a smaller, faster and cheaper model aimed at coding and STEM tasks. Both are available to ChatGPT Plus and Team subscribers, with tight weekly message limits at first, and to developers in the highest API usage tier.

API prices show that this is not a cheap model. o1-preview costs $15 per million input tokens and $60 per million output tokens, against $2.50 and $10 for the latest GPT-4o. o1-mini costs $3 and $12. And the output count includes the model's hidden reasoning tokens, so a short answer can be billed for thousands of tokens you never see.

## Thinking before answering

The new idea is that the model is trained with reinforcement learning to work through a problem before it gives an answer. It produces a long internal chain of thought: it tries an approach, checks it, notices mistakes, backtracks and tries something else. Users only see a summary of this reasoning, not the raw text. OpenAI says it hides the raw chain of thought partly for competitive reasons and partly so that it can monitor the model's reasoning without training it to look acceptable.

The results on reasoning-heavy tasks are large. The numbers OpenAI published are mostly for the full o1 model, which has not been released yet:

- On the AIME 2024 mathematics competition, GPT-4o solved 12% of problems; o1 averaged 74% with a single attempt per problem.
- On Codeforces programming contests, o1 reached the 89th percentile, while o1-preview reached the 62nd.
- On GPQA Diamond, a set of PhD-level science questions, o1 scored 78% against GPT-4o's 56%.

The model available today is weaker than these headline numbers, but still clearly better than GPT-4o on maths and code. It is also slower: a hard question can take tens of seconds of "thinking" before any answer appears. And it is not better at everything. OpenAI's own evaluation found that people did not prefer o1-preview over GPT-4o for writing and editing tasks.

## A second way to scale

The more important point is in OpenAI's charts, not in any single benchmark. From 2018 to 2023, progress in language models came mainly from pretraining scale: more parameters, more data, more training compute. o1 shows a second curve. Performance improves smoothly both with more reinforcement-learning training and with more time spent thinking at inference. In other words, you can buy capability at the moment of answering, by letting the model use more compute on a harder question.

If this holds, it changes the economics of AI. Training cost is paid once; inference cost is paid on every request. A model whose quality depends on how long it thinks makes cost per question a real design decision, and it gives providers a way to improve results without waiting for the next giant pretraining run.

## My view

For multi-step problems in maths and programming, o1 looks like a real step forward. For everyday questions I would not use it; it is slow, expensive and no better at simple tasks. What impresses me more is the direction. If test-time compute really is a second scaling axis, the next year of AI progress may look quite different from the last five.

## Afterwards

The full o1 model, without the "preview" label, launched on December 5, 2024. In December 2024 OpenAI also announced o3, which used much more test-time compute and scored 87.5% on ARC-AGI compared with 5% for GPT-4o, establishing test-time compute scaling as a second major axis of AI progress alongside pretraining.

**Sources:** [Learning to Reason with LLMs (OpenAI)](https://openai.com/index/learning-to-reason-with-llms/), [Introducing OpenAI o1-preview (OpenAI)](https://openai.com/index/introducing-openai-o1-preview/), [OpenAI o3 Breakthrough High Score on ARC-AGI-Pub (ARC Prize)](https://arcprize.org/blog/oai-o3-pub-breakthrough)
