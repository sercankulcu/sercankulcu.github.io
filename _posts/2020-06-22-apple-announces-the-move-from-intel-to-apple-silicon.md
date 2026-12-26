---
title: Apple Announces the Move From Intel to Apple Silicon
excerpt: "Apple's 2020 move from Intel to its own ARM chips: Rosetta 2, Universal 2 binaries, the M1 design, and what one chip family meant for the Mac."
date: 2020-06-22
permalink: /posts/2020/06/apple-announces-the-move-from-intel-to-apple-silicon/
tags:
  - hardware
  - computing
  - history
---

The rumours were right. At today's WWDC keynote, held online on June 22, 2020, Tim Cook announced that the Mac will move from Intel x86-64 processors to chips designed by Apple, based on the ARM architecture. The first Apple silicon Mac is promised by the end of this year, and Apple expects the whole transition to take about two years.

This is the Mac's third change of processor architecture. It moved from Motorola 68k to PowerPC in 1994 and from PowerPC to Intel in 2005–2006. Few companies have done this even once without losing their customers, and Apple is now doing it a third time.

## How Apple plans to keep old software running

Apple's message today was mostly about compatibility, and it repeated the tools it used during the Intel move.

**Universal 2** binaries contain both ARM64 and x86-64 code in one application package. Developers build once, users download one app, and it runs natively on either kind of Mac.

**Rosetta 2** runs existing Intel apps that have not been updated yet. Unlike the original Rosetta of 2006, it translates most code ahead of time, when the app is installed, rather than translating each instruction while the program runs. Apple says it also handles plug-ins and can translate code generated at run time, such as JavaScript engines. How fast the translated apps will be is the big unknown; Apple showed demos but no benchmarks.

Apple also showed **virtualization** running a Linux distribution and Docker, and said that iPhone and iPad apps will run on the new Macs without changes. On the stage, Microsoft Office and Adobe's Lightroom and Photoshop were already running natively.

For developers, Apple offers a Universal App Quick Start Program for $500. It includes a Developer Transition Kit: a Mac mini with the A12Z Bionic chip from the current iPad Pro, 16 GB of memory and a 512 GB SSD, which must be returned at the end of the program. Apple also said it will keep supporting Intel Macs with new versions of macOS "for years to come", and that new Intel Macs are still in development.

## Why do it at all

Apple has designed its own chips for the iPhone since the A4 in 2010, and the recent A-series chips are very fast for their power use. Moving the Mac onto the same family means one architecture for the iPhone, iPad and Mac. Apple can then decide what goes into the chip, not only the CPU and GPU but also the Neural Engine for machine learning, media engines for video encoding, and the Secure Enclave for keys and biometric data. With Intel, Apple took whatever Intel's roadmap offered, and that roadmap has slipped for several years.

## What worries me

The open questions are the ones that matter for people like me who use a Mac for teaching and development. Apple did not mention Boot Camp, so running Windows natively on the new Macs looks unlikely. Docker and virtual machines will run ARM Linux, but many images and tools are still x86-only. Some scientific and engineering software may take years to be ported, or may never be.

Still, I think this is a sensible bet. If the new chips perform the way the iPad Pro already does, the first ARM Macs could be fast, cool and quiet laptops with long battery life. The real test will come at the end of the year, when we can run our own code on them.

## Afterwards

The first Apple silicon Macs were introduced on November 10, 2020, less than five months after the announcement, with the M1 chip in the MacBook Air, the 13-inch MacBook Pro and the Mac mini. In practice Rosetta 2 worked well: many translated Intel apps ran at close to native speed, and some even ran faster than on the Intel Macs they replaced. Apple stopped selling Intel Macs in June 2023, when the Mac Pro moved to the M2 Ultra, about a year after the announced two-year window had ended. The M-series chips showed that ARM designs could match x86 performance in laptops and desktops, and ARM interest grew in Windows PCs (Qualcomm's Snapdragon X Elite in 2024) and in data centres.

**Sources:** [Apple announces Mac transition to Apple silicon (Apple Newsroom)](https://www.apple.com/newsroom/2020/06/apple-announces-mac-transition-to-apple-silicon/), [Apple unleashes M1 (Apple Newsroom)](https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/)
