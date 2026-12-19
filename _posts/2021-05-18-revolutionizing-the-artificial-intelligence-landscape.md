---
title: 'Revolutionizing The Artificial Intelligence Landscape'
excerpt: "Three real AI advances of 2021, AlphaFold 2, GPT-3 and transformers, separated from hype, and what a cautious reading of them looks like in practice."
date: 2021-05-18
permalink: /posts/2021/05/revolutionizing-the-artificial-intelligence-landscape/
tags:
  - artificial-intelligence
  - career
---

The word "revolution" is cheap this spring. In March a digital artwork by Beeple sold at Christie's for $69 million as an NFT, cryptocurrency prices fill the news, and almost every new app calls itself "AI-powered". With that much noise it is hard to tell which results will still matter in five years. I want to look at three that I think will, and at what each one actually shows.

## AlphaFold 2: a problem with a scoreboard

In November 2020, at CASP14, the blind competition for protein structure prediction held every two years, DeepMind's AlphaFold 2 predicted the 3D shapes of proteins from their amino acid sequences with accuracy close to laboratory methods. Its median score across all targets was 92.4 on the GDT scale, where around 90 is considered comparable to experimental results. John Moult, one of CASP's founders, said that in a sense the problem had been solved. The field had been used to small gains from one round to the next; this was a jump.

A protein's shape largely decides what it does, so better predictions matter for drug design and for basic biology. The full paper has not been published yet, and outside researchers know only the outline of the method. Even so, AlphaFold shows the kind of problem where deep learning does best: decades of carefully collected data (known sequences and structures), a clear numerical measure of success, and patterns too complex for hand-written rules. The model did not need to "understand" chemistry. It needed data, a target and a fair test, and CASP supplied the test.

## GPT-3, one year on: who gets to look inside?

A year after OpenAI described GPT-3, its abilities are familiar. The more interesting story in 2021 is about access. OpenAI never released the model's weights. Developers reach it through a paid API, after an application, and in September 2020 Microsoft took an exclusive licence to the underlying model. So the most discussed language model in the world is something most researchers can query but cannot inspect, retrain or test freely.

A response came from an unusual place. EleutherAI, a volunteer group that organised itself on Discord, assembled an open 800 GB text dataset called the Pile and in March released GPT-Neo, a GPT-3-style model in sizes of 1.3 and 2.7 billion parameters, with the weights free to download. That is far smaller than GPT-3's 175 billion, but it means a university group can now study a model of this kind on its own hardware, look for bias in its outputs, and publish results that others can repeat.

I think this split between models behind an API and models anyone can download will shape the next few years more than any single benchmark. Today Google showed LaMDA, a dialogue model, at I/O, and it too is available only inside Google for now.

## The transformer as shared infrastructure

GPT-3 and GPT-Neo are both transformers, the architecture introduced in the 2017 paper "Attention Is All You Need", and DeepMind has said that AlphaFold 2 also relies on an attention-based network. Attention lets a model decide, for each part of its output, which parts of the input are most relevant. The idea turned out to work for almost any sequence: words, amino acids, image patches, audio, source code.

In 2021, nearly every leading result in natural language processing uses a transformer, and the architecture is spreading into vision and biology. Machine learning has usually had different favourite methods for different kinds of data, so this convergence is unusual. It also has a practical consequence: tools, hardware and tricks developed for one field now transfer quickly to the others.

## Reading the results carefully

Three cautions help me keep these results in proportion.

**A benchmark is not the world.** A model with high accuracy on a standard test set can fail on inputs that differ slightly in vocabulary, format or domain. CASP is unusually strict, because the structures are unknown to competitors in advance. Most benchmarks are not.

**Scale concentrates power.** Training a model with 175 billion parameters needs computing budgets that only a few companies have. "On the Dangers of Stochastic Parrots" by Emily Bender, Timnit Gebru and colleagues, presented at the FAccT conference in March, argued that this race also has costs in energy and in training data nobody has fully checked. The dispute around the paper at Google, which led to the departure of both leaders of its Ethical AI team, showed how sensitive the topic has become.

**Bias is learned, not coded.** A model trained on text that reflects old inequalities will repeat them. There is no single line to fix, because the bias comes from the data.

## My view

The useful question in 2021 is narrow: for which problems does this approach work, and where does it fail? For protein structure, AlphaFold gives a clear answer. For language, the answer is still partial, and it will stay partial as long as the largest models can only be tested through someone else's API. The open models are small, but they are where outside checking can begin.

**Sources:** [DeepMind, "AlphaFold: a solution to a 50-year-old grand challenge in biology" (November 30, 2020)](https://deepmind.google/blog/alphafold-a-solution-to-a-50-year-old-grand-challenge-in-biology/); [EleutherAI, GPT-Neo repository and v1.0 release (March 21, 2021)](https://github.com/EleutherAI/gpt-neo); [Google, "LaMDA: our breakthrough conversation technology" (May 18, 2021)](https://blog.google/innovation-and-ai/products/lamda/); [Bender, Gebru et al., "On the Dangers of Stochastic Parrots" (FAccT 2021)](https://dl.acm.org/doi/10.1145/3442188.3445922)
