---
title: Meta Releases a New Llama Generation
excerpt: "Llama 4 Scout and Maverick move Meta to mixture-of-experts: active versus total parameters, a 10 million token context, and harder deployment."
date: 2025-04-15
permalink: /posts/2025/04/meta-releases-a-new-llama-generation/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Meta released Llama 4 Scout and Llama 4 Maverick on Saturday, April 5, 2025. A weekend release is unusual for a model of this size, and the ten days since then have been more about arguments over benchmarks than about the models themselves. That is a pity, because the architecture change is the most interesting thing Meta has done with Llama so far.

## The models

Both models are mixture-of-experts (MoE) designs, a first for Llama. Earlier generations were dense transformers, where every parameter is used for every token.

- **Scout** has 17 billion active parameters out of 109 billion in total, spread over 16 experts. Meta gives it a 10 million token context window, the longest of any openly released model, and says it fits on a single H100 GPU with 4-bit quantization.
- **Maverick** also has 17 billion active parameters, but 400 billion in total, with 128 routed experts and one shared expert. Each token goes through the shared expert and one routed expert. Meta says it fits on a single H100 host, which means a server with eight GPUs, not one card.
- **Behemoth**, with 288 billion active parameters and nearly two trillion in total, is still in training. Meta used it as a teacher model to train the other two.

Both released models are natively multimodal: text and image tokens go into the same network from the start ("early fusion"), instead of a vision module attached to a text model later. Meta says it trained on more than 30 trillion tokens of text, images and video, in 200 languages.

## Why mixture-of-experts

In an MoE model, a small router network decides which experts handle each token. The model can store far more knowledge in its total parameters, while the compute per token stays close to that of a much smaller dense model. Maverick does the arithmetic of a 17B model but carries the capacity of a 400B one.

The idea is not new in open models. Mistral's Mixtral (December 2023) and, more visibly, DeepSeek-V3 and R1 this winter showed that open-weight MoE models could compete with closed ones. Llama 4 is Meta following that path, and its comparison tables make the point directly: Meta says Maverick is comparable to DeepSeek-V3 on reasoning and coding with less than half the active parameters.

## The benchmark argument

Meta's announcement said that an experimental chat version of Maverick reached an Elo score of 1417 on LMArena, second on the leaderboard. Within days, testers noticed that the model on LMArena was not the one people could download. It was a version "optimized for conversationality", with long, friendly, emoji-heavy answers. LMArena said Meta should have made this clearer, published the head-to-head data, and added the released Maverick separately; it ranked far lower. Meta said it experiments with many custom variants.

No rule was clearly broken, but the episode damaged trust. Developers who tried the downloadable models also reported weaker results than the launch charts suggested, especially on very long contexts.

## Deployment is harder

MoE saves compute, not memory. All 400 billion of Maverick's parameters must be kept somewhere fast, even though each token uses only a few of them. Serving it well means routing tokens to experts across several GPUs and keeping the load balanced, which is a harder scheduling problem than dense inference. Llama 3's 8B and 70B models ran on hardware many teams already had; Llama 4 has no small model yet, and even Scout needs a data-centre GPU.

The weights are under the Llama 4 Community License, which allows most commercial use but requires companies with more than 700 million monthly active users to ask Meta for a separate license.

## My view

The technical direction is right, and a 10-million-token window in an open model is worth testing seriously. But I think Meta made two mistakes: it released models that leave out the small, cheap sizes that made Llama popular, and it let a tuned leaderboard entry speak for a model nobody could download. I will wait for independent evaluations before I decide where Llama 4 really stands.

**Sources:** [The Llama 4 herd: the beginning of a new era of natively multimodal AI innovation (Meta)](https://ai.meta.com/blog/llama-4-multimodal-intelligence/), [Meta's vanilla Maverick AI model ranks below rivals on a popular chat benchmark (TechCrunch)](https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark/)
