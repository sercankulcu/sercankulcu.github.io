---
title: 'Generative AI and Large Language Models'
date: 2026-04-02
description: "Tokens, transformers, scaling laws, RLHF, retrieval and diffusion explain how next-token prediction yields broad abilities and also hallucinations."
permalink: /nature/295-generative-ai-and-large-language-models/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 295
tags:
   - generative-ai
   - transformers
   - artificial-intelligence
---

For a long time, much of machine learning was about classification. Is this image a cat? Is this email spam? Generative AI asks a different question: can a machine produce something new, such as text, images, code, music or video? Large language models (LLMs) became the most visible form of this shift, and they are worth understanding in some detail, because their basic recipe is surprisingly simple and their behaviour is surprisingly broad.

## From prediction to generation

A discriminative model estimates something like

$$P(y \mid x)$$

that is, given an input $$x$$, it predicts a label $$y$$. A generative model instead learns enough about the structure of the data to model or produce the data itself. A language model does this for text by assigning probabilities to sequences of words. Using the chain rule of probability, the probability of a whole sequence can be broken into a product of next-word predictions:

$$P(w_1,\ldots,w_n)=\prod_{t=1}^{n}P(w_t \mid w_1,\ldots,w_{t-1})$$

An autoregressive model learns exactly these conditional probabilities: given the text so far, how likely is each possible next piece? Generation then follows naturally. The model samples a piece, appends it to the context, and repeats.

The pieces are usually not whole words but **tokens**, which may be words, parts of words or punctuation marks. A tokenizer turns text into a list of numerical IDs, and each ID is mapped to a vector called an embedding. This vector is not a dictionary definition; it is a learned representation that happens to be useful for computation. Inside the model, these vectors are repeatedly updated using the surrounding text, so the same token ends up with different internal representations in different contexts. "Bank" in "river bank" and "bank account" starts from the same embedding but quickly diverges. Without this kind of context sensitivity, language would be unmanageable.

## The transformer

Almost all modern LLMs belong to the transformer family, introduced by Vaswani and colleagues in the 2017 paper "Attention Is All You Need". A transformer stacks many layers, and each layer applies attention, a learned nonlinear transformation (the feed-forward block), residual connections and normalisation.

Self-attention lets each token draw information selectively from the other tokens in the context. In its common simplified form,

$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

where the queries $$Q$$, keys $$K$$ and values $$V$$ are linear projections of the token vectors and $$d_k$$ is the key dimension. Each token's query is compared with every key, the scores are turned into weights, and the token receives a weighted mix of the values. This matters because language is full of long-range dependencies: a pronoun may refer to a noun many sentences back, and the closing bracket in a program must match one opened far earlier. Attention gives a direct path between distant positions instead of passing information step by step, as older recurrent networks did.

Attention is not the whole model, though. The feed-forward layers between attention steps build and transform features, and a large share of the parameters live there. Residual connections add each layer's output to its input, so information flows through a "residual stream" that later layers modify rather than rebuild from scratch. This makes very deep networks trainable.

## Training: pretraining, scale and post-training

Training an autoregressive model usually means minimising the cross-entropy of next-token prediction. The model sees a context, outputs a probability distribution over the next token, and is penalised according to how little probability it gave the token that actually came next. No human has to label anything: the text supplies its own targets. This self-supervision is what makes it possible to train on a large fraction of the public text ever written.

The objective looks narrow, but predicting text well requires a lot. To guess the next word of a legal contract, a Python function or a physics explanation, it helps to know grammar, style, facts, the structure of arguments, programming languages and common patterns of reasoning. A narrow objective, applied to enough varied data, pushes the model to build broad internal competence. This first stage, **pretraining**, produces a general-purpose base model.

How good that model becomes depends strongly on model size, data and compute. In 2020 Kaplan and colleagues at OpenAI reported empirical scaling laws: test loss falls smoothly, roughly as a power law, as these resources grow. In 2022 the "Chinchilla" study from DeepMind showed that many models had been too large for their data, and that for a fixed compute budget, parameters and training tokens should grow together. Scaling laws help plan training runs, but they predict loss, not specific abilities. A parameter is just a learned number, and large models have billions or more of them; architecture, data quality, optimisation and the way the model is used at inference time matter as much as the count.

A pretrained model predicts text; it does not yet behave like a helpful assistant. That is the job of post-training. In supervised fine-tuning the model is trained on examples of good responses to instructions. In preference-based methods, people compare pairs of answers and the model learns from those judgments. Reinforcement learning from human feedback (RLHF), used for OpenAI's InstructGPT in 2022, first trains a reward model on the comparisons and then optimises the language model toward higher reward. Direct Preference Optimization (Rafailov and colleagues, 2023) skips the separate reinforcement-learning loop and fits the preference data directly. The methods change quickly; the goal of shaping outputs toward desired behaviour stays the same. This is already a small part of [the alignment problem](/nature/298-ai-alignment-what-should-intelligent-machines-want/), which is more than politeness: it is the problem of controlling what a highly capable generative system does.

## Using a model: context, prompts and tools

At inference time the model receives a finite context window containing instructions, conversation and perhaps whole documents, and it conditions its output on all of it. One of the surprises of GPT-3 in 2020 was **in-context learning**: given a few worked examples in the prompt, the model picks up the pattern and continues it, with no change to its weights. A prompt is therefore a kind of temporary program written in natural language, specifying the task, style and constraints.

Because one large pretrained model can be adapted to writing, coding, translation, question answering and more, such systems are often called **foundation models**. Increasingly they are also multimodal. Vision-language models connect images and text, so they can describe a picture, compare two diagrams or answer questions about a chart; language becomes an interface to perception. Code generation works well partly because programming languages are rigid, highly structured and abundant in training data.

A model need not hold every capability inside its weights. It can call a calculator, a search engine, a database or a code interpreter. Retrieval-augmented generation (RAG), described by Lewis and colleagues in 2020, searches an external source and conditions the answer on what it finds, which helps with specific or recent information. This combines two kinds of memory: patterns stored implicitly in parameters, and explicit information stored in documents and databases. Placed in a loop that interprets a goal, plans, calls tools, inspects the results and revises, a language model becomes an agent. Answering one question is easy; coordinating dozens of steps toward a goal requires memory, state tracking and recovery from errors, and agentic competence turns out to be quite different from fluency.

## Image, audio and video

Generative image models took a different route. Diffusion models, made practical by Ho and colleagues in 2020, are trained to reverse a process of gradual corruption: noise is added to images step by step, and the network learns to remove it. Generation then starts from pure noise and denoises repeatedly until an image appears that fits the text prompt or other conditioning. Latent diffusion (Rombach and colleagues, 2022, the basis of Stable Diffusion) runs this process in a compressed latent space instead of on full-resolution pixels, which makes it much cheaper. Similar ideas extend to speech, music and video, where keeping things coherent over time is the hardest part.

## Strengths and failure modes

LLMs can produce fluent statements that are false, often called **hallucinations**. The term is a metaphor; the underlying issue is ungrounded generation. The model is trained to produce probable continuations, not to look facts up in a verified database, so plausibility can run ahead of truth. Reliable systems therefore separate generation from verification by adding retrieval, calculators, formal checkers or citations. A related problem is calibration: a model's confident tone and its actual accuracy can come apart.

Reasoning performance is uneven. A model may solve a hard multi-step problem and then fail a simple variant of it, which suggests a mix of mechanisms rather than one stable reasoning engine. Asking for intermediate steps, the "chain-of-thought" prompting studied by Wei and colleagues in 2022, improves many tasks, and more generally, spending more computation at inference time helps. Modern systems may generate several candidate solutions, check them and revise, which reconnects LLMs with the classical idea of search. Generative AI does not replace older AI; it absorbs it.

Large models also memorise some training material, which is expected in high-capacity systems, while generalising far beyond it. Telling the two apart is often hard. One helpful view treats pretraining as lossy compression of the statistical structure of human culture: the model cannot store every token, so it must learn reusable regularities. That culture includes science, literature and software, but also prejudice, misinformation and imbalance, and models reproduce both sides. Questions about training-data rights, attribution and derivative outputs are real, but they are legal and social questions separate from how the generation works.

None of this is weightless. A simple chat window hides data centres full of accelerators, networks, cooling and storage that consume large amounts of electricity. Training frontier models is expensive, which concentrates capability in organisations with capital, compute and data; openly released models spread experimentation and reduce central control, with both innovation benefits and misuse risks.

## How to judge what these systems can do

LLMs are tested on knowledge, coding, mathematics, reasoning and instruction following, and no single benchmark defines intelligence. If test questions leak into training data, scores overstate real generalisation, so fresh and interactive evaluations matter more and more. Some abilities seem to appear suddenly as models grow, but Schaeffer and colleagues argued in 2023 that many such jumps come from all-or-nothing metrics; with smoother measures, the growth often looks gradual.

The striking fact remains that next-token prediction, at scale, yields such broad abilities. Broad ability, however, does not by itself prove human-like understanding, consciousness or agency. Critics such as Bender and colleagues, in their 2021 "stochastic parrots" paper, described LLMs as systems that stitch together linguistic patterns without meaning, pointing to the lack of grounding and the dependence on training data. The metaphor captures real limits but can underestimate the abstractions these models learn. Whether a given model can reason, generalise or use tools is an empirical question, to be settled by testing behaviour and studying mechanisms rather than by labels. And "LLM" does not name one fixed level of intelligence: the same transformer can underlie very different systems depending on its training, tools, memory and post-training. What is clear is that learning to predict structured data at scale produces systems whose outputs can look deeply meaningful, and that leaves open whether the meaning lives only in us, the readers, or also in the model.
