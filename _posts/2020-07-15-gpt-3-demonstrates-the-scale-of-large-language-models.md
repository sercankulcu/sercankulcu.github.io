---
title: GPT-3 Demonstrates the Scale of Large Language Models
excerpt: "How GPT-3's 175 billion parameters and few-shot in-context learning changed language models, and which products and rivals followed."
date: 2020-07-15
permalink: /posts/2020/07/gpt-3-demonstrates-the-scale-of-large-language-models/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

For the past week, social media has been full of screenshots of a language model doing things it was never trained to do: writing short stories, answering questions, even writing simple code from a plain English description. The model is GPT-3. OpenAI published the paper behind it, "Language Models are Few-Shot Learners", on arXiv on May 28, 2020, and in June it opened a private API beta. Now the first developers with access are showing what they can do.

## The size

GPT-3 has 175 billion parameters, 117 times more than GPT-2's 1.5 billion. Until now the largest model was Microsoft's Turing-NLG, announced in February with 17 billion. GPT-3 is a transformer with 96 layers, 96 attention heads and 12,288-dimensional embeddings. Just storing its weights in 16-bit precision needs about 350 GB, far more than any single GPU can hold.

It was trained on about 300 billion tokens. Most came from a filtered version of Common Crawl (60 percent of the training mix), followed by WebText2 (22 percent), two book collections (16 percent) and English Wikipedia (3 percent). OpenAI has not published the training cost. Lambda Labs estimated that a single training run would take about 355 years on one V100 GPU and cost around $4.6 million at cloud prices. Very few organizations can afford to try that.

## Learning from the prompt

The main finding of the paper is what the authors call in-context learning. You do not retrain GPT-3 for a task. You simply describe the task in the prompt, perhaps with a few examples, and the model continues the text in the same pattern. With a few examples this is "few-shot", with one it is "one-shot", and with only a description it is "zero-shot". No weights change.

GPT-2 could continue text in a believable way, but it could not reliably follow a task this way. GPT-3 can translate, answer trivia, do simple arithmetic, summarize, fix grammar and write code in Python or SQL, all with the same model. On some benchmarks its few-shot results come close to systems that were fine-tuned for that exact task. The paper's graphs show performance improving smoothly as models grow, which suggests that even larger models would do better still.

## What it cannot do

The paper is honest about the weaknesses. GPT-3 loses coherence in long passages, repeats itself, and sometimes contradicts itself. It makes basic mistakes in common-sense physics. It fails at arithmetic with larger numbers. It also reproduces the biases of its training data, and the authors include measurements of gender, race and religion bias. A whole section discusses misuse, such as spam, phishing and fake news, and the energy cost of training.

OpenAI is not releasing the weights. Instead it offers access through an API. Its reasons: the income pays for research, the model is too large and expensive for most people to run anyway, and an API lets OpenAI widen or cut access if harmful uses appear. After the slow, staged release of GPT-2 last year, this is a new model of distribution: one of the most capable AI systems is now a commercial cloud service, not a file you download.

## My view

The demos are impressive, and some of them are surely selected from many failed attempts. The question I keep asking is what kind of understanding is behind them. GPT-3 predicts the next token very well. That is not the same as knowing whether its answer is true, and the model gives wrong answers with the same confidence as right ones. Still, the fact that so much useful behaviour appears simply from scaling up is surprising, and I do not think anyone, including OpenAI, knows yet where that curve ends.

## Afterwards

In September 2020, Microsoft obtained an exclusive license to GPT-3's underlying model, while OpenAI continued to offer API access to other developers. In June 2021, GitHub Copilot launched as a technical preview, powered by Codex, a model OpenAI had fine-tuned from GPT-3 for code. Google, Meta and DeepMind released their own large models in response. ChatGPT, launched in November 2022, was built on a GPT-3.5 model trained with the same human-feedback method as InstructGPT, showing that this kind of fine-tuning could make a model far more useful without making it larger. GPT-4 followed on March 14, 2023.

**Sources:** [Language Models are Few-Shot Learners (arXiv)](https://arxiv.org/abs/2005.14165), [OpenAI API (OpenAI Blog, 11 June 2020)](https://openai.com/index/openai-api/), [OpenAI's GPT-3 Language Model: A Technical Overview (Lambda Labs)](https://lambda.com/blog/demystifying-gpt-3)
