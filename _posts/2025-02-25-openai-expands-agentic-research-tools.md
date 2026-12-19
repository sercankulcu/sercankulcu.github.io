---
title: OpenAI Expands Agentic Research Tools
excerpt: "OpenAI's Deep Research and Operator in early 2025: how a long-running research agent works, its inspectable reasoning, the Plus rollout and its limits."
date: 2025-02-25
permalink: /posts/2025/02/openai-expands-agentic-research-tools/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Today, February 25, OpenAI opened Deep Research to all ChatGPT Plus subscribers, with a monthly limit on the number of tasks. Until now it was available only on the $200-per-month Pro plan, where it launched on February 2. It is a good moment to look at what this kind of tool actually does, because it works quite differently from a normal chat answer.

## What Deep Research does

Deep Research runs on a version of OpenAI's upcoming o3 reasoning model, trained to use a web browser and a Python environment. You give it a question, and instead of answering at once it plans a search strategy, runs dozens of searches, opens and reads pages and PDFs, keeps track of what it has found, and changes direction when a source points somewhere new. At the end it writes a long report with citations. OpenAI says a task takes 5 to 30 minutes, and you can leave and come back when it is done.

On Humanity's Last Exam, a hard set of expert-level questions, OpenAI reports 26.6% accuracy for Deep Research with browsing and Python, compared with 9.1% for o1. That number is low in absolute terms, but it shows how much tool use adds to a reasoning model.

The competition is close. Google launched Gemini Deep Research on December 11, 2024, based on Gemini 1.5 Pro and Google Search, and Perplexity released its own Deep Research mode in mid-February. Within three months, the "research agent" became a standard feature rather than a demo.

## What the user sees

While the agent works, a sidebar shows a summary of the steps it has taken and the sources it has used. This is not the model's raw chain of thought. OpenAI does not show the full internal reasoning of its o-series models; the sidebar is a short description of the activity, such as which searches were run and what the agent decided to look at next.

Even this summary is useful. It lets you see early if the agent has misunderstood the question or is following a weak source, and it shows that the report is built from real pages rather than from the model's memory. But it is a progress log, not a proof that the reasoning behind each claim is correct.

## Operator, the other agent

Ten days before Deep Research, on January 23, OpenAI released Operator as a research preview for Pro users in the US. Operator controls a web browser in the cloud. It can click, type and scroll to fill in forms, order groceries or book a table. It hands control back to the user for logins and payments, and it asks for confirmation before important actions.

The two products show the two halves of what OpenAI means by agents: one reads the web, the other acts on it. Both are slow compared with chat, and both are clearly first versions.

## The limits

OpenAI is open about the weak points. Deep Research can still invent facts or draw wrong conclusions, it can struggle to tell an authoritative source from a rumour, and it is often bad at saying how uncertain it is. This last point worries me most. A thirty-page report with forty citations looks authoritative, and the polish makes it easy to forget that one weak blog post can carry a key claim. The more work the agent does for you, the more checking you have to do afterwards.

## My view

I think research agents are the first agent product that is useful today, because reading and summarising is a task where a human can check the output. The value is real for a first survey of an unfamiliar topic. I would not trust a report I have not checked, and I would open at least the sources behind the claims that matter. With a monthly limit on Plus, it also makes sense to keep these tasks for questions that really need an hour of reading.

**Sources:** [Introducing deep research (OpenAI)](https://openai.com/index/introducing-deep-research/), [Introducing Operator (OpenAI)](https://openai.com/index/introducing-operator/), [Gemini Deep Research (Google blog)](https://blog.google/products-and-platforms/products/gemini/google-gemini-deep-research/)
