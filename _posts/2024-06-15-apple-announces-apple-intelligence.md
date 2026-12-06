---
title: Apple Announces Apple Intelligence
excerpt: "Apple Intelligence at WWDC 2024: its features, the three-tier design of on-device model, Private Cloud Compute and ChatGPT, and its hardware and EU limits."
date: 2024-06-15
permalink: /posts/2024/06/apple-announces-apple-intelligence/
tags:
  - hardware
  - computing
  - history
---

For a year and a half, the question about Apple and generative AI was simply "where is it?". Microsoft had Copilot, Google had Gemini, and Apple had said very little. At WWDC on June 10, 2024, Apple gave its answer, and it chose a name that lets it avoid the phrase "artificial intelligence": Apple Intelligence.

Now that the keynote has had a few days to settle, here is what was announced and what I think of it.

## The features

Apple Intelligence is a set of features built into iOS 18, iPadOS 18 and macOS Sequoia, not a separate chatbot app.

- **Writing Tools** rewrite, proofread and summarize text in almost any app where you can type.
- **Image Playground** generates images from a description in three styles (animation, illustration and sketch), and **Genmoji** creates custom emoji.
- **Notification summaries** and priority messages use a language model to decide what you should see first.
- **Siri** gets a new design, better understanding when you stumble over words, the option to type instead of speak, and, Apple says, awareness of your personal context and of what is on screen, so it can act inside apps.

Apple was open that not all of this will arrive at once. The first features come in beta this autumn, in US English only, and other languages and some Siri abilities are planned over the next year.

## Three places a request can go

The most interesting part is not the features but where the computation happens.

First, an **on-device model** of about 3 billion parameters, described in Apple's machine learning blog, handles most requests. It is small enough to run on the Neural Engine, and Apple uses small task-specific adapters on top of it for jobs like summarizing or proofreading.

Second, when a request needs a larger model, it goes to **Private Cloud Compute**: Apple's own servers built on Apple silicon. Apple says these servers process the request and do not keep the data, that Apple staff have no privileged access to it, and, unusually, that the software images running on them will be published so that independent security researchers can check these claims. The device is supposed to send data only to servers whose software has been publicly logged. Apple decides automatically when to use the cloud; there is no switch for each request.

Third, there is **ChatGPT**. Siri and Writing Tools can pass a request to OpenAI's GPT-4o, free and without an account. Here Apple does ask: before any question, document or photo is sent to ChatGPT, the user has to agree. Apple said other models may be added later.

The three tiers are a sensible engineering answer to a real problem. A phone cannot run a frontier model, but sending everything to a cloud undermines the privacy message Apple has built its marketing on. Apple's solution keeps the cloud, but tries to make it verifiable rather than just trusted.

## The hardware line

Apple Intelligence needs an iPhone 15 Pro or 15 Pro Max, or an iPad or Mac with an M1 chip or later. The standard iPhone 15, launched only nine months ago, is excluded. Speaking on John Gruber's The Talk Show during WWDC week, Apple's executives said the limit was not a sales trick: John Giannandrea pointed to the larger Neural Engine in the A17 Pro, and Craig Federighi said RAM was "one of the pieces". The 15 Pro has 8 GB of RAM while the iPhone 15 has 6 GB, and a 3-billion-parameter model needs that memory. Whatever the exact reason, it means most iPhones in use today will not get these features, and it gives people a reason to buy a new phone this autumn.

## My view

Apple is late, and the features themselves are mostly things competitors already offer. What I find worth attention is Private Cloud Compute. If the published images and the logging really work as described, it would be a new standard for how cloud AI handles personal data, and I hope others are pushed to match it. The ChatGPT deal, by contrast, looks like a stopgap: Apple admitting that, for now, it does not have a model of its own at that level.

## Afterwards

Apple Intelligence launched in beta with iOS 18.1 in October 2024, initially for US English only, and the iPhone 16 models released that autumn supported it as well. In the EU, Apple delayed the features on iPhone and iPad because of the Digital Markets Act, saying its interoperability requirements could force it to compromise user privacy and data security. They arrived there in April 2025.

**Sources:** [Introducing Apple Intelligence for iPhone, iPad, and Mac (Apple Newsroom)](https://www.apple.com/newsroom/2024/06/introducing-apple-intelligence-for-iphone-ipad-and-mac/), [MacRumors on the iPhone 15 Pro requirement](https://www.macrumors.com/2024/06/19/apple-iphone-15-pro-requirement-apple-intelligence), [Introducing Apple's On-Device and Server Foundation Models (Apple Machine Learning Research)](https://machinelearning.apple.com/research/introducing-apple-foundation-models), [Private Cloud Compute (Apple Security Research)](https://security.apple.com/blog/private-cloud-compute/)
