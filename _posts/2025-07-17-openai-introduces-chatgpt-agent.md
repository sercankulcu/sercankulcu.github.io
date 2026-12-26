---
title: OpenAI Introduces ChatGPT Agent
excerpt: "ChatGPT Agent combined browsing, code execution and files into one stateful workflow; how OpenAI handled reliability and prompt-injection risk."
date: 2025-07-17
permalink: /posts/2025/07/openai-introduces-chatgpt-agent/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

OpenAI launched ChatGPT Agent on July 17, 2025. The short description is that it merges two earlier products, Operator (January) and deep research (February), into ChatGPT itself. The longer description is more interesting: it is the first time OpenAI has put a general-purpose agent, one that can act and not only read, in front of its normal paying users.

## One computer, many tools

The agent works inside a virtual computer that OpenAI runs. It has a visual browser that clicks and types like a person, a faster text-based browser for reading, a terminal for running code, direct API access, and ChatGPT connectors such as Gmail and GitHub. The important design choice is that all of these share one session. The agent can find a dataset on the web, download the CSV, write a Python script to clean it, fix the script when it fails, build a chart and put it into a slide deck, without the user explaining the context again at each step. Tasks can also be scheduled to repeat, for example a weekly report.

Before this, the pieces were separate. Operator could use a browser but could not run code. Code Interpreter, from 2023, could run code but in a closed sandbox without the web. Deep research could read but not act. Operator's standalone site will be closed in a few weeks, and deep research is now built into the agent, though the original version can still be chosen from the menu.

## The numbers OpenAI reports

On Humanity's Last Exam, OpenAI reports 41.6% for the agent, which it calls a new best for a single attempt (xAI claimed 44.4% last week for Grok 4 Heavy, which runs several agents in parallel), and 27.4% on FrontierMath with tool use. On SpreadsheetBench, which tests editing real spreadsheets, it reports 45.5%, against 20.0% for Copilot in Excel. These are the company's own measurements, and they say little about how often a long, real task finishes correctly, which is the number users care about.

## Why agents fail differently

A chat model that writes one bad sentence can still write a good next one. An agent that misreads one web page may call the wrong API, get the wrong data and build a confident report on top of it. Errors add up over a long chain of actions, and a 95% success rate per step becomes a poor rate over thirty steps.

OpenAI's answer is to keep the user in the loop at the risky points. The agent asks for confirmation before actions with real consequences, such as a purchase. A "Watch Mode" requires the user to stay and supervise critical tasks like sending email. High-risk tasks such as bank transfers are refused. When a site needs a login, the user can take over the browser and type the password personally; OpenAI says it does not collect what is typed in that mode. The user can also interrupt at any time and change the instructions.

## Prompt injection and other risks

Prompt injection has been known since 2022: text hidden in a web page or document tells the model to ignore the user and do something else. With a chatbot this is an annoyance. With an agent that can read your Gmail and fill in forms, it becomes a way to steal data. OpenAI says it trained the agent to resist such instructions and added monitoring and confirmations, and it advises users to switch off connectors they do not need. Nobody, including OpenAI, claims the problem is solved.

OpenAI also treats the agent as having "High" capability in biology and chemistry under its Preparedness Framework. It says it has no clear evidence the model could help a novice cause serious harm, but it is applying the stricter safeguards as a precaution.

## Availability

Pro subscribers ($200 per month) get access today, with 400 messages a month. Plus and Team users are to follow over the next few days with 40 messages a month, and Enterprise and Education in the coming weeks. Access in the European Economic Area and Switzerland is not ready yet.

## My view

I think the combination of browser, terminal and files in one session is the right design, and the safety features are sensible. But the 40-message limit on Plus tells you how expensive and slow this still is. For now I see the agent as something to watch closely on a few well-defined tasks, not something to leave alone with an inbox.

**Sources:** [Introducing ChatGPT agent (OpenAI)](https://openai.com/index/introducing-chatgpt-agent/), [Grok 4 (xAI)](https://x.ai/news/grok-4)
