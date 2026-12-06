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

The EU's General Data Protection Regulation (GDPR) became enforceable on May 25, 2018, two years after its adoption in April 2016. It applied to any organization processing personal data of EU residents, regardless of where the organization was headquartered — making it effectively a global regulation for any company with EU users. Maximum fines were €20 million or 4% of global annual turnover, whichever was higher.

GDPR codified six lawful bases for processing personal data (including consent, legitimate interest, and contractual necessity) and established eight data subject rights: the right to be informed, access, rectification, erasure (“right to be forgotten”), restriction of processing, data portability, objection, and rights related to automated decision-making. The right to erasure and right to data portability in particular forced engineering teams to build infrastructure that had previously been deferred: a “delete my account” endpoint that scrubbed data from production databases, analytics pipelines, recommendation models, search indexes, backup archives, and third-party processors required coordinated work across systems that had often been designed without deletion in mind. Data portability required a machine-readable export of all personal data the organization held — prompting many companies to build DSAR (Data Subject Access Request) tooling for the first time.

The consent requirement — that freely given, specific, informed, unambiguous consent was required before placing non-essential cookies — drove the explosion of cookie consent banners visible on websites worldwide. The ePrivacy Directive, read alongside the GDPR's definition of consent, distinguished between strictly necessary cookies (exempt from consent) and analytics, advertising, and social cookies (requiring explicit opt-in).

## Afterwards

The first major fine came in January 2019: France's CNIL fined Google €50 million for insufficient transparency in its Android onboarding consent flow. By 2019, the majority of major websites served visitors a consent modal before loading any analytics or advertising code, a visible and often-criticized user-experience change that became synonymous with GDPR compliance to non-technical users. In July 2019 the UK ICO announced its intention to fine British Airways £183 million for a 2018 data breach affecting about 430,000 customers and staff; the final fine, issued in October 2020, was £20 million.

**Sources:** [Regulation (EU) 2016/679, General Data Protection Regulation (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
