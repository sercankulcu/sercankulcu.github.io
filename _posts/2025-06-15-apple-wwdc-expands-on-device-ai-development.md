---
title: Apple WWDC Expands On-Device AI Development
excerpt: "Apple's Foundation Models framework at WWDC 2025: guided generation, tool calling and adapters for developers, and what a small free model changes."
date: 2025-06-15
permalink: /posts/2025/06/apple-wwdc-expands-on-device-ai-development/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Apple's WWDC 2025 (June 9–13, Cupertino) introduced iOS 26, iPadOS 26 and macOS Tahoe 26, a new year-based naming scheme, and the Liquid Glass design that dominated the headlines. The quieter announcement, and to me the more important one, was the Foundation Models framework, which opens the on-device model behind Apple Intelligence to third-party apps.

## The context

Apple came to this WWDC under pressure. Apple Intelligence arrived in stages from October 2024 and was widely seen as behind the competition. In March, Apple admitted that the more personal version of Siri it had shown a year earlier would take longer than planned, and at this keynote it said only that more would come in the coming year. So the company had little to show in assistants and chose to talk to developers instead.

## What the framework offers

The framework lets an app call Apple's on-device language model, about 3 billion parameters, without shipping its own weights or sending requests to an external API. Apple says it takes as few as three lines of Swift, works offline, and that inference is free of cost. The main features are:

- **Guided generation.** The developer marks a Swift type, and the model's output is constrained to fill that type. Instead of asking for JSON and hoping it parses, you get a typed value back.
- **Tool calling.** The app can give the model functions to call, for example to search the app's own data, and the framework handles the loop.
- **Adapters.** A Python toolkit can train rank-32 adapters, small extra layers that specialise the model for one task. Apple warns that adapters must be retrained for each new version of the base model.

Apple's research post adds some useful detail. The on-device model is compressed to 2 bits per weight, supports 15 languages and can take image input. Apple also says plainly that it is "not designed to be a chatbot for general world knowledge". It is meant for summarising, extracting, classifying and short text generation inside an app, not for answering open questions.

## Where it runs

The model runs locally on devices that support Apple Intelligence: iPhone 15 Pro and later, the iPad mini with A17 Pro, and iPads and Macs with M1 or newer chips. For heavier requests, Apple's own features can use Private Cloud Compute, servers built on Apple silicon and designed so that user data is not stored or visible to Apple. Users can also choose to send some requests to ChatGPT, and nothing goes there without their permission.

Developers also get AI in their tools: Xcode 26 has built-in ChatGPT support and can use API keys from other providers or local models on a Mac.

## What changes for app design

The economics change most. With a cloud API, every request costs money, so an AI feature in a free app with millions of users is a real expense. With Foundation Models, the user's device pays for inference with hardware they already own, so a small developer can add summarisation or smart tagging without a server bill or metering.

The cost is a new kind of uncertainty. A feature may simply not exist on an older iPhone, or when Apple Intelligence is switched off, so every app needs a fallback. And a 3B model is much weaker than the frontier models in the cloud; developers will have to design tasks narrow enough for it to do well.

## My view

I like this approach more than another chatbot announcement. Apple is not competing on model size, which it would lose, but on distribution and privacy, where it has a real advantage. A free, private, offline model on hundreds of millions of devices could make small AI features normal in ordinary apps. Whether developers use it depends on how good the model feels in practice, and we will know more when iOS 26 ships in the autumn.

**Sources:** [Apple supercharges its tools and technologies for developers](https://www.apple.com/newsroom/2025/06/apple-supercharges-its-tools-and-technologies-for-developers/), [Updates to Apple's On-Device and Server Foundation Language Models](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)
