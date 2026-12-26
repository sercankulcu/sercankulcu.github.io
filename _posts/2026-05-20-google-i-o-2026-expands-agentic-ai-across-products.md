---
title: Google I-O 2026 Expands Agentic AI Across Products
excerpt: "Google I/O 2026 in brief: Gemini 3.5 Flash, Gemini Omni and agentic AI features across Search, Android and Workspace."
date: 2026-05-20
permalink: /posts/2026/05/google-i-o-2026-expands-agentic-ai-across-products/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Google I/O 2026 runs May 19–20 in Mountain View, and Sundar Pichai's keynote yesterday was about one idea: AI that does things for you, not only AI that answers. Google's own list of announcements has a hundred items. Most of them fall into three groups: new models, agents inside existing products, and tools for developers who build agents.

## The models

**Gemini 3.5 Flash** is the headline model. It is the first of the Gemini 3.5 family, built for speed and for taking actions, and it has been generally available since yesterday in the Gemini API, Google AI Studio, Android Studio and Antigravity. Google says it beats Gemini 3.1 Pro on some coding and agentic benchmarks and can often finish tasks "at less than half the cost of other frontier models", though no price appeared in the announcement. It also becomes the default model for AI Mode in Search, which Google says now has more than a billion monthly users. **Gemini 3.5 Pro** is already used inside Google and should roll out next month.

**Gemini Omni** is a different kind of model: it takes text, images, video or audio as input and, for now, produces video. Omni Flash is rolling out to Google AI Plus, Pro and Ultra subscribers in the Gemini app and Flow, and is free for adults in YouTube Shorts Remix. Every Omni video carries an invisible SynthID watermark.

## Agents in everyday products

- **Information agents in Search** run in the background, watch a topic across the web and send you summarised updates. They arrive this summer, first for AI Pro and Ultra subscribers.
- **Gemini Spark** is a personal agent that works on your phone or laptop around the clock under your direction. It starts with trusted testers, with a beta for US AI Ultra subscribers next week. Google says it is designed to check with you before major actions, and that later versions will be able to make payments within a budget and merchant limits you set.
- **Daily Brief** in the Gemini app prepares an overnight summary from your inbox, calendar and tasks.
- **Gmail's AI Inbox** pulls out to-dos, links related documents and drafts replies.
- A **Universal Cart** will follow your shopping across Search, Gemini, YouTube and Gmail.

Google also added a new $100 AI Ultra plan with five times the usage limits of AI Pro.

## Tools for developers

**Antigravity 2.0**, Google's agent-first development environment, becomes a standalone desktop app in which several agents can work in parallel, with an early preview of subagents that cooperate. The Antigravity CLI replaces Gemini CLI, and a new SDK lets developers customise and self-host agents. The Gemini API also gains Managed Agents, which give an agent its own sandboxed Linux environment to work in.

## What changes when the model acts

A chatbot that gives a wrong answer wastes your time. An agent that takes a wrong action can send an email, delete a file or spend money. This is why agentic systems need different engineering from chat. They need state that survives across many tool calls, recovery when a web page or API returns something unexpected, and clear checkpoints where a person approves anything with real consequences. Sandboxes like Managed Agents limit what a mistake can damage, and Spark's "check before major actions" rule is the same idea seen from the user's side.

## My view

The announcements were impressive, but I noticed how much of the agent work is still "coming this summer" or "starting with trusted testers". That is probably wise. Background agents that read your mail and act on it are exactly the kind of feature where one bad story can damage trust for years. The question I will be watching is not how capable Spark is, but how often it asks, and whether users will read the confirmation or just tap "yes" like they do with cookie banners. The payment feature, in particular, deserves very careful design before it reaches everyone.

**Sources:** [100 things we announced at I/O 2026 (Google)](https://blog.google/innovation-and-ai/technology/ai/google-io-2026-all-our-announcements/), [Google I/O 2026 collection (Google)](https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-collection/)
