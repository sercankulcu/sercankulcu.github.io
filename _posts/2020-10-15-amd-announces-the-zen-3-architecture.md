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

AMD announced Zen 3 on October 8, 2020 with the Ryzen 5000 desktop processor family, going on sale November 5, 2020: Ryzen 9 5950X (16 cores/32 threads, $799), Ryzen 9 5900X (12c/24t, $549), Ryzen 7 5800X (8c/16t, $449), and Ryzen 5 5600X (6c/12t, $299). The foundational architectural change was the redesign of the Core Complex (CCX): Zen 2 divided its cores into two 4-core CCXes each with their own 16 MB L3 cache, so a thread on one CCX accessing data cached on the other CCX paid extra cross-CCX latency. Zen 3 merged all 8 cores of a CCD (Core Chiplet Die) into one unified CCX sharing a single 32 MB L3 cache, reducing cross-core L3 latency. The impact was largest in gaming workloads where the game engine, physics, audio, and rendering threads frequently accessed shared game state: Ryzen 5000 regularly outperformed the competing Ryzen 3000 by 15–20% in gaming despite using the same TSMC 7nm manufacturing process, demonstrating that the architectural bottleneck had been the CCX boundary latency rather than clock speed or manufacturing node.

The IPC (instructions per clock) improvement measured 19% on average versus Zen 2 — achieved through a wider out-of-order execution window (increased instruction scheduler size, larger reorder buffer), improved branch prediction (fewer branch mispredictions), and a redesigned floating-point pipeline. Maximum single-core boost clocks reached 4.9 GHz on the top Ryzen 9 5950X (versus 4.7 GHz on Ryzen 3000). Socket AM4 compatibility was maintained with BIOS updates to existing 500-series motherboards (X570, B550), though some 400-series boards also received community-supported compatibility.

AMD's turnaround was complete by the Zen 3 generation: Zen/Zen+ (2017–2018) had offered competitive multi-threaded performance at lower price than Intel; Zen 2 (2019) achieved competitive single-thread performance in productivity workloads while Intel's 10th gen remained on the mature 14nm process; Zen 3 finally closed the gap in gaming, the last major benchmark category where Intel's higher-frequency cores had maintained an advantage. The [Microprocessors course](/teaching/microprocessors/?lang=en) covers caches, pipelines and branch prediction in more detail.

## Afterwards

In reviews after the launch, the Ryzen 7 5800X scored 625 points in Cinebench R20 single-thread in Notebookcheck's review, surpassing Intel's Core i9-10900K (532) at a price of $449 versus Intel's ~$530 for the 10900K. It was the first time AMD claimed the single-thread performance crown since the Athlon 64 era of the mid-2000s. Intel's response came with Rocket Lake (11th gen Core, March 2021), which used the new Cypress Cove core on a backported 14nm process from Ice Lake's 10nm, gaining ~15–19% IPC vs Comet Lake at the cost of reduced core counts (max 8 cores vs 10 in 10th gen). The Ryzen 5600X remained the best gaming CPU in most benchmarks through mid-2021 at its $299 price point.

**Sources:** [AMD Launches AMD Ryzen 5000 Series Desktop Processors (AMD)](https://ir.amd.com/news-events/press-releases/detail/972/amd-launches-amd-ryzen-5000-series-desktop-processors-the), [AMD Ryzen 9 5900X and Ryzen 7 5800X in Review (Notebookcheck)](https://www.notebookcheck.net/AMD-Ryzen-9-5900X-and-AMD-Ryzen-7-5800X-in-Review-AMD-dethrones-Intel-as-Fastest-Gaming-CPU.501583.0.html)
