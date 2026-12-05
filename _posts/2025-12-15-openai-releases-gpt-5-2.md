---
title: OpenAI Releases GPT-5.2
excerpt: "GPT-5.2 targets reliable agentic work: tool use, long context and coding. Also how release cadence and evals shape teams building on a changing model API."
date: 2025-12-15
permalink: /posts/2025/12/openai-releases-gpt-5-2/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

OpenAI released GPT-5.2 on December 11, 2025, only a month after GPT-5.1 (November 12) and four months after GPT-5 itself (August 7). OpenAI calls it its most advanced model "for professional work and long-running agents". That phrase tells you where the competition is now: not chat, but agents that work through long tasks with tools.

## What was released

GPT-5.2 comes in three variants:

- **Instant**, the fast everyday model (`gpt-5.2-chat-latest` in the API),
- **Thinking**, the reasoning model (`gpt-5.2`),
- **Pro**, the slowest and most careful one (`gpt-5.2-pro`).

In ChatGPT it is rolling out first to paid plans (Plus, Pro, Go, Business and Enterprise). GPT-5.1 stays available to paid users as a legacy model for three months and then goes away. The API adds a new `xhigh` reasoning effort level for Thinking and Pro.

The price went up. GPT-5.2 costs $1.75 per million input tokens and $14 per million output tokens, against $1.25 and $10 for GPT-5.1. OpenAI argues that the model needs fewer tokens to finish a task, so the cost per task can still be lower. That may be true, but it depends on your workload, and it is something to measure rather than accept.

## The reported gains

Compared with GPT-5.1 Thinking, OpenAI reports these results for GPT-5.2 Thinking:

| Benchmark | GPT-5.1 Thinking | GPT-5.2 Thinking |
|---|---|---|
| SWE-bench Verified | 76.3% | 80.0% |
| SWE-Bench Pro (public) | 50.8% | 55.6% |
| GPQA Diamond (no tools) | 88.1% | 92.4% |
| ARC-AGI-2 (Verified) | 17.6% | 52.9% |
| Tau2-bench Telecom (tool use) | 95.6% | 98.7% |

On GDPval, a test of real professional tasks such as spreadsheets and presentations, OpenAI says GPT-5.2 Thinking wins or ties against human experts 70.9% of the time; the comparison figure it gives is 38.8% for GPT-5. It also says answers with factual errors became about 30% less common than with GPT-5.1, and it reports better accuracy on very long inputs, up to 256,000 tokens.

Most of these are steady improvements, not a jump. The ARC-AGI-2 number is the exception and will get the headlines. The coding and tool-use numbers matter more for the people who will actually pay for the model.

## Release cadence as an engineering problem

GPT-3 (2020) to GPT-4 (2023) took nearly three years. GPT-4 to GPT-5 took about two and a half. Now there are three GPT-5 versions in four months. Anthropic shipped Claude Opus 4.5 and Google shipped Gemini 3 Pro in November too, so every major lab is on the same fast cycle.

For a team building a product on these APIs, this changes the job. The model is now a dependency that changes every few weeks, and a "better" model can still break your prompts. A model that follows instructions more literally, for example, may stop doing something your old prompt only implied. The practices that help are not new; they are the same ones we use for any changing library:

- **Pin versions.** Use dated snapshots such as `gpt-5-2025-08-07` in production, not rolling aliases.
- **Keep an evaluation set.** Collect a few hundred real inputs with known good outputs, and run every new model on them before switching.
- **Watch cost per task, not cost per token.** GPT-5.2's pricing makes this point by itself.
- **Plan for retirement.** A three-month legacy window is short if your release process is slow.

## My view

I find the release pace more significant than any single score in the table. The gap between GPT-5.1 and GPT-5.2 is real but modest, and for many teams the work of testing and migrating will cost more than the improvement is worth in the short term. My advice to anyone building on these models is boring but useful: treat the model like a database engine or a compiler. Upgrade on purpose, test before you upgrade, and never let a rolling alias change your production system without you knowing.

**Sources:** [Introducing GPT-5.2 (OpenAI)](https://openai.com/index/introducing-gpt-5-2/), [Introducing GPT-5 (OpenAI)](https://openai.com/index/introducing-gpt-5/)
