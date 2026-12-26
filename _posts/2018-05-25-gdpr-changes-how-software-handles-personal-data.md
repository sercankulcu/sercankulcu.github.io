---
title: GDPR Changes How Software Handles Personal Data
excerpt: "How GDPR, enforceable from May 2018, forced engineers to build data deletion and export tools and brought cookie consent banners to the web."
date: 2018-05-25
permalink: /posts/2018/05/gdpr-changes-how-software-handles-personal-data/
tags:
  - technology
  - computing-history
  - history
---

Today the EU's General Data Protection Regulation (GDPR) becomes enforceable. It was adopted in April 2016, so companies had two years to prepare, and judging by the flood of "we have updated our privacy policy" emails this week, many of them used the last two weeks. The regulation applies to any organization that offers goods or services to people in the EU or monitors their behaviour, wherever the organization is based, which makes it effectively global for any service with European users. Maximum fines are €20 million or 4% of worldwide annual turnover, whichever is higher. That second number is what made boards pay attention.

## What the law asks for

GDPR sets out six lawful bases for processing personal data, among them consent, performance of a contract and legitimate interest. It also lists the rights of the person the data is about: to be informed, to access, to rectification, to erasure (the "right to be forgotten"), to restriction of processing, to data portability, to object, and rights around automated decision-making.

Some obligations are less visible but just as important for engineers. Article 25 requires "data protection by design and by default". Article 33 requires notifying the supervisory authority of a personal data breach within 72 hours of becoming aware of it, where feasible. Requests from individuals must normally be answered within one month. None of these can be met by a lawyer rewriting a policy page; they need working systems.

## Deletion is a hard engineering problem

The right to erasure sounds simple: a "delete my account" button. In practice, personal data is copied everywhere. It sits in the production database, in analytics pipelines, in search indexes, in caches, in log files, in training data for recommendation models, in backups, and in the systems of third-party processors such as email or payment providers. Most of these were designed to keep data, not to forget it. Making deletion real means first knowing where the data lives, which is why many companies spent the last year building data inventories for the first time.

Portability raises a similar problem from the other side. A user can ask for their data in a structured, machine-readable format. Answering these requests by hand does not scale, so companies have been building tooling for subject access requests: find everything linked to one person, collect it, export it.

## Where the cookie banners come from

The consent banners now appearing on every website are often blamed on GDPR, but the cookie rule itself is older. It comes from the ePrivacy Directive, the 2002 directive amended in 2009, which requires consent before storing or reading non-essential information on a user's device. What GDPR changed is the meaning of consent: it must be freely given, specific, informed and unambiguous, shown by a clear affirmative action. Pre-ticked boxes and "by continuing to browse you agree" no longer count. Strictly necessary cookies remain exempt, while analytics and advertising cookies need a real opt-in. A new ePrivacy Regulation is meant to replace the directive, but it is still being negotiated.

## The first day

The first day already shows how uneven compliance is. Several American news sites, including the Los Angeles Times and the Chicago Tribune, simply blocked visitors from Europe this morning rather than risk a fine. The Austrian privacy activist Max Schrems and his organization noyb filed complaints today against Google, Facebook, Instagram and WhatsApp, arguing that "agree or leave" is forced consent. Regulators will now have to decide how strictly to read the text.

## My view

I think the regulation is good for software engineering, even if the banners are annoying. For years, deletion and export were features that never reached the top of the backlog. GDPR moved them there by attaching a price to doing nothing. The danger is that companies treat it as a paperwork exercise and build consent screens designed to make people click "accept". The text of the law is only the start; what it means in practice will depend on enforcement in the next few years.

## Afterwards

The first major fine came in January 2019: France's CNIL fined Google €50 million for insufficient transparency in its Android onboarding consent flow. One study of the most popular websites in EU countries found that 62% showed a cookie consent notice after GDPR took effect, 16 percentage points more than in January 2018, and for many users these notices became the visible face of the law. In July 2019 the UK ICO announced its intention to fine British Airways £183 million for a 2018 data breach affecting about 430,000 customers and staff; the final fine, issued in October 2020, was £20 million.

**Sources:** [Regulation (EU) 2016/679, General Data Protection Regulation (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [We Value Your Privacy ... Now Take Some Cookies: Measuring the GDPR's Impact on Web Privacy (Degeling et al.)](https://arxiv.org/abs/1808.05096)
