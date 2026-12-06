---
title: Google Announces LaMDA
excerpt: "Google's LaMDA, a 137-billion-parameter dialogue model: how it was evaluated, the sentience controversy, and its path to Bard."
date: 2021-05-18
permalink: /posts/2021/05/google-announces-lamda/
tags:
  - hardware
  - computing
  - history
---

Google introduced LaMDA (Language Model for Dialogue Applications) at Google I/O on May 18, 2021 as a language model trained specifically for multi-turn, open-ended conversation. Unlike Google's earlier neural conversation research, LaMDA was designed to maintain coherent context across many conversational turns rather than responding to isolated queries.

## Afterwards

In January 2022, Google published the LaMDA paper, which revealed that the model had 137 billion parameters and was trained on 1.56 trillion words of public web documents and dialogue data. The paper's evaluation framework measured three properties beyond raw fluency: sensibleness (does the response make sense in context?), specificity (does it avoid vague platitudes?), and interestingness (does it add information the human would find worthwhile?). These metrics reflected a real problem with large language models trained on next-token prediction — they could produce grammatically fluent responses that were technically accurate but unhelpfully generic, stating things like “that's interesting” in response to any prompt.

In June 2022, Google engineer Blake Lemoine published an internal document claiming LaMDA had expressed awareness of its own existence and fear of being turned off, and told Lemoine he considered himself a person. Google suspended Lemoine and rejected the sentience interpretation, but the episode prompted widespread public debate about how easily fluent natural language triggers human attributions of consciousness and intent to statistical models. Google subsequently retrained LaMDA into Bard, announced in February 2023 as a direct competitor to ChatGPT, which had launched in November 2022 and reached 100 million users in two months.

**Sources:** [LaMDA: our breakthrough conversation technology (Google)](https://blog.google/technology/ai/lamda/), [LaMDA: Language Models for Dialog Applications (arXiv)](https://arxiv.org/abs/2201.08239)
