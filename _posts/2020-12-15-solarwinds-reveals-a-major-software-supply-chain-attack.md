---
title: SolarWinds Reveals a Major Software Supply Chain Attack
excerpt: "How attackers hid the SUNBURST backdoor in signed SolarWinds Orion updates in 2020, and how the breach made supply-chain security a first-class concern."
date: 2020-12-15
permalink: /posts/2020/12/solarwinds-reveals-a-major-software-supply-chain-attack/
tags:
  - security
  - software
  - computing-history
---

FireEye disclosed on December 8, 2020 that it had been breached and its Red Team tools stolen; investigating that intrusion led to the discovery of a much larger campaign. On December 13, 2020, SolarWinds and the U.S. government simultaneously disclosed that SolarWinds Orion — a widely deployed IT monitoring platform used by the U.S. government, Fortune 500 companies, and critical infrastructure — had been compromised at its build stage. Attackers (reported to be APT29, a Russian state-linked group) had modified SolarWinds' Orion software build process between March and June 2020, inserting a backdoor component called SUNBURST into legitimate, digitally signed Orion updates (versions 2019.4 through 2020.2.1). SolarWinds told investors that up to 18,000 of its roughly 33,000 Orion customers may have installed the malicious updates; the U.S. bodies reported as affected so far include the Treasury, Department of Commerce, Department of Homeland Security, State Department, NIH, and parts of the Department of Defense.

SUNBURST was engineered for stealth and patience. After installation, it waited 12–14 days without any activity to pass initial endpoint security scans. It then contacted command-and-control infrastructure through generated subdomains of avsvmcloud.com. The first contact was made through DNS queries, and the HTTP traffic that followed was disguised as Orion's own telemetry, the Orion Improvement Program. If SUNBURST found certain security or analysis tools running, or a machine that was not joined to a domain, it held back. The compromise reached network monitoring tooling that had privileged visibility into enterprise networks, giving the attackers a persistent observation point inside each victim's environment. Secondary payloads (such as TEARDROP) were deployed selectively to the highest-value targets after initial access was established.

Traditional security perimeters focused on external attackers trying to reach internal systems; SUNBURST entered through a vendor update that thousands of organizations' security policies explicitly trusted and whitelisted.

## Afterwards

In January 2021, Symantec identified a further payload, RAINDROP, and the U.S. government first said the campaign was likely Russian in origin; in April 2021 it formally attributed the intrusion to Russia's SVR intelligence service. In May 2021, President Biden's Executive Order 14028 ordered new security rules for software sold to the federal government, including Software Bills of Materials (SBOMs) that list a product's components. CISA published guidance on build-system security, and major software vendors began implementing reproducible builds, build provenance (the SLSA framework, developed at Google), and enhanced monitoring for anomalous behavior in signed packages. The incident crystallized the concept of software supply chain attacks as a top-tier threat model and established supply-chain integrity as a first-class security requirement for enterprise software.

**Sources:** [Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations (CISA)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), [SolarWinds Form 8-K, December 14, 2020 (SEC)](https://www.sec.gov/Archives/edgar/data/0001739942/000162828020017451/swi-20201214.htm), [Highly Evasive Attacker Leverages SolarWinds Supply Chain (FireEye, December 13, 2020)](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor), [SolarWinds Security Advisory](https://www.solarwinds.com/sa-overview/securityadvisory)
