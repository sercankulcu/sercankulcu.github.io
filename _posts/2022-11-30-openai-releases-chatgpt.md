---
title: OpenAI Releases ChatGPT
excerpt: "ChatGPT's 2022 launch: how RLHF turned GPT-3.5 into a chat assistant, the competitive scramble it triggered, and what it changed for software developers."
date: 2022-11-30
permalink: /posts/2022/11/openai-releases-chatgpt/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

OpenAI released ChatGPT today as a free "research preview". It is a chat interface on the web: you sign up, type a question, and the model answers in conversation, remembering what was said earlier in the same chat. There is no API key to manage and no payment. Until now, using OpenAI's GPT-3 models meant registering as a developer and paying per token, or using the Playground, which feels like a tool for programmers. ChatGPT puts the same kind of model in front of anyone with a browser.

## How it was trained

According to OpenAI, ChatGPT is fine-tuned from a model in the GPT-3.5 series that finished training in early 2022, and it was trained on Microsoft Azure infrastructure. The method is the one OpenAI described for InstructGPT earlier this year, with some changes in how the data was collected. It has three steps:

1. **Supervised fine-tuning.** Human trainers wrote example conversations, playing both the user and the assistant, and the model was trained on them.
2. **A reward model.** Trainers ranked several model answers to the same prompt from best to worst. A second model learned to predict those rankings.
3. **Reinforcement learning from human feedback (RLHF).** The language model was then optimised with Proximal Policy Optimization (PPO) to produce answers the reward model scores highly.

The result is not a new kind of model. The underlying knowledge comes from pre-training, as with GPT-3. What RLHF changes is behaviour: the model follows instructions, stays on topic across several turns, admits some mistakes, and refuses some requests. Two days ago OpenAI also released text-davinci-003 in its API, another GPT-3.5 model trained in a similar way, so the progress is not limited to the chat product.

## What OpenAI itself warns about

The launch post is unusually direct about the limits. ChatGPT sometimes writes plausible-sounding but wrong answers. It is sensitive to how a question is phrased, it tends to be wordy, and it guesses what an ambiguous question means instead of asking. Its safety training can be worked around, and OpenAI uses its Moderation API to block some unsafe content. Two weeks ago Meta took down its Galactica science model after only three days, because it produced confident nonsense in an academic tone. OpenAI is clearly hoping that a chat format, a "preview" label and a feedback button will make the same weakness easier for people to accept.

## Why it matters for developers

Microsoft, which invested $1 billion in OpenAI in 2019, is already its closest partner, and GitHub Copilot, generally available since June, is built on OpenAI's Codex model. So language models are already part of many developers' daily work. What ChatGPT adds is conversation. You can paste an error message, ask why it happens, and then ask a follow-up question about the answer. For explaining code, writing a first draft of a script or turning a vague idea into a list of steps, this format seems much more natural than autocomplete.

Tools for building on these models are also appearing. LangChain (October 2022) and GPT Index (November 2022) are new open-source libraries for connecting GPT-3 to documents, search and other tools. They were designed around the existing completion API, not around ChatGPT, but they point in the same direction: the model becomes one part of a larger program.

My view: the model is impressive, and it is also often wrong in ways that are hard to notice. A developer who uses it should treat each answer like code from a stranger on a forum: useful, possibly brilliant, and to be checked before it goes anywhere important.

## Afterwards

In December 2022, within five days of launch, ChatGPT had one million registered users, and Google's management reportedly declared a "code red" and accelerated the internal development of conversational AI products. Within two months, ChatGPT reached an estimated 100 million monthly active users, faster than any consumer app before it, well ahead of TikTok (nine months) and Instagram (two and a half years); Meta's Threads broke the record in July 2023. On January 23, 2023, Microsoft announced a new multi-year, multi-billion dollar partnership with OpenAI. OpenAI launched ChatGPT Plus on February 1, 2023 at $20 per month, offering priority access during high demand and later priority access to new models. Google announced Bard on February 6, 2023, based on LaMDA, a conversational model Google had developed but not publicly deployed. On February 7, Microsoft began integrating ChatGPT technology into Bing search, the first major search engine to offer a conversational AI interface as a primary feature.

The chat format was codified in the OpenAI Chat Completions API, launched on March 1, 2023, and was later adopted as a de facto standard by many LLM API providers. GPT-4, OpenAI's next-generation model with substantially improved capabilities and multimodal input, launched on March 14, 2023 for ChatGPT Plus subscribers. The ChatGPT Plugins system, announced on March 23, 2023, introduced tool use, allowing the model to call external APIs and search the web, and foreshadowed the agentic paradigm that would define LLM product development in 2024 and 2025. LangChain and GPT Index, renamed LlamaIndex in 2023, became widely used tools. ChatGPT's rapid user growth also exposed the limitations that would dominate AI safety discourse for the following years.

**Sources:** [Introducing ChatGPT (OpenAI)](https://openai.com/index/chatgpt/), [Threads hits 100 million users in five days (Al Jazeera)](https://www.aljazeera.com/news/2023/7/10/threads-hits-100-million-users-in-five-days-in-record-surge)
