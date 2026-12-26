---
title: Apple Confirms It Slows Some Older iPhones to Protect Batteries
excerpt: "Why Apple throttled older iPhones with worn batteries: the Geekbench evidence, the lithium-ion voltage-sag rationale, and the fines and lawsuits that followed."
date: 2017-12-20
permalink: /posts/2017/12/apple-confirms-it-slows-some-older-iphones-to-protect-batteries/
tags:
  - hardware
  - software
  - computing-history
---

Apple confirmed on December 20, 2017 that iOS includes "performance management" for older iPhones with worn batteries. In plain words, the phone lowers the maximum speed of its CPU and GPU when the battery can no longer supply enough power. Until now Apple had not told users that this could make their phones slower, not in the iOS release notes, the developer documentation or the Settings app.

## How it came out

The story started on Reddit. Earlier this month a user called "TeckFire" wrote that their iPhone 6s had become slow, and that replacing the battery made it fast again. That is an anecdote, but it invited a proper test.

On December 18, John Poole of Primate Labs, the company behind the Geekbench benchmark, published one. He compared Geekbench 4 single-core scores from thousands of iPhone 6s devices on different iOS versions. On iOS 10.2 the scores formed one group. From iOS 10.2.1 they no longer did: beside the main peak there were smaller ones at clearly lower levels, and iOS 11.2 showed the effect more strongly. Poole's conclusion was careful. The pattern pointed to a deliberate change linked to battery condition, not to random variation.

Two days later Apple confirmed it. Performance management came to the iPhone 6, 6 Plus, 6s, 6s Plus and SE with iOS 10.2.1 (released January 23, 2017), and according to Apple's statement iOS 11.2 extended it to the iPhone 7.

## Why a battery can make a phone slow

Apple's technical explanation holds up. A lithium-ion battery wears with every charge cycle. The electrolyte slowly breaks down, lithium builds up on the anode, and the cathode's structure changes. All of this raises the battery's internal resistance.

Resistance matters most under sudden load. When the processor needs a burst of current, a worn battery's voltage drops further than a new one's. If it drops below the level the chip needs to run safely, the phone does not show a low-battery warning. It simply switches off, even with 30% or 40% charge left on the screen. Cold weather and low charge make this more likely.

This is not hypothetical. In 2016 many iPhone 6s owners reported unexpected shutdowns, and in November 2016 Apple started a free battery replacement programme for a batch of iPhone 6s phones made in late 2015. The iOS 10.2.1 change was Apple's general fix: cap peak clock speeds so the phone never asks for more current than the battery can give. Shutdowns fall, and in exchange heavy tasks run slower.

## Right fix, wrong way

I think the engineering decision was defensible. A phone that runs slower is better than a phone that turns off when you open the camera. The problem is that Apple chose for its users and told no one.

A user with a slow iPhone 6s had no way to know that a $79 battery would fix it. Many would reasonably conclude the phone was simply old and buy a new one. Apple says its goal is to prolong the life of devices, and that may be true, but hiding the trade-off makes the most cynical explanation look plausible. A notice in Settings, with the option to choose speed or stability, would have avoided most of this anger. Lawyers and regulators will now ask whether Apple's silence misled customers, and I expect that question to be expensive.

## Afterwards

Apple's response to the public disclosure was a December 28, 2017 open letter in which the company denied any intentional planned obsolescence and reduced out-of-warranty iPhone battery replacement pricing from $79 to $29 for all iPhone 6 and later models for the calendar year 2018 (from January 1, 2019 it became $49 for most models and $69 for the iPhone X). Dozens of class-action suits were filed against Apple in the US. iOS 11.3 (released March 29, 2018) added a Battery Health section in Settings, showing battery maximum capacity as a percentage of original design capacity and a toggle to disable performance management (with a warning that it increased the risk of unexpected shutdowns).

Despite these responses, regulatory and legal consequences followed in multiple jurisdictions. The Italian Autorità Garante della Concorrenza e del Mercato (AGCM) fined Apple €10 million in October 2018 for planned obsolescence. France's Directorate General for Competition, Consumer Affairs and Fraud Control (DGCCRF) fined Apple €25 million in February 2020 for failing to inform French consumers of the throttling. Apple paid a $113 million settlement to 33 US states and the District of Columbia in November 2020. The episode also prompted broader industry discussion about the tradeoff between performance, battery longevity, and thermal management, and about consumers' right to understand when software updates change the performance characteristics of hardware they have purchased.

**Sources:** [About iPhone battery and performance (Apple Support)](https://support.apple.com/en-us/101575), [Apple Addresses Alleged Throttling of iPhones With Degraded Batteries (MacRumors)](https://www.macrumors.com/2017/12/20/apple-addresses-iphone-throttling-degraded-battery/), [FAQ: What to Know About Apple Slowing Down iPhones to Prevent Unexpected Shutdowns (MacRumors)](https://www.macrumors.com/2018/01/03/iphone-slow-downs-vs-shutdowns-faq), [Presentation on iPhone Performance and Battery Age (John Poole, House of Commons of Canada)](https://www.ourcommons.ca/content/Committee/421/INDU/WebDoc/WD9706199/421_INDU_reldoc_PDF/INDU_PooleJohn-e.pdf), [Apple Shares New Pricing for Battery Replacements (MacRumors)](https://www.macrumors.com/2018/09/12/apple-shares-new-battery-replacement-pricing/), [Apple, U.S. states reach $113 million settlement (CNBC)](https://www.cnbc.com/2020/11/18/apple-us-states-reach-113-million-settlement-on-iphone-throttling.html)
