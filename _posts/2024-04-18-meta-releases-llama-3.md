---
title: Meta Releases Llama 3
excerpt: "Meta's Llama 3 in April 2024: 8B and 70B models, a 128,000-token vocabulary and 15 trillion training tokens, running locally, and the later 405B release."
date: 2024-04-18
permalink: /posts/2024/04/meta-releases-llama-3/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Meta released Llama 3 on April 18, 2024: two model sizes, 8 billion and 70 billion parameters, each as a base model and an instruction-tuned chat model. The weights can be downloaded from Hugging Face and Meta's own site, and the models arrived on the big cloud platforms on the same day. Meta also rebuilt its Meta AI assistant on Llama 3 and put it into Facebook, Instagram, WhatsApp and Messenger, which tells you how central the model is to the company's plans.

## Why it matters

Until now, the open-weight world has been one step behind. Llama 2 (July 2023) and Mistral 7B were useful, but for serious work most people still reached for GPT-3.5 or GPT-4 through an API. Llama 3 narrows that gap. On MMLU, the general-knowledge benchmark, the pretrained 70B model scores 79.5%, above the roughly 70% reported for GPT-3.5. Meta's charts put the 70B instruct model level with Gemini Pro 1.5 and Claude 3 Sonnet on several benchmarks, and the 8B model clearly ahead of Gemma 7B and Mistral 7B. In Meta's human evaluations, raters preferred the 70B instruct model over Claude Sonnet, Mistral Medium and GPT-3.5.

These are Meta's own numbers, chosen by Meta. Independent tests will take a few weeks. But even with some discount, a model of this quality that anyone can download and run is a real change.

## What changed under the hood

The architecture itself is conservative: a standard decoder-only Transformer, close to Llama 2. The gains come mostly from data and training choices.

- **Much more data.** Both models were trained on more than 15 trillion tokens, seven times the Llama 2 dataset, with four times more code. A little over 5% of the data is non-English, covering more than 30 languages.
- **Training far past the "optimal" point.** The Chinchilla scaling rule suggests about 200 billion training tokens for an 8B model. Meta trained on 75 times that and reports that both models kept improving log-linearly up to 15 trillion. This costs more at training time, but the result is a small model that is cheap to run and stronger than its size suggests.
- **A bigger tokenizer.** The vocabulary grows from 32,000 to 128,000 tokens, which Meta says produces up to 15% fewer tokens for the same text. Fewer tokens means faster and cheaper inference, especially for code and non-English text.
- **Grouped Query Attention in both sizes.** Of the released Llama 2 models, only the 70B used GQA. Sharing key and value heads across groups of query heads reduces the memory needed during generation.

The context window is 8,192 tokens, double Llama 2's 4,096 but small next to the 128,000 or more offered by closed models. Training ran on two clusters of 24,000 GPUs each.

## Running it yourself

The 8B model is the interesting one for individuals. In 16-bit precision its weights alone take about 16 GB, so in practice it needs a 24 GB card, or an 8-bit version on a 16 GB card. Quantized to 4 bits, it needs roughly 5 GB and runs on an ordinary gaming GPU or an Apple Silicon Mac with 16 GB of memory. Quantized versions for llama.cpp and Ollama appeared almost immediately. The 70B model in 4-bit form needs about 40 GB, which means two consumer GPUs or a Mac with a lot of unified memory.

The licence is not open source in the strict sense. Companies with more than 700 million monthly users need a separate licence from Meta, and there is an acceptable-use policy. Products built on it must display "Built with Meta Llama 3", and neither the model nor its output may be used to improve other language models. Within those limits, almost everyone else can use and modify it, including commercially.

## What is still coming

Meta says its largest Llama 3 models, with more than 400 billion parameters, are still in training, and that longer context, multilinguality and multimodality are planned. If a model of that size is released with open weights, it would put downloadable models close to the top tier for the first time.

## My view

I am happy about this release for practical reasons. A model that runs on a lab machine, can be inspected and fine-tuned, and does not send data to someone else's server is useful for teaching and research in a way that an API is not. The 8,192-token context is the clear weakness for now, but it is the kind of limit that tends to disappear quickly.

## Afterwards

Meta released Llama 3.1 on July 23, 2024, with a 405B model that it described as competitive with GPT-4o, and raised the context window to 128,000 tokens. The 405B model needed a multi-GPU server for inference but could be downloaded and modified, showing that frontier-scale models could be open-weight.

**Sources:** [Introducing Meta Llama 3 (Meta AI)](https://ai.meta.com/blog/meta-llama-3/), [Meta Llama 3 licence](https://raw.githubusercontent.com/meta-llama/llama3/main/LICENSE), [Introducing Llama 3.1 (Meta AI)](https://ai.meta.com/blog/meta-llama-3-1/)
