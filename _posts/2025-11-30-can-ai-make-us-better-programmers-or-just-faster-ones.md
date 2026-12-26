---
title: 'Can AI Make Us Better Programmers or Just Faster Ones?'
excerpt: "Faster is not the same as better: why AI speeds up mechanical programming, the calibration problem, and what still makes a programmer better."
date: 2025-11-30
permalink: /posts/2025/11/can-ai-make-us-better-programmers-or-just-faster-ones/
tags:
  - artificial-intelligence
  - programming
  - software
---

AI tools have made certain parts of programming faster in ways that are hard to argue with. Generating a function from a description, explaining what an error message means, writing test cases for a known interface, translating code between languages — these tasks take a fraction of the time they did two years ago. That efficiency gain is real and significant.

The harder question is whether faster programming produces better programmers, or just faster ones.

## What faster looks like

GitHub's research on Copilot, published in 2022, found that developers using the tool completed a task roughly 55% faster in a controlled experiment. The task, writing an HTTP server in JavaScript, was well-defined, scope-limited, and in a language well-represented in training data. This is consistent with what most developers report: the speedup is sharpest for the mechanical and predictable parts of programming — boilerplate, standard patterns, converting known logic into code.

The slowdown in understanding comes later. Code that arrives quickly — before the problem is fully clear — can look complete before it is. It may solve the stated problem while missing the unstated constraints. A function that handles the happy path correctly but fails silently on unexpected input is not a solution, but it looks like one.

## When feeling faster is not being faster

Even the speed itself is less certain than it seems. In July 2025 the research group METR published a randomized controlled trial with 16 experienced open-source developers working on 246 real tasks in mature repositories they knew well, on average for about five years. Each task was randomly allowed or not allowed to use AI tools, mostly Cursor with Claude models. Before starting, the developers expected AI to cut their time by 24%. With AI allowed, they actually took 19% longer. The most striking number came afterwards: even after the study, they estimated that AI had made them about 20% faster.

METR is careful not to generalize. The sample is small, the developers were experts in their own code, and the tools were those of early 2025. But the gap between what people measured and what they felt is the important part. Waiting for a suggestion, reading it, fixing the part that is almost right, and prompting again all feel like progress, because something is always happening on the screen. Thinking quietly about the problem does not feel like progress, even when it is. If our own sense of speed is unreliable, then "it feels faster" is a weak reason to change how we work, and an even weaker reason to believe we are getting better.

## The calibration problem

AI assistants in 2025 produce plausible code with a uniform tone of confidence regardless of whether the answer is correct or not. This is a calibration problem: the output of a certain AI-generated explanation looks the same whether it is right, subtly wrong, or completely hallucinated. A developer who receives an explanation and accepts it without checking has not learned anything — they have outsourced the thinking to a system that may have given them a false understanding.

The appropriate response is not skepticism of every word, but the habit of verification: can I trace this code myself? Does this explanation match what I already know? Is there a simpler way to confirm this?

Developers seem to have learned this from experience. In Stack Overflow's 2025 Developer Survey, 84% of respondents said they use or plan to use AI tools, up from 76% the year before, yet 46% said they distrust the accuracy of the output and only about 33% said they trust it. The most common frustration, named by 66%, was solutions that are "almost right, but not quite", and 45% said debugging AI-generated code takes more time. Almost right is the expensive kind of wrong. A completely wrong answer is rejected in seconds; an almost right one is accepted, and the cost appears later.

## Using the tool without losing the practice

For my own work, I have settled on a few habits that try to keep the speed without giving up the learning. When I am working in a language or library I do not yet know well, I write the first version myself and only then ask the assistant for an alternative, so that I compare two solutions instead of accepting one. When I ask for an explanation, I check at least one claim in it against the documentation or by running a small test. When a suggestion fixes a bug, I make sure I can say what the bug was before I accept the fix. And for problems that are mainly about thinking, such as the design of a data structure or the order of operations in a concurrent program, I keep the assistant closed until I have a plan on paper.

None of this is new advice. It is how people learned from books, colleagues and Stack Overflow answers before. The difference is that an assistant makes skipping these steps very easy, so they now have to be a choice.

## What actually makes programmers better

Better programming means different things depending on context, but most definitions include: the ability to understand a system well enough to change it predictably, the ability to identify when a proposed solution has a flaw, and the ability to explain what something does and why. These are not the parts that AI has made faster.

Reading code carefully — tracing execution, understanding invariants, noticing what is missing — is a skill that has not been automated. Asking "what is the real problem here?" before writing anything is not a skill that AI prompts you to develop. Deciding that a feature should not be built at all requires judgment that does not come from generating it quickly.

The most useful mental model I have found: AI as a tool that amplifies existing direction. A programmer who already asks the right questions can use AI to implement answers faster. A programmer who skips the questions can now produce larger volumes of questionable code more quickly.

For me, the personal standard is simple: if I cannot explain the main idea of a piece of AI-generated code in my own words, I have not finished working on it. The code may be in the repository, but the understanding is not yet mine. That distinction matters when something breaks at 2am and the AI assistant's suggestion does not help.

**Sources:** [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR)](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [2025 Developer Survey: AI (Stack Overflow)](https://survey.stackoverflow.co/2025/ai), [Research: quantifying GitHub Copilot's impact on developer productivity and happiness (GitHub Blog)](https://github.blog/news-insights/research/research-quantifying-github-copilots-impact-on-developer-productivity-and-happiness/)
