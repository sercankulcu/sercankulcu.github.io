---
title: 'How Can I Stay Up-to-date With New Technologies And Best Practices?'
excerpt: "How to stay current in software in 2022: documentation, newsletters, engineering blogs, GitHub, books and building, plus choosing what not to learn."
date: 2022-03-16
permalink: /posts/2022/03/how-can-i-stay-up-to-date-with-new-technologies-and-best-practices/
tags:
  - career
  - software
  - productivity
---

Three months ago, many developers learned the name of a library they had never knowingly used. On 9 December 2021 a vulnerability in Log4j, a Java logging library, was disclosed, and teams everywhere spent the holidays searching their systems for it. The people who reacted fastest were probably not the ones who read the most tech news. They were more likely the ones who already knew what their software depended on and where its security notices were published.

That is a useful way to think about "staying up to date". Following everything is impossible: in early 2022 Rust is growing in systems work, TypeScript is becoming the default for large JavaScript projects, Kubernetes is in every deployment discussion, and GitHub Copilot is still in technical preview. I think the goal is narrower: know your own tools deeply, keep a light awareness of the rest, and have a way of deciding what to ignore.

## Start with what you already use

For a tool I use every day, the most valuable sources are its official documentation, its release notes and its security advisories. Tutorials are easier to read, but they age quickly and often describe an older version. Release notes tell me what changed and what will be removed next. Deprecation warnings and known problems tend to live there, not in blog posts.

For dependencies, I let tools do the watching. GitHub's Dependabot can open an alert or a pull request when a library in a repository has a known vulnerability or a new version. It is not perfect, but it turns "I should check my dependencies sometime" into a list that arrives by itself.

## A small, fixed set of newsletters

For everything outside my daily tools, I want awareness, not depth: knowing that something exists, so that when I meet it later it is not completely new. A few newsletters do that well:

- **TLDR**, short daily summaries of technology and developer news
- **Hacker Newsletter**, a weekly selection from Hacker News
- **Java Weekly** from Baeldung, for the Java ecosystem
- **Last Week in AWS**, which explains cloud news with some humour, even if AWS is not your platform

The important word is *fixed*. I would rather skim four sources every week than subscribe to twenty and feel guilty about the unread pile.

## Read how others failed

Engineering blogs from companies such as Cloudflare, Stripe, Netflix and Spotify describe real problems under real load. The best posts are incident reports: what broke, how long it took to notice, and what they changed afterwards. Cloudflare in particular publishes detailed write-ups of its own outages. Your system will probably never see that traffic, but the reasoning carries over, and a post-mortem teaches more than a success story.

GitHub issues serve a similar purpose on a smaller scale. The open issues of a library show how it behaves outside its polished documentation, and the closed ones often contain the workaround you need.

## Books for what does not change

An article about a framework version is outdated within months. A good book on networks, operating systems or data systems stays useful for years. *Designing Data-Intensive Applications* by Martin Kleppmann, *The Pragmatic Programmer*, and Kurose and Ross's *Computer Networking: A Top-Down Approach* are examples. Their specific products may date, but their explanations of replication, trade-offs and protocols do not.

## Build something small

Reading creates familiarity. A small project shows where the documentation is wrong, where the tutorial skipped a step, and which questions you did not know to ask. It only needs to be real enough to break. When I want to judge a new tool, a weekend experiment tells me more than a month of opinions about it.

## Choosing what not to learn

This is the hardest part. Web3, the metaverse and a steady flow of JavaScript frameworks are everywhere this year, and most of it will not affect your work.

One tool I find helpful is the Thoughtworks Technology Radar, published twice a year. It sorts tools and techniques into four rings: Adopt, Trial, Assess and Hold. The labels are one company's opinion, but the habit behind them is worth copying. For each new thing, decide whether you will use it now, try it on something small, keep an eye on it, or deliberately avoid it. Most things belong in "keep an eye on it", which costs almost nothing.

Another rough rule: technology that has been useful for a long time tends to stay useful. SQL, Unix tools and HTTP are older than most of my students, Git turns seventeen this year, and all four are still central to the job. A framework that appeared last year may be gone in two.

## My routine, briefly

Daily, nothing beyond my own tools. Weekly, the newsletters and anything Dependabot flags. Every few months, a look at the Radar and one small experiment with something new. Staying current, for me, is a matter of deciding where attention goes, and accepting that most of the industry will move on without my noticing.
