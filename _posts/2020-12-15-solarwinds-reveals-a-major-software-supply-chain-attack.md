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

FireEye disclosed on December 8, 2020 that it had been breached and its Red Team tools stolen; investigating that intrusion led to the discovery of a much larger campaign. On December 13, 2020, SolarWinds and the U.S. government simultaneously disclosed that SolarWinds Orion — a widely deployed IT monitoring platform used by the U.S. government, Fortune 500 companies, and critical infrastructure — had been compromised at its build stage. Attackers (reported to be APT29, a Russian state-linked group) had modified SolarWinds' Orion software build process between March and June 2020, inserting a backdoor component called SUNBURST into legitimate, digitally signed Orion updates (versions 2019.4 through 2020.2.1). Approximately 18,000 organizations downloaded the malicious updates; among SolarWinds' roughly 33,000 customers at the time, the installed-base included the U.S. Treasury, Department of Commerce, Department of Homeland Security, State Department, NIH, and parts of the Department of Defense.

SUNBURST was engineered for stealth and patience. After installation, it waited 12–14 days without any activity to pass initial endpoint security scans. It then contacted command-and-control infrastructure using domain names (avsvmcloud.com subdomains) chosen to resemble legitimate SolarWinds network traffic. The C2 protocol was encoded inside DNS queries and HTTP responses in formats that mimicked legitimate Orion telemetry. If SUNBURST detected that it was running in a virtual machine (consistent with a security sandbox), it stopped all activity. The compromise reached network monitoring tooling that had privileged visibility into enterprise networks, giving the attackers a persistent observation point inside each victim's environment. Secondary payloads (such as TEARDROP) were deployed selectively to the highest-value targets after initial access was established.

Traditional security perimeters focused on external attackers trying to reach internal systems; SUNBURST entered through a vendor update that thousands of organizations' security policies explicitly trusted and whitelisted.

## Afterwards

In January 2021, Symantec identified a further payload, RAINDROP, and the U.S. government first said the campaign was likely Russian in origin; in April 2021 it formally attributed the intrusion to Russia's SVR intelligence service. In May 2021, President Biden's Executive Order 14028 required federal contractors to provide Software Bills of Materials (SBOMs) listing all software components. CISA published guidance on build-system security, and major software vendors began implementing reproducible builds, build provenance (the SLSA framework, developed at Google), and enhanced monitoring for anomalous behavior in signed packages. The incident crystallized the concept of software supply chain attacks as a top-tier threat model and established supply-chain integrity as a first-class security requirement for enterprise software.

**Sources:** [Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations (CISA)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), [SolarWinds Security Advisory](https://www.solarwinds.com/sa-overview/securityadvisory)
