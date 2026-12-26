---
title: Google Announces LaMDA
excerpt: "Google's LaMDA dialogue model at I/O 2021: the Pluto and paper-plane demos, how Google judged open-ended conversation, and what came after."
date: 2021-05-18
permalink: /posts/2021/05/google-announces-lamda/
tags:
  - hardware
  - computing
  - history
---

The most memorable moment of today's Google I/O keynote was a conversation with a dwarf planet. Sundar Pichai showed LaMDA (Language Model for Dialogue Applications), a new research model for open-ended conversation, answering questions as if it were Pluto. It described what a visitor would see there. In a second demo it played a paper airplane and explained what it is like to fly and how to make a plane that travels farther.

## What Google announced

LaMDA is a language model trained specifically on dialogue. Like BERT and OpenAI's GPT-3, it is built on the Transformer, the neural network architecture that Google Research published and open-sourced in 2017. A Transformer reads a sequence of words, works out how the words relate to one another, and predicts what should come next. Most such models are trained mainly on ordinary text from the web. LaMDA was trained on conversations, so that it would learn the things that make dialogue different: replies that fit the previous turns, changes of topic, and staying with a subject for many turns rather than answering one isolated query.

Google's blog post, written by Eli Collins and Zoubin Ghahramani, explains what "a good reply" should mean:

- **Sensible**: the reply makes sense in the context of the conversation.
- **Specific**: it relates clearly to what was said. "That's nice" makes sense after almost anything, which is exactly why it is a weak answer.
- **Interesting**: ideally the reply is insightful, unexpected or witty. Google says it is still exploring this.
- **Factual**: the model should not make things up. Google admits that language models often struggle here and says it is investigating ways to fix it.

This builds on Google's earlier chatbot research from 2020, which showed that Transformer models trained on dialogue could talk about nearly any topic. LaMDA can also be fine-tuned after training to make its answers more sensible and specific.

## Promised versus uncertain

Pichai was careful. He called LaMDA "early research" and said it does not get everything right. It is used only inside Google for now. He said Google wants to bring this kind of conversation into products such as Google Assistant, Search and Workspace, but he gave no product and no date.

Google also gave no technical details: no model size, no description of the training data and no published paper. The blog post says LaMDA follows Google's AI Principles and was checked for risks such as unfair bias, hateful speech and misinformation. That promise will be watched closely. Google lost the two leaders of its Ethical AI team in the past six months, in a dispute that began with a paper on the risks of large language models, so many people will want to see the evidence rather than the statement.

## My view

The demos were charming, but they were chosen demos. A model playing Pluto in a prepared conversation tells us little about how it behaves with millions of ordinary users asking unexpected questions. Still, I think the direction is important. Search has always been a box where you type keywords and get links. If a system can hold a real conversation and stay on topic, the way people look for information could change. The weak point is the one Google itself named: a fluent answer is not the same as a correct one. A chatbot that sounds confident and makes up facts would be worse than ten blue links. Until Google shows how LaMDA handles factuality, I would treat it as an impressive research result, not yet a product.

## Afterwards

In January 2022, Google published the LaMDA paper, which revealed that the model had 137 billion parameters and was trained on 1.56 trillion words of public web documents and dialogue data. The paper turned sensibleness, specificity and interestingness into a formal evaluation framework, because models trained on next-token prediction often produced fluent but generic replies.

In June 2022, Google engineer Blake Lemoine published conversations in which LaMDA spoke of being aware of its own existence and afraid of being turned off, and said that it was a person. Google suspended Lemoine and rejected the sentience interpretation, but the episode prompted widespread public debate about how easily fluent natural language triggers human attributions of consciousness and intent to statistical models. Google later built its chatbot Bard on a lightweight version of LaMDA and announced it in February 2023 as a direct competitor to ChatGPT, which had launched in November 2022 and was estimated to have reached 100 million users in two months.

**Sources:** [LaMDA: our breakthrough conversation technology (Google)](https://blog.google/innovation-and-ai/products/lamda/), [Google's LaMDA AI can have a 'natural' conversation while pretending to be Pluto (Engadget)](https://www.engadget.com/google-lamda-ai-180253539.html), [An important next step on our AI journey (Google, February 6, 2023)](https://blog.google/technology/ai/bard-google-ai-search-updates), [LaMDA: Language Models for Dialog Applications (arXiv)](https://arxiv.org/abs/2201.08239)
