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

OpenAI released ChatGPT on November 30, 2022 as a free research preview powered by a model fine-tuned from the GPT-3.5 series using InstructGPT-style techniques developed by OpenAI researchers in 2022. The training pipeline combined supervised fine-tuning (human contractors writing example conversations demonstrating helpful assistant behavior), reward model training (human raters comparing pairs of model responses and indicating which was better), and reinforcement learning from human feedback (RLHF) using Proximal Policy Optimization (PPO) to update the language model's weights toward higher-scoring responses. The resulting model was dramatically better than raw GPT-3 at following instructions, maintaining topic coherence across a conversation, declining inappropriate requests, and producing well-structured output — behaviors that emerged from the RLHF process rather than raw pretraining. The web interface (chat.openai.com) required only a free account and a web browser, making it the first large language model experience accessible to a mainstream audience without any technical setup. OpenAI had previously offered GPT-3 access through an API requiring developer registration and payment, which limited its reach to technically sophisticated users. ChatGPT eliminated that barrier.

Microsoft, which had invested $1 billion in OpenAI in 2019, was already a close partner of OpenAI. GitHub Copilot, Microsoft's AI code completion tool (GA June 2022), was already using GPT-based models.

For software developers, ChatGPT's emergence as a mainstream interface had implications beyond the specific model's capabilities. The chat format — system prompt, user messages, assistant messages — offered a simple abstraction for LLM interaction. Frameworks like LangChain (October 2022) and LlamaIndex (November 2022) had launched weeks before ChatGPT, for building applications on top of the conversational model interface: retrieval-augmented generation, document question-answering, autonomous agents, and code generation pipelines. ChatGPT also had clear limitations: the model would invent plausible-sounding citations, confidently assert incorrect facts, and produce biased or harmful content when prompted carefully, despite its RLHF training — demonstrating that human preference optimization improved user satisfaction substantially without guaranteeing factual accuracy or preventing misuse.

## Afterwards

In December 2022, within five days of launch, ChatGPT had one million registered users, and Google's management reportedly declared a "code red" and accelerated the internal development of conversational AI products. Within two months, ChatGPT reached 100 million monthly active users, the fastest product in history to reach that milestone, surpassing TikTok (nine months) and Instagram (two and a half years) by a wide margin. On January 23, 2023, Microsoft announced a new multi-year, multi-billion dollar partnership with OpenAI. OpenAI launched ChatGPT Plus on February 1, 2023 at $20 per month, offering priority access during high demand and later priority access to new models. Google announced Bard on February 6, 2023, based on LaMDA, a conversational model Google had developed but not publicly deployed. On February 7, Microsoft began integrating ChatGPT technology into Bing search, the first major search engine to offer a conversational AI interface as a primary feature.

The chat format was codified in the OpenAI Chat Completions API, launched on March 1, 2023, and was later adopted as a de facto standard by nearly every LLM API provider. GPT-4, OpenAI's next-generation model with substantially improved capabilities and multimodal input, launched on March 14, 2023 for ChatGPT Plus subscribers. The ChatGPT Plugins system, announced on March 23, 2023, introduced tool use, allowing the model to call external APIs and search the web, and foreshadowed the agentic paradigm that would define LLM product development in 2024 and 2025. LangChain and LlamaIndex suddenly became widely used tools. ChatGPT's rapid user growth also exposed the limitations that would dominate AI safety discourse for the following years.

**Sources:** [Introducing ChatGPT (OpenAI)](https://openai.com/index/chatgpt/)
