---
title: DeepSeek R1 Shakes the AI Model Market
excerpt: "DeepSeek R1's January 2025 release: its mixture-of-experts design, GRPO reinforcement learning, the R1-Zero experiment and effects on the AI market."
date: 2025-01-20
permalink: /posts/2025/01/deepseek-r1-shakes-the-ai-model-market/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

DeepSeek released R1 on January 20, 2025, together with a detailed technical report on how the model was built and trained. DeepSeek is a Chinese AI lab founded in 2023 as an offshoot of High-Flyer, a quantitative hedge fund. It says it wants to do long-term research towards general AI without the pressure of selling products, and so far it has published far more about its methods than most Western labs do.

## What the model is

R1 is a 671-billion-parameter mixture-of-experts (MoE) model. Only about 37 billion parameters are active for each token, so a forward pass costs much less than it would in a dense model of the same total size. The base is DeepSeek-V3, the non-reasoning model the lab released on December 26, 2024.

The interesting part is the training. DeepSeek used GRPO (Group Relative Policy Optimization), a reinforcement learning method that rewards correct answers on tasks that can be checked automatically: mathematics, competitive programming and logical reasoning. The model produces a group of answers to the same question, and each answer is scored against the average of the group. This removes the need for a separate value model and keeps the training cheaper.

## The R1-Zero experiment

An intermediate model, R1-Zero, was trained with reinforcement learning alone, with no supervised fine-tuning at all. It started to write long chains of intermediate steps before its final answer, and it learned to go back and recheck its own work. The researchers describe this behaviour as something that came out of the reward, not something they taught directly. R1-Zero also had problems: its output was hard to read and sometimes mixed languages.

The final R1 fixes this with a small amount of supervised fine-tuning on carefully chosen examples, followed by more reinforcement learning. On AIME 2024 (olympiad-level mathematics), Codeforces and MATH-500, DeepSeek reports results comparable to OpenAI's o1, which was released only in December.

## The release terms

The benchmark scores alone would have been a good technical story. What makes R1 important is how it was released. The weights are under the MIT License, which allows commercial use, modification and redistribution, and DeepSeek explicitly allows people to use R1's outputs to train other models.

DeepSeek also released six distilled models, from 1.5B to 70B parameters, made by training Qwen 2.5 and Llama 3 models to imitate R1's reasoning. The 32B and 70B versions are reported to be on par with o1-mini, and the smaller ones run on a single consumer GPU. For many developers, this is the first realistic way to run an o1-style reasoning model locally, with tools such as llama.cpp, vLLM and Ollama, without depending on anyone's API.

The API price is $0.55 per million input tokens and $2.19 per million output tokens. OpenAI charges $15 and $60 for o1, so R1 is roughly 25 times cheaper at similar benchmark results.

## The cost question

Since December the main argument about DeepSeek has been the cost. The V3 report gave a training cost of about $5.6 million in GPU hours for the final run, while frontier models from US labs are thought to cost tens or hundreds of millions of dollars. The comparison is not fair in either direction: the $5.6 million excludes earlier experiments, staff and the hardware itself, and DeepSeek trained on H800 chips, the export-restricted version of NVIDIA's H100. Still, a lab working under export controls has reached the frontier with clever engineering rather than raw compute, and that is a question for everyone who assumed that more GPUs was the only path.

## My view

I think the technical report is the real gift here. It shows that strong reasoning can come from a simple reward on checkable problems, and that the method works without a huge reward-model pipeline. Labs that keep their methods secret will find it harder to argue that their lead comes from something nobody else can do. I also expect the cheap price to put pressure on every reasoning API within months.

## Afterwards

The market reaction came a week later. On January 27, 2025, DeepSeek's iOS app passed ChatGPT as the most-downloaded free app in the US App Store, and NVIDIA's stock fell about 17 percent in one trading session, losing roughly $600 billion in market value, as investors asked whether cheaper training would reduce demand for GPUs.

**Sources:** [DeepSeek-R1 repository (GitHub)](https://github.com/deepseek-ai/DeepSeek-R1), [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (arXiv)](https://arxiv.org/abs/2501.12948), [DeepSeek-R1 release note (DeepSeek API docs)](https://api-docs.deepseek.com/news/news250120)
