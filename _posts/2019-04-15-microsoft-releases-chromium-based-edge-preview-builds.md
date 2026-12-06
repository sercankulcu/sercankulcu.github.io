---
title: Microsoft Releases Chromium-Based Edge Preview Builds
excerpt: "Microsoft's move from EdgeHTML to Chromium for Edge: why it happened, what it contributed back, and which browser engines stayed independent."
date: 2019-04-15
permalink: /posts/2019/04/microsoft-releases-chromium-based-edge-preview-builds/
tags:
  - software
  - programming
  - computing-history
---

A week ago, on April 8, 2019, Microsoft released the first public builds of the new Microsoft Edge, now built on Chromium. There are two preview channels for Windows 10: Canary, updated every day, and Dev, updated every week. Builds for Windows 7, Windows 8.1 and macOS are planned for later. In daily use the preview behaves like Chrome with a different look, and that is exactly the point.

## Why Microsoft gave up its own engine

The decision was announced on December 6, 2018. It meant leaving EdgeHTML, the rendering engine that had shipped with Windows 10 in 2015. EdgeHTML had been forked from Trident, Internet Explorer's engine, with the old compatibility layers removed. It was fast and standards-friendly, but it never won enough users. By StatCounter's count, Edge had only about 4 percent of the desktop browser market at the end of 2018, while Chrome had around 71 percent.

With such a small share, web developers simply did not test for Edge. Sites showed "works best in Chrome" messages, and when something broke in Edge, users blamed Edge. Microsoft could fix bugs one by one, but it could not change how the web was built. EdgeHTML was also tied to Windows 10 updates, which came only twice a year, while Chrome changed every six weeks. Extensions were another gap: the Chrome Web Store offers a very large catalogue, while Edge's own store had only a small selection. The new preview can install extensions from the Chrome Web Store once you allow stores other than Microsoft's.

## Working upstream

Microsoft is not forking Chrome. It builds on Chromium, the open-source project that Google's Chrome is based on, and it sends its changes back to that project instead of keeping a private copy. In the April 8 post Microsoft said it had already made more than 275 commits to Chromium. Most of them are about Windows: support for Windows UI Automation and high-contrast mode for accessibility, native builds for Windows on ARM laptops, better touch keyboard support and smoother scrolling, PlayReady DRM next to Google's Widevine, and Windows Hello in the Web Authentication API.

This is good for anyone who uses Chrome on Windows too. Accessibility and ARM support written by the people who know Windows best will reach every Chromium-based browser, including Chrome, Opera, Vivaldi and Brave.

## The cost

The obvious worry is the loss of variety. After this change, the major browser engines are Chromium's Blink, Apple's WebKit and Mozilla's Gecko, and Blink is used by far more people than the other two. When one engine dominates, its behaviour, including its bugs, tends to become the real standard. Mozilla said this openly when Microsoft announced the switch. Microsoft's answer is that it will now have a voice inside Chromium instead of standing outside it.

I am somewhat torn. As a user and as someone who builds web pages, I welcome fewer rendering differences and less time spent on browser-specific fixes. As an engineer, I think competing implementations are how standards stay honest; a specification that only one engine implements is not tested very well. For Microsoft, though, the choice looks right. It no longer has to win an engine war it was losing, and it can compete on what users actually notice: privacy controls, Windows integration and enterprise management.

## Afterwards

IE Mode, announced at Microsoft Build in May 2019, let specific intranet URLs render in an embedded Internet Explorer 11 engine (Trident/MSHTML) for compatibility with legacy ActiveX-based applications that organizations hadn't migrated. The combination of modern web rendering for most sites and IE Mode for legacy internal apps became the key enterprise selling point Microsoft used to position Edge as an IE replacement. The Beta channel followed on August 20, 2019. The stable release of Chromium-based Microsoft Edge launched on January 15, 2020 for Windows 7, 8.1, 10, and macOS simultaneously. Microsoft pushed the new Edge to Windows 10 machines via Windows Update in 2020, replacing the original EdgeHTML-based Edge, which was subsequently removed from Windows 10 20H2 onwards as a separately installable app. Edge added differentiating features including Collections, sleeping tabs, vertical tabs, and a built-in coupon finder.

**Sources:** [Microsoft Edge preview channel details (Microsoft Edge Dev blog)](https://blogs.windows.com/msedgedev/2019/04/08/microsoft-edge-preview-channel-details/)
