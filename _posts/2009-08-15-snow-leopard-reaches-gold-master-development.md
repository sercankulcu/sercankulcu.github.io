---
title: Snow Leopard Reaches Gold Master Development
excerpt: "Mac OS X Snow Leopard in 2009 favored refinement over new features: performance, 64-bit support, Grand Central Dispatch and OpenCL for multi-core hardware."
date: 2009-08-15
permalink: /posts/2009/08/snow-leopard-reaches-gold-master-development/
tags:
  - technology
  - computing-history
  - history
---

On August 12, Apple seeded build 10A432 of Mac OS X 10.6 Snow Leopard to developers, and Mac sites report that it carries the "Golden Master" label. Apple has not said so officially, but a GM is normally the build that goes to the duplication plant, so the release promised for September now looks close.

What makes Snow Leopard interesting is how little it tries to impress at first sight. When Apple showed it at WWDC in June, the message was almost the opposite of a normal operating-system launch: no long list of new features, few visible changes, and the work done mostly underneath.

## What Apple actually promised

The concrete claims from the June 8 announcement are modest but specific:

- **Price:** $29 as an upgrade for Leopard users, or $49 for a five-user Family Pack. Tiger users with an Intel Mac need a $169 box set that also includes iLife '09 and iWork '09.
- **Size:** about half the disk footprint of Leopard, freeing up to 6 GB after installation.
- **Intel only:** Snow Leopard runs on Macs with Intel processors and needs at least 1 GB of RAM. PowerPC machines stay on Leopard.
- **64-bit applications:** Finder, Mail, iCal, iChat and Safari are now 64-bit, while 32-bit applications keep working.
- **Exchange:** Mail, Address Book and iCal support Exchange Server 2007 out of the box.
- **QuickTime X:** a rewritten player that can also record, trim and share video.

For most users, the $29 price says more than any feature list. Leopard cost $129. Apple is treating this release as a maintenance update, and it is pricing it that way.

## The two technologies for developers

The parts I find most important are Grand Central Dispatch (GCD) and OpenCL.

GCD answers a problem that every programmer now faces. Clock speeds stopped rising quickly some years ago, and the extra transistors go into more cores instead. A program written as one long sequence of steps does not get faster on a quad-core machine. Writing correct multithreaded code by hand is hard: you create threads, decide how many, protect shared data with locks, and debug race conditions that appear once a week. GCD lets the programmer describe small units of work, called blocks, and put them on queues. The operating system decides how many threads to run, based on the whole machine's load, not only on one program's guess.

OpenCL takes the same idea further. A modern graphics card has hundreds of simple processing units that sit idle when you are not playing a game. OpenCL is a C-based language for running general calculations on that hardware. Apple wrote the first version and gave it to the Khronos Group as an open standard, so it is not tied to Macs.

Neither of these makes a Mac faster on the day you install it. They only pay off when developers rewrite their programs to use them. This is the trade-off of a release like Snow Leopard: the benefit is real, but it arrives slowly.

## Dropping PowerPC

The Intel-only decision is the hardest part of the release. Apple stopped selling PowerPC Macs in 2006, but many of those machines are still in use and still capable. Someone who bought a Power Mac G5 in 2006 is simply left out.

From an engineering point of view, I understand it. Supporting two processor architectures means two sets of compiler settings, two test matrices and code paths that only half the users run. Removing PowerPC code is part of how Apple can claim a smaller system and spend its effort on 64-bit Intel code.

## My view

I like the idea of a release that only fixes and cleans. Most software gets slower with each version because new features are easy to sell and clean-up work is not. Snow Leopard is a test of whether users will pay, even $29, for a system that feels the same but works better. If the GM build behaves as well as the early reports suggest, I think the answer will be yes.

**Sources:** [Apple Unveils Mac OS X Snow Leopard (Apple Newsroom, June 8, 2009)](https://www.apple.com/newsroom/2009/06/08Apple-Unveils-Mac-OS-X-Snow-Leopard/), [Apple Seeds Rumored Golden Master Mac OS X 10.6 (10A432) to Developers (MacRumors)](https://www.macrumors.com/2009/08/12/apple-seeds-rumored-golden-master-mac-os-x-10-6-10a432-to-developers/), [Apple to Ship Mac OS X Snow Leopard on August 28 (Apple Newsroom)](https://www.apple.com/newsroom/2009/08/24Apple-to-Ship-Mac-OS-X-Snow-Leopard-on-August-28/)
