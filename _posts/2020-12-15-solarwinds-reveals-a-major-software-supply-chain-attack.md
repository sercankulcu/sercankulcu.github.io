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

On December 8, the security company FireEye announced something that security companies do not like to announce: it had been broken into, and the tools it uses to test its customers' defences had been stolen. While its people were looking for the way in, they found that the door was not in their own building. It was in a program they had bought.

The program is Orion, made by SolarWinds in Texas. Large organizations use it to watch their networks: which servers are up, which connections are slow, which device has stopped answering. On December 13, SolarWinds and the US government confirmed that somebody had hidden a back door in it.

## A signed and genuine update

What makes this case different is where the back door was put. The attackers did not send infected files to the victims. They got into SolarWinds' own build system, the machines that turn source code into the finished product, and added their code there. The result was then signed with SolarWinds' digital certificate and offered on its website, like any other update, between March and June this year.

So every usual check gave the right answer. The file came from the right company, the signature was valid, and the administrator who installed it promptly was doing the job well. SolarWinds has told its investors that up to 18,000 of its roughly 33,000 Orion customers may have installed one of these versions.

## A burglar with patience

FireEye calls the hidden code SUNBURST, and its description reads like the work of people who had plenty of time. After installation it does nothing at all for up to two weeks. Then it checks where it is. If it finds certain security programs, or if the computer does not belong to a company network, it stays quiet. Only then does it report home, first with a DNS query, the kind of question every computer asks all day, for an address under avsvmcloud.com. The traffic that follows is dressed up to look like Orion's own usage statistics.

Most of the 18,000 were probably never touched again. For the interesting ones, the attackers brought in further tools by hand. The names reported so far explain what they were interested in: the Treasury, the departments of Commerce, State and Homeland Security, the National Institutes of Health and parts of the Pentagon. Newspapers, quoting officials, point to APT29, a group connected with Russian intelligence. The government has not said so itself.

It was also a clever choice of program. A tool that monitors the network must be allowed to talk to everything in it, so nobody is surprised when it does.

## Whom do we trust?

For years the advice to every user has been the same: install updates quickly, and only from the maker. The advice is still good. Far more computers are broken into through old holes than through new updates. But it rests on a chain that we rarely look at. We trust the update because we trust the signature, and we trust the signature because we trust the company. The company, in turn, trusts its build servers, and this time that was the weak link.

The uncomfortable part is that a customer could not have seen this. Checking the source code would not have helped either, because the source was clean and the change was made on the way from the source to the product. If there is a cure, it has to begin on the maker's side, with a way to show that what was shipped is really what was written.

## Afterwards

In January 2021 Symantec described a further tool from the same campaign, RAINDROP, and the US government said that the attack was likely Russian in origin. In April it named Russia's foreign intelligence service, the SVR. In May 2021 President Biden signed Executive Order 14028, which set new security rules for software sold to the federal government, among them a Software Bill of Materials, a list of the components inside a product. Build systems received the attention they had lacked: CISA published guidance on protecting them, and Google proposed SLSA, a framework for proving how and from what a program was built.

**Sources:** [Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations (CISA)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), [SolarWinds Form 8-K, December 14, 2020 (SEC)](https://www.sec.gov/Archives/edgar/data/0001739942/000162828020017451/swi-20201214.htm), [Highly Evasive Attacker Leverages SolarWinds Supply Chain (FireEye, December 13, 2020)](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor), [SolarWinds Security Advisory](https://www.solarwinds.com/sa-overview/securityadvisory)
