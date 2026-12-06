---
title: 'How AI Tools Empower Developers To Write Better Code'
excerpt: "What GitHub Copilot does well (boilerplate, API exploration, tests), where it fails (security, business logic), and what it means for learning to code."
date: 2022-10-11
permalink: /posts/2022/10/how-ai-tools-empower-developers-to-write-better-code/
tags:
  - artificial-intelligence
  - career
  - software
---

GitHub Copilot went into technical preview in June 2021 and became generally available on June 21, 2022, at $10 a month or $100 a year, free for verified students and maintainers of popular open-source projects. After almost four months of general use, the reports from developers who use it daily are specific enough to form a clearer picture of what it actually changes.

## What Copilot is doing under the hood

Copilot is built on OpenAI Codex, a model derived from GPT-3 and further trained on public code from GitHub. The Codex paper from July 2021 describes a training set of 159 GB of Python files from 54 million public repositories; the production model covers dozens of languages. When you type in a file, Copilot sends context (the file content, the current cursor position, sometimes adjacent files) to the model and displays completions inline.

The model has no understanding of your system. It does not know what your API expects, what your database schema looks like, or what your company's security policies require. What it knows is what appears in your current file and what patterns it has seen in similar-looking code during training. This distinction matters more than it might seem.

## Three situations where it helps

**Boilerplate you know how to write but do not want to.** Copilot is excellent at generating the seventh REST endpoint in a project where the first six are already visible. It recognizes the pattern from context and fills it in accurately. The developer reviews the result in seconds rather than writing it in minutes.

**API exploration.** When working with an unfamiliar library, Copilot suggestions often reveal possible method calls and parameter shapes. This is faster than switching to documentation constantly. The suggestions may be wrong about specific method names if the library has changed, but they provide a useful starting point.

**Test case generation.** Given a function and some tests, Copilot often suggests additional test cases that cover edge cases you had not explicitly thought of. The quality varies, but it is a prompt for thinking about coverage.

GitHub has also tried to measure the speed-up. In a study published in September, 95 developers were asked to write an HTTP server in JavaScript. The group with Copilot finished in 1 hour 11 minutes on average, the group without it in 2 hours 41 minutes, about 55% faster. It is one task, chosen and run by the company that sells the product, so I read it as a sign rather than proof. Still, it matches what many users report for well-defined, common tasks.

## Where it fails and why

**Security.** Copilot regularly suggests code with SQL injection vulnerabilities, insecure random number generation, hardcoded secrets, and missing input validation. This is not surprising: a model trained on public GitHub code will reproduce common patterns in public GitHub code, and vulnerable code is extremely common in public repositories. A 2021 study from New York University, "Asleep at the Keyboard?", asked Copilot to complete 89 security-relevant scenarios and found that about 40% of the 1,689 programs it produced contained a known type of weakness. Accepting AI-generated code without a security review is a real risk, and the risk is larger because the code looks tidy and confident.

**Business logic and domain knowledge.** If the requirement says "calculate the refund amount according to section 4.2 of the company policy," Copilot cannot help. The model has no access to your policy document. It will produce code that looks like it handles refunds, but whether it handles yours correctly is entirely up to you to verify.

**API version drift.** Copilot's training data has a cutoff. Libraries evolve. The suggested usage of a library method may be from a version that is no longer current. This is especially common with rapidly evolving ecosystems like cloud SDKs and JavaScript frameworks.

## The useful mental model

Think of Copilot as a very fast pair-programmer who has read an enormous amount of code but has never worked in your specific codebase or domain. They produce first drafts quickly. Those drafts need review: not a quick glance, but the same careful reading you would give to a pull request from a stranger.

The useful habit is not "is this suggestion correct?" but rather "under what conditions would this suggestion be wrong?" A good suggestion is one where the failure modes are obvious, the edge cases are handled, and the intent is clear. A dangerous suggestion is one that looks correct but embeds an assumption about your system that the model could not actually have.

## The learning question

This part worries me more than the security results, because Copilot is free for verified students. Anyone with a university email can have it inside their editor today.

The evidence that it can do typical first-year work is already published. In February 2022, at the Australasian Computing Education Conference, Finnie-Ansley and colleagues gave OpenAI Codex the questions from two real Python exams of an introductory programming course. Codex scored about 78% on both. Compared with the 71 students who took the same exams in 2020, it would have ranked 17th, inside the top quarter of the class. The title of the paper, "The Robots Are Coming", says how the authors felt about it.

So a homework problem of the usual size, such as reversing a list, counting words in a file or validating a date, is now something a student can solve by typing a comment and pressing Tab. The code may be correct. The student may have learned nothing about why it works, and will find out only in an exam room without the tool, or later in a job where the problem is not a textbook problem.

I do not think banning the tool is a realistic answer; it runs on the student's own laptop. What changes is what we should check. Reading a piece of code and explaining it, predicting its output, finding the bug in a version that is almost right, or extending a working program with a new rule are all tasks where a suggestion does not replace understanding. Oral checks and in-class exercises become more useful than take-home programs that a model can finish in seconds.

The ability to generate code and the ability to evaluate code are different skills. Copilot has made the first one cheap. The second is now the one worth practising, and it does not grow by pressing Tab.

**Sources:** [GitHub blog: Copilot is generally available](https://github.blog/2022-06-21-github-copilot-is-generally-available-to-all-developers/), [Chen et al., Evaluating Large Language Models Trained on Code (2021)](https://arxiv.org/abs/2107.03374), [GitHub blog: quantifying Copilot's impact on productivity (September 2022)](https://github.blog/2022-09-07-research-quantifying-github-copilots-impact-on-developer-productivity-and-happiness/), [Pearce et al., Asleep at the Keyboard? (2021)](https://arxiv.org/abs/2108.09293), [Finnie-Ansley et al., The Robots Are Coming (ACE 2022)](https://doi.org/10.1145/3511861.3511863)
