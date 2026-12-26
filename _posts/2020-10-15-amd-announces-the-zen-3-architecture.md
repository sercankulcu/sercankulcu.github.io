---
title: AMD Announces the Zen 3 Architecture
excerpt: "AMD's Zen 3 and Ryzen 5000: the unified 8-core CCX and 32 MB L3 cache, a 19% IPC gain, and how AMD took the single-thread crown from Intel."
date: 2020-10-15
permalink: /posts/2020/10/amd-announces-the-zen-3-architecture/
tags:
  - hardware
  - computing
  - history
---

On October 8, 2020, Lisa Su presented Zen 3 and the first processors built on it, the Ryzen 5000 desktop family. They go on sale on November 5, so for now all we have are AMD's own numbers. Those numbers are bold enough to deserve a careful look, because for the first time in about fifteen years AMD is claiming to be faster than Intel in the one area Intel has always defended: games and single-thread work.

## The four chips

| Model | Cores / threads | Max boost | TDP | Price |
|---|---|---|---|---|
| Ryzen 9 5950X | 16 / 32 | 4.9 GHz | 105 W | $799 |
| Ryzen 9 5900X | 12 / 24 | 4.8 GHz | 105 W | $549 |
| Ryzen 7 5800X | 8 / 16 | 4.7 GHz | 105 W | $449 |
| Ryzen 5 5600X | 6 / 12 | 4.6 GHz | 65 W | $299 |

Each model costs about $50 more than the Zen 2 chip it replaces, and only the 5600X comes with a cooler in the box. AMD is clearly confident enough to stop competing on price alone.

## What changed: one CCX instead of two

The main change is in how the cores are grouped. Zen 2 split the eight cores of each chiplet (CCD) into two core complexes (CCX) of four cores, each with its own 16 MB slice of L3 cache. If a thread on one CCX needed data that sat in the other CCX's cache, the request had to go out through the Infinity Fabric and back, which added a lot of latency.

Zen 3 puts all eight cores of a chiplet into one CCX that shares a single 32 MB L3 cache. Any core can now reach the whole cache directly. For a six- or eight-core chip, this means one core can use all the L3 on the die instead of half of it.

This matters most in games. A game engine runs several threads for logic, physics, audio and rendering, and they constantly touch the same shared data. In that kind of workload, the CCX boundary was a bigger problem than clock speed. The manufacturing process has not changed either: Zen 3 is still made on TSMC's 7 nm node, like Zen 2. Whatever gain there is comes from design, not from a smaller transistor.

## The 19% IPC claim

AMD says Zen 3 executes 19% more instructions per clock than Zen 2, on average across a set of workloads. According to the company, the gain comes from many places rather than one: a wider out-of-order engine with a larger scheduler and reorder buffer, better branch prediction, faster loads and stores, and a reworked floating-point unit.

Together with slightly higher clocks, AMD claims an average 26% improvement in 1080p gaming for the 12-core 5900X over its Zen 2 predecessor. Against Intel's Core i9-10900K, AMD's slides showed the 5900X tied or ahead by single-digit percentages in most games. These are vendor benchmarks, chosen by the vendor, and independent reviews in November will tell us how much of this survives.

## Platform

The chips use the same AM4 socket. X570 and B550 motherboards will support them with a BIOS update. After complaints earlier this year, AMD also agreed in May to release beta BIOS updates for the older B450 and X470 boards. For people who bought a Ryzen system with one of those boards in 2018, a CPU upgrade without a new motherboard is a rare thing in the PC world, and AMD deserves credit for it, even if the road there was messy.

## Why this is a turning point

AMD's comeback has happened in steps. Zen and Zen+ (2017–2018) offered good multi-threaded performance at lower prices than Intel. Zen 2 (2019) caught up in most productivity work, helped by TSMC's 7 nm process while Intel was still on 14 nm. Gaming was the last category where Intel's high-frequency cores held a clear lead. If the November reviews confirm AMD's figures, Zen 3 closes that last gap.

My view: the CCX change is the most interesting part, because it shows how much performance can be hidden in the cache hierarchy rather than in the cores themselves. It is a good example of a design where latency, not raw width, was the real limit. The [Microprocessors course](/teaching/microprocessors/?lang=en) covers caches, pipelines and branch prediction in more detail.

## Afterwards

In reviews after the launch, the Ryzen 7 5800X scored 625 points in Cinebench R20 single-thread in Notebookcheck's review, ahead of Intel's Core i9-10900K (532), at a price of $449 versus about $530 for the 10900K at the time. It was the first time AMD held the single-thread performance crown since the Athlon 64 era of the mid-2000s. Intel's response was Rocket Lake (11th gen Core, March 2021), whose Cypress Cove cores were the 10 nm Sunny Cove design moved back to the 14 nm process. It claimed up to 19% higher IPC than Comet Lake but cut the maximum core count from 10 to 8.

**Sources:** [AMD Launches AMD Ryzen 5000 Series Desktop Processors (AMD)](https://ir.amd.com/news-events/press-releases/detail/972/amd-launches-amd-ryzen-5000-series-desktop-processors-the), [AMD Makes Zen 3 Official (Tom's Hardware)](https://www.tomshardware.com/news/amd-zen-3-ryzen-5000-announcement-19-percent-ipc-1080p-gaming-lead), [AMD Ryzen 9 5900X and Ryzen 7 5800X in Review (Notebookcheck)](https://www.notebookcheck.net/AMD-Ryzen-9-5900X-and-AMD-Ryzen-7-5800X-in-Review-AMD-dethrones-Intel-as-Fastest-Gaming-CPU.501583.0.html)
