---
title: Google Releases Gemini 1.5
excerpt: "Gemini 1.5 Pro's one-million-token context window, its Mixture of Experts design, pricing, and what long context meant for RAG and developers."
date: 2024-02-15
permalink: /posts/2024/02/google-releases-gemini-1-5/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Only a week after renaming Bard to Gemini and launching Gemini Ultra 1.0, Google announced Gemini 1.5 Pro on February 15, 2024. It was a limited preview for selected developers and enterprise customers through Google AI Studio and Vertex AI, not a general release. The same afternoon OpenAI showed its Sora video model, and much of the attention went there. That is a pity, because the Gemini announcement contained the more practical idea for people who build software.

## One million tokens

The headline was the context window. The standard Gemini 1.5 Pro worked with 128,000 tokens, but the preview group could use up to one million. Google translated that into everyday units: about 700,000 words, more than 30,000 lines of code, 11 hours of audio or one hour of video in a single request. For comparison, GPT-4 Turbo (November 2023) offered 128,000 tokens and Claude 2.1 (November 2023) offered 200,000. Google also said it had tested up to 10 million tokens in research.

The demos were chosen to show what this means. The model answered detailed questions about the 402-page transcript of the Apollo 11 mission. It watched a 44-minute silent Buster Keaton film and found a scene from a rough sketch. In the technical report, it learned to translate English into Kalamang, a language with fewer than 200 speakers, from a grammar book given in the prompt. All inputs — text, images, audio and video — went into the same context window.

Google measured long-context recall with "needle in a haystack" tests: hide one fact in a very long input and ask the model to find it. It reported near-perfect recall across the whole million tokens. This mattered because earlier long-context models were known to lose information in the middle of long inputs, a problem researchers had described as "lost in the middle" in 2023.

## A different architecture

Gemini 1.0 was a dense Transformer. Gemini 1.5 used a Mixture of Experts (MoE) design. In an MoE model, the parameters are split into many expert subnetworks, and a small router picks only a few experts for each token. The total model can be large while the compute per token stays close to that of a much smaller model. Google said 1.5 Pro performed at a level similar to Gemini 1.0 Ultra while using less compute. It did not publish the parameter count or the number of experts.

On pricing, Google only said that tiers would start at the standard 128,000-token window and scale up to one million. Early testers could use the million-token window at no cost during the testing period, and Google warned them to expect longer latency with it.

## What it means for RAG

Most serious LLM applications in early 2024 use retrieval-augmented generation (RAG). Documents are cut into chunks, stored as vectors, and the few most similar chunks are pasted into a short prompt. RAG works, but it has many places to fail: bad chunk boundaries, a retriever that misses the relevant paragraph, or questions that need the whole document rather than three pieces of it.

A million-token window does not remove RAG, but it moves the line. A small codebase, a long contract or a semester of lecture notes can now go into the prompt whole, and the model sees the structure that chunking destroys. For large collections, retrieval will still be needed, and cost and latency will decide many cases. Sending a million tokens with every question is expensive even if the model handles it well.

The open questions are real. Needle tests check retrieval of one planted fact, not reasoning across many scattered facts. And we do not yet know the price.

## My view

I find this more interesting than another benchmark jump. A larger context changes how programs are designed, not only how well they score. If the recall holds up outside Google's demos, I expect many RAG pipelines to become simpler, and long context to become a feature that every serious model has to offer.

## Afterwards

Google opened Gemini 1.5 Pro in public preview through the Gemini API in more than 180 countries in April 2024. In May 2024 it announced Gemini 1.5 Flash, a smaller, faster and cheaper model in the same family. Other vendors followed with larger context windows, and within about a year long context had become a standard expectation for frontier models.

**Sources:** [Our next-generation model: Gemini 1.5](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/), [Gemini 1.5 Pro now available in 180+ countries](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)
