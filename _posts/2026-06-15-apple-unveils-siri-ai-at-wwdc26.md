---
title: Apple Unveils Siri AI at WWDC26
excerpt: "Apple's redesigned Siri at WWDC26: multi-turn context, on-device and private cloud models, and what changes for iOS 27 users and developers."
date: 2026-06-15
permalink: /posts/2026/06/apple-unveils-siri-ai-at-wwdc26/
tags:
  - hardware
  - computing
  - history
---

Apple previewed a redesigned Siri, now called Siri AI, at WWDC26 on June 8, 2026, together with iOS 27, iPadOS 27, macOS 27, watchOS 27, visionOS 27 and tvOS 27. For Apple, this keynote was less about new features than about closing a gap. Siri was the first mainstream voice assistant in 2011, and for the last few years it has been the one people joke about.

## How we got here

Apple announced Apple Intelligence with iOS 18 in June 2024. It promised a more personal Siri that would understand your own data, see what is on your screen and act inside apps. Those Siri features did not arrive with iOS 18. In March 2025 Apple admitted they would take longer than planned.

Then, in January 2026, Apple and Google published a joint statement: the next generation of Apple Foundation Models would be based on Google's Gemini models and cloud technology, under a multi-year agreement. Apple said Apple Intelligence would still run on its own devices and on Private Cloud Compute. For a company that prefers to build everything itself, this was a remarkable admission. At WWDC, Apple confirmed that it had worked with Google and the Gemini family to develop the new models behind Siri AI.

## What Siri AI does

According to Apple, the new Siri can:

- search your messages, emails, photos and other content using personal context,
- answer questions about what is on your screen,
- complete tasks across apps through systemwide app actions,
- look up current information on the web and write an answer,
- and keep a conversation going over several turns, instead of treating every request as new.

There is also a dedicated Siri app where you can return to past conversations or start new ones, with history synced privately through iCloud.

## The privacy architecture

The basic design from 2024 stays. Simple requests run on the device's Neural Engine. Larger ones go to **Private Cloud Compute**: servers that process a request without keeping the data, and whose software images are published so outside researchers can check what is running. Until now these were all Apple's own machines, built on Apple silicon. For the most demanding tasks, Apple is now extending the system to Google Cloud servers with NVIDIA GPUs. Users do not choose the path; the system decides. Craig Federighi summed up Apple's position with the line "privacy in AI is non-negotiable".

With Gemini-based models now in the stack, this architecture carries more weight than before. Apple's argument is that it does not matter who trained the model or who owns the server, as long as Apple controls the software on it and nobody, Google included, can see the data. That is a reasonable argument, but it depends entirely on the verification promises being kept.

## Availability

Developers can test Siri AI now on iOS 27, iPadOS 27, macOS 27 and visionOS 27, with watchOS in a later beta. A public beta follows next month, and the free OS updates arrive in the autumn. But Siri AI itself will launch as a **beta, later this year, in English only**, with more languages to follow. In the EU it will first be available only on Mac and Vision Pro, and it is not available in China for now.

It needs an iPhone 15 Pro, any iPhone 16 or later, an iPad or Mac with M1 or later, an iPad mini with A17 Pro, a MacBook Neo, or Apple Vision Pro. Owners of older iPhones get iOS 27 but not the new Siri.

## My view

The demos were good, and the feature list is finally close to what Apple promised two years ago. But I notice the word "beta" in a feature that Apple will advertise all autumn, and the English-only start leaves most of the world, including Turkish users, waiting again. I also think the Gemini partnership is the real news of this WWDC. It shows that even Apple, with all its money and its own chips, decided it could not build a competitive large model in time. Integration, privacy and hardware are still Apple's strengths. The model itself, for now, comes from someone else.

**Sources:** [Apple unveils next generation of Apple Intelligence, Siri AI, and more (Apple Newsroom)](https://www.apple.com/newsroom/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/), [WWDC 2026: everything announced on Siri AI, OS 27, Apple Intelligence and more (TechCrunch)](https://techcrunch.com/2026/06/09/wwdc-2026-everything-announced-on-siri-ai-os-27-apple-intelligence-and-more/), [Joint statement from Google and Apple (Google)](https://blog.google/company-news/inside-google/company-announcements/joint-statement-google-apple/), [Expanding Private Cloud Compute (Apple Security Research)](https://security.apple.com/blog/expanding-pcc/)
