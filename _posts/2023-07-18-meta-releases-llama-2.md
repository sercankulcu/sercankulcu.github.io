---
title: Meta Releases Llama 2
excerpt: "Meta's July 2023 Llama 2 release: model sizes, training data, licence terms, and how downloadable weights let developers fine-tune and run models locally."
date: 2023-07-18
permalink: /posts/2023/07/meta-releases-llama-2/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Five months ago Meta released LLaMA for researchers only, and within a week the weights were on a torrent site. Today, July 18, 2023, Meta has decided to give away what people took anyway. Llama 2 can be downloaded by almost anyone and, for the first time, used in commercial products.

## What is released

There are three sizes, 7B, 13B and 70B parameters, each in two forms: a base model and a Chat model tuned for conversation. The weights are available through Meta's website, Hugging Face and Microsoft Azure, which is Meta's launch partner; AWS and other platforms also offer them. Qualcomm says it will support Llama 2 on phones and PCs with its chips from next year. A 34B model was trained as well, but Meta is holding it back because it has not had enough time to test its safety.

## The licence

The licence is the real news. Companies can use Llama 2 commercially, including in their own products, unless their products had more than 700 million monthly active users when the model was released. That threshold excludes only a handful of companies, mostly Meta's direct rivals, who must ask Meta for a separate licence. There is also an acceptable use policy, and the licence forbids using Llama 2's output to improve other large language models.

Meta and many headlines call this open source. I would call it open weights. The code and weights are free to download, but a licence that limits who may use the model and how is not open source in the usual sense of the term. For most developers and universities the difference will not matter in practice; for the meaning of "open source" it matters a lot.

## How it was trained

Llama 2 saw about 2 trillion tokens of publicly available text, roughly 40% more than the first LLaMA, and Meta says no data from its own products or services was used. The context window doubles from 2,048 to 4,096 tokens. The 70B model uses grouped-query attention, which reduces the memory needed during inference.

The Chat models are where most of the effort went. Meta first fine-tuned them on 27,540 high-quality instruction-response pairs, then applied reinforcement learning from human feedback (RLHF) using more than a million human comparisons between model answers. A technique Meta calls Ghost Attention helps the model remember an instruction given at the start of a long conversation. The paper is unusually detailed about safety testing and red-teaming, much more than anything OpenAI or Google have published about their recent models.

On MMLU the 70B base model scores 68.9%, close to GPT-3.5's 70% and well above earlier open models, though still far behind GPT-4.

## Why downloadable weights matter

When the weights sit on your own machine, three things change. You can fine-tune the model on private data without sending that data to another company's API. You can shrink it to 4-bit precision with tools like llama.cpp, which the community already built for the first LLaMA, and run the smaller models on a consumer GPU with 6 to 8 GB of memory or on an Apple Silicon Mac. And you pay for hardware and electricity, not for every token.

For hospitals, banks, public institutions and universities, the first point may be the most important. Many of them cannot legally send their documents to an outside service.

My view is that Llama 2 is not the best model available, and Meta does not claim it is. But it is good enough for many real tasks, it is documented, and it is legal to build on. That combination is likely to make it the default starting point for a large number of projects, and it puts pressure on every company that sells access to closed models.

## Afterwards

Meta released Code Llama, a Llama 2 model specialised for programming, on August 24, 2023. In September 2023, Mistral AI released Mistral 7B, which was not based on Llama but outperformed Llama 2 13B with only 7 billion parameters, showing that better design could beat size. Together these releases moved the enterprise discussion from "which closed API should we use" toward open-weight models as a real option for privacy-sensitive work.

**Sources:** [Meta and Microsoft introduce the next generation of Llama](https://ai.meta.com/blog/llama-2/), [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288)
