---
title: Anthropic Releases Claude Opus 4.6
excerpt: "Claude Opus 4.6: pricing, context window, agentic coding and tool use, and where it fits among Anthropic's models in February 2026."
date: 2026-02-15
permalink: /posts/2026/02/anthropic-releases-claude-opus-4-6/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Anthropic released Claude Opus 4.6 on February 5, 2026, less than three months after Opus 4.5. It is available in the Claude apps, the API (as `claude-opus-4-6`) and the major cloud platforms. On paper it is an incremental version number. In practice, several of the changes are about something bigger than a benchmark: how long a model can keep working on one task without losing the thread.

## Price, context and output

The standard price did not change: $5 per million input tokens and $25 per million output tokens, the same as Opus 4.5. Only a year ago, Opus-class models cost three times as much, so the top model is no longer something you save for rare cases.

The context window is 200,000 tokens by default, and a 1-million-token window is in beta on the Claude Developer Platform. This is the first Opus model with a window that large. Prompts above 200,000 tokens cost more ($10 input, $37.50 output per million) and are available only on Anthropic's own platform. Output can be up to 128,000 tokens in a single response.

A large window is only useful if the model can actually find things in it. Anthropic's figure here is 76% on the 8-needle, 1-million-token version of the MRCR v2 test, compared with 18.5% for Sonnet 4.5. That gap is larger than the gaps on most coding benchmarks.

## Built for long agentic work

Anthropic positions Opus 4.6 for agentic tasks: work where the model runs tools, reads and edits files, executes code and searches the web over minutes or hours rather than answering a single question. Several new features serve that goal:

- **Adaptive thinking.** The model decides for itself when deeper reasoning is worth it, instead of the developer switching extended thinking on or off.
- **Effort levels.** Developers can choose low, medium, high (the default) or max, trading quality against speed and cost.
- **Context compaction (beta).** When a conversation nears a set limit, older parts are summarised and replaced, so long sessions can continue.
- **Agent teams.** A research preview in Claude Code where several agents work in parallel on parts of a task and coordinate with each other.

On the benchmarks, Anthropic reports the highest score of any model on Terminal-Bench 2.0, which tests agentic coding in a command-line environment, and the top score on Humanity's Last Exam. On SWE-bench Verified it reports 81.4% with a modified prompt; the standard score is an average over 25 trials. On GDPval-AA, a test of professional knowledge work, it reports a lead of about 144 Elo points over GPT-5.2, which means its answers were preferred roughly 70% of the time in direct comparisons.

These are all Anthropic's own figures from the launch post, and some of the comparison scores were taken from other labs' publications rather than rerun. Independent results on public leaderboards usually take a few weeks to appear, so I treat the exact numbers as a first indication, not a final ranking.

## The security question

Anthropic also says the model is better at cybersecurity work, and that it built six new probes to detect potentially harmful responses and track misuse. It plans to expand defensive uses, such as finding and fixing vulnerabilities in open-source software, and says it may add real-time intervention to block abuse.

This is the dual-use problem in a very direct form. A model that can read a large codebase, follow data across components and find the one unchecked input is a very good security auditor. The same skill lowers the expertise needed to attack that codebase. Probes and monitoring are a reasonable response, but they work only as well as the people watching the results.

## My view

The feature I find most important here is not a benchmark number but compaction combined with the long context. Many failures of coding agents are not about intelligence. The agent forgets a constraint from the start of the session, or its context fills up with old tool output. Anything that helps a model stay consistent over a long session will matter more in daily use than another point on SWE-bench. Whether Opus 4.6 actually does this well is something to test on real projects over the next few weeks, not something a launch post can settle.

**Sources:** [Introducing Claude Opus 4.6 (Anthropic)](https://www.anthropic.com/news/claude-opus-4-6)
