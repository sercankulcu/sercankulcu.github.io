---
title: Google Releases Blink as a New Browser Engine
excerpt: "Google forked WebKit's WebCore into Blink in 2013; the post covers how it diverged from Safari and why browser-engine consolidation worries standards advocates."
date: 2013-04-15
permalink: /posts/2013/04/google-releases-blink-as-a-new-browser-engine/
tags:
  - software
  - programming
  - computing-history
---

On April 3, 2013, Google announced Blink, a fork of WebCore, the rendering part of WebKit. WebKit has powered Chrome since its first release on September 2, 2008. Blink will soon power Chrome on the desktop and Chrome OS, and Google plans to bring it to Android as well.

## Where WebKit came from

WebKit has a long family tree. It started as KHTML, the engine of the KDE project's Konqueror browser. Apple forked KHTML in 2001 and used it to build Safari, which came out in January 2003. Two years later Apple opened the code as WebKit, and it soon became the engine behind most mobile browsers.

Google chose WebKit for Chrome because it was mature, fast and open source. But Chrome was never a typical WebKit browser. It used its own JavaScript engine, V8, instead of WebKit's JavaScriptCore. More importantly, it ran every tab in its own sandboxed process, so a crash or an attack in one page could not take down the whole browser. Apple later built its own multi-process design, called WebKit2, which works differently from Chrome's.

## Why fork now

Google's explanation is simple. Two architectures in one code base made every change harder. Chrome engineers, who by many counts were making more commits to WebKit than Apple's, kept writing glue code to fit Chrome's model into a project shaped around Safari. Apple, in turn, had to live with code it did not need.

With its own fork, Google says it can remove a lot of that weight. In the announcement it said it expected to delete more than 7,000 files, more than 4.5 million lines, right away, along with seven build systems. It also promised a stricter process for new web features: they will be hidden behind settings until they are ready, instead of being shipped with vendor prefixes such as "-webkit-" that developers then depend on.

Opera had already said in February that it would leave its own Presto engine and build on Chromium. On the same day as the Blink news, it confirmed that it would follow Google to Blink. Also on April 3, Mozilla and Samsung announced that they are working together on Servo, an experimental engine written in Mozilla's new Rust language.

## What it means

For web developers, little changes at first. Blink and WebKit begin almost identical, and Chrome and Safari will render the same pages in the same way for some time. Over the years they will drift apart, and testing in both will matter more.

My view: the fork makes sense for Google, but I am not fully comfortable with it. Opera's move removes one independent engine, and Blink now sits in the browser with the fastest-growing share. Competition between engines is what keeps web standards honest. When one engine is used by most people, its bugs and choices start to become the standard. I hope Firefox's Gecko, Safari's WebKit and Internet Explorer's Trident stay strong enough to prevent that.

## Afterwards

Blink's team moved faster than WebKit on new APIs. Service Workers shipped in Chrome 40 (January 2015), Firefox 44 (January 2016) and Safari 11.1 (March 2018), a three-year gap, and Web Bluetooth, WebUSB and Web Serial stayed Blink-only for years. This caused tension in the standards bodies (W3C, WHATWG), because shipping at Chrome's scale could create de facto standards before specifications were finished. In November 2017 Mozilla released Firefox 57, the first result of Project Quantum, which modernised Gecko with Rust components. In December 2018 Microsoft announced that it would drop EdgeHTML, its Trident-derived engine, for Chromium and Blink, and the new Edge was released on January 15, 2020. After that, Blink and its derivatives powered Chrome, Edge, Opera, Vivaldi, Brave, Samsung Internet and many embedded browsers. Gecko and WebKit (which Apple required for all iOS browsers) were the only independent engines left with meaningful market share.

Regulators took notice. The UK Competition and Markets Authority, in its Mobile Ecosystems Market Study (2021–2022), found Apple's rule that all iOS browsers must use WebKit harmful to competition. The EU's Digital Markets Act, with obligations applying from March 2024, required Apple to allow other browser engines on iOS in the EU.

**Sources:** [Blink: A rendering engine for the Chromium project (Chromium Blog)](https://blog.chromium.org/2013/04/blink-rendering-engine-for-chromium.html), [Google forks WebKit and launches Blink (TechCrunch)](https://techcrunch.com/2013/04/03/google-forks-webkit-and-launches-blink-its-own-rendering-engine-that-will-soon-power-chrome-and-chromeos)
