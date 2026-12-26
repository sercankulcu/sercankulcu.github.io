---
title: OpenAI Releases GPT-5
excerpt: "OpenAI's GPT-5 combined fast chat and extended reasoning in one system; the post covers the reported benchmarks and the routing trade-off."
date: 2025-08-15
permalink: /posts/2025/08/openai-releases-gpt-5/
tags:
  - technology
  - computing-history
  - history
---

OpenAI released GPT-5 on August 7, 2025. It went to ChatGPT users on the Free, Plus ($20/month), Pro ($200/month) and Team plans on day one, with Enterprise and Edu following a week later, and it was available in the API at the same time. A week on, the launch looks less like a single model release and more like a change in how OpenAI wants people to use its products.

## One system instead of a model picker

Until this month, a ChatGPT user had to choose. GPT-4o was the fast general model, o3 was the slow and careful reasoner, o4-mini was the cheaper reasoner, and there were several others in the menu. Most people did not know which one to pick, and many never left the default.

GPT-5 hides that choice. In OpenAI's description it is a system with three parts: a fast model for most questions, a deeper reasoning model called GPT-5 thinking, and a real-time router that decides which one answers. The router looks at the type of conversation, how hard the request seems, whether tools are needed, and explicit signals from the user, such as writing "think hard about this". OpenAI says the router keeps learning from signals like when users switch models and how often answers turn out to be correct, and that it plans to merge the two models into one later.

In the API the picture is different. Developers still choose the model directly (GPT-5, GPT-5 mini or GPT-5 nano) and set a reasoning effort level themselves. The main model costs $1.25 per million input tokens and $10 per million output tokens, which is half of GPT-4o's input price and the same output price.

## The numbers OpenAI reported

- **SWE-bench Verified** (fixing real GitHub issues): 74.9%
- **Aider Polyglot** (code editing in several languages): 88%
- **AIME 2025** (competition math, no tools): 94.6%
- **MMMU** (visual reasoning): 84.2%

The claims about accuracy were more interesting to me than the scores. With web search on, OpenAI says GPT-5 answers are about 45% less likely to contain a factual error than GPT-4o answers, and with thinking on, about 80% less likely than o3. It also says GPT-5 thinking reaches o3's results while using 50–80% fewer output tokens. Fewer tokens means lower cost and shorter waits, which matters more in daily use than one or two points on a benchmark.

## The routing trade-off, in practice

The weak point of a router is that it can be wrong, and the first days showed this clearly. On launch day the automatic switcher was out of service for part of the day, and Sam Altman said this made GPT-5 seem "way dumber" than it really was. At the same time, OpenAI had removed GPT-4o and the other older models from ChatGPT. Many users complained loudly: some had built their work around a particular model, and some simply preferred GPT-4o's warmer tone. Within about a day, OpenAI said it would bring GPT-4o back for paying users and promised higher GPT-5 limits for Plus subscribers.

So the trade-off is real. A router removes friction for most users and lets OpenAI spend expensive reasoning only where it helps. But it also takes away control and predictability. If the same question gets a quick answer one day and a long reasoned one the next, you do not know which "GPT-5" you are talking to.

## My view

I think the unified design is the right direction for a consumer product. Very few people want to learn the difference between o3 and o4-mini. For engineering work, though, I would still choose the model and the reasoning effort myself, and I am glad the API allows this. The return of GPT-4o also shows something every software team learns sooner or later: removing a feature people depend on, even an old one, costs more trust than adding a new one gains.

**Sources:** [Introducing GPT-5 (OpenAI)](https://openai.com/index/introducing-gpt-5/), [GPT-5 System Card (OpenAI)](https://openai.com/index/gpt-5-system-card/), [OpenAI's big GPT-5 launch gets bumpy (Axios)](https://axios.com/2025/08/12/gpt-5-bumpy-launch-openai)
