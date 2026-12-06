---
title: Meta Releases LLaMA
excerpt: "Meta's LLaMA release in 2023: model sizes, training data, the leak, llama.cpp and Alpaca, and how quantization made large language models run on laptops."
date: 2023-02-24
permalink: /posts/2023/02/meta-releases-llama/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Meta released LLaMA (Large Language Model Meta AI) today, February 24, 2023. It is not a chatbot and there is no public demo. It is a family of four base models, with 7, 13, 33 and 65 billion parameters, together with a research paper that explains how they were trained. The timing is clear: ChatGPT appeared at the end of November, Google announced Bard on February 6, and Microsoft showed the new Bing a day later. Meta's answer is not a product but a set of weights for researchers.

## What is in the release

The models are decoder-only transformers, the same basic design as GPT-3, with a few changes that have become common in recent work: normalization before each layer (RMSNorm), the SwiGLU activation function, and rotary position embeddings instead of learned ones. The context window is 2,048 tokens.

The training data is the part I find most interesting. Meta used only publicly available sources: Common Crawl (about two thirds of the data), C4, GitHub, Wikipedia in 20 languages, books, arXiv papers and Stack Exchange. The 7B and 13B models saw 1 trillion tokens, and the 33B and 65B models saw 1.4 trillion. GPT-3 was trained on about 300 billion. According to the paper, training the 65B model took about 21 days on 2,048 NVIDIA A100 GPUs with 80 GB of memory each.

## Smaller models, trained longer

The headline result is that LLaMA-13B beats GPT-3 (175B) on most of the standard benchmarks in the paper, and LLaMA-65B is competitive with DeepMind's Chinchilla-70B and Google's PaLM-540B.

This connects to the Chinchilla paper from March 2022, which showed that many large models were undertrained: for a fixed training budget, a smaller model trained on more data does better. Meta pushes the argument one step further. It cares less about the cheapest way to train and more about the cheapest way to run the model afterwards. Training happens once, but inference happens every time someone uses the model, so a 13B model that matches a 175B one is much more useful in practice. The paper notes that the loss of the 7B model was still going down after a trillion tokens.

## Who can use it

The weights are not openly downloadable. Meta is releasing them under a non-commercial research licence, and researchers in universities, government, civil society and industry labs have to apply through a form and are approved case by case. Meta says it wants to let more researchers study these models, including their bias, toxicity and tendency to make things up, without needing the budget of a large company. Meta has been here before: it released OPT-175B in a similar way in May 2022, and in November it took down the public demo of its scientific model Galactica after three days of criticism.

My view is that the paper may matter more than the weights. It shows that a model a single well-equipped lab can run is competitive with the systems everyone is talking about, using only data anyone could collect. Whether access through an application form can hold, once thousands of people have copies, is another question.

## Afterwards

Within a week, the full weights leaked through a torrent link posted on 4chan. The open-source community took the leak as a starting point: within days, Georgi Gerganov wrote llama.cpp to run 4-bit quantized LLaMA on ordinary computers, and in March Stanford researchers fine-tuned LLaMA-7B on 52,000 instruction-response pairs generated with OpenAI's text-davinci-003, for less than $600, to create Alpaca. Fine-tuned variants such as Vicuna, WizardLM and Koala followed, and 4-bit and 8-bit formats (GGML, then GGUF) became standard ways to run large models without expensive GPUs. When Meta released Llama 2 in July 2023 with a licence that allowed commercial use, this ecosystem made adoption almost immediate.

**Sources:** [Introducing LLaMA: A foundational, 65-billion-parameter large language model (Meta AI)](https://ai.meta.com/blog/large-language-model-llama-meta-ai/), [LLaMA: Open and Efficient Foundation Language Models (arXiv)](https://arxiv.org/abs/2302.13971), [Alpaca: A Strong, Replicable Instruction-Following Model (Stanford CRFM)](https://crfm.stanford.edu/2023/03/13/alpaca.html)
