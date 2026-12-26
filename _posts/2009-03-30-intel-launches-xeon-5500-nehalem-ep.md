---
title: Intel Launches Xeon 5500 Nehalem-EP
excerpt: "Intel's Xeon 5500 (Nehalem-EP), March 2009: the memory controller moves on-die, QPI replaces the front-side bus, and Hyper-Threading returns."
date: 2009-03-30
permalink: /posts/2009/03/intel-launches-xeon-5500-nehalem-ep/
tags:
  - technology
  - computing-history
  - history
---

Intel launched the Xeon 5500 series, code-named Nehalem-EP, today, March 30, 2009. More than 70 system makers, among them HP and Dell, are announcing over 230 servers and workstations based on it. Apple was early: its new Mac Pro, announced on March 3, already uses the same processors. Intel claims "more than double" the performance of the previous Xeon 5400 series, and for once the reason is in the architecture, not just the clock speed.

## The line-up

The chips are built on Intel's 45 nm high-k metal gate process and are designed for servers with two sockets, which is what "EP" stands for. In 1,000-unit quantities, prices start at $188 for the Xeon E5502, a dual-core part at 1.86 GHz. The popular quad-core Xeon X5570 runs at 2.93 GHz with 8 MB of shared L3 cache and costs $1,386. Each socket has three DDR3 memory channels, at up to 1333 MHz.

## Goodbye to the front-side bus

Until now, Intel server processors talked to the rest of the system through a front-side bus. Memory hung off a separate chip, the northbridge or memory controller hub, and every memory request from every core had to cross the bus to that one chip. With two sockets and eight cores, this path became a bottleneck: adding cores added demand, but not bandwidth. AMD avoided this years ago with the Opteron, which put the memory controller on the processor.

Nehalem does the same. Each processor has its own integrated memory controller and its own three channels of DDR3, giving about 32 GB/s of bandwidth per socket. Intel says the platform has three times the memory bandwidth of its previous server processors. The front-side bus is replaced by QuickPath Interconnect (QPI), a point-to-point link running at up to 6.4 GT/s, which connects the two processors to each other and to the I/O hub.

The change has a side effect that programmers should know about. In a two-socket Nehalem server, each processor has local memory, which is fast, and remote memory attached to the other socket, which it reaches through QPI and which is slower. The machine becomes NUMA (non-uniform memory access). Operating systems and databases that place threads near their data will benefit; software that ignores memory placement may not see the full gain.

## Hyper-Threading and Turbo Boost

Hyper-Threading, Intel's simultaneous multithreading, first appeared in Xeon and Pentium 4 processors in 2002 and was dropped in the Core 2 generation. It returns with Nehalem. Each physical core appears as two logical processors, so a two-socket X5570 server shows 16 hardware threads to the operating system. When one thread waits for memory, the other can use the core's execution units. For servers running many independent requests, this often gives a useful throughput gain.

Turbo Boost is new. When some cores are idle or the chip is below its power and temperature limits, the processor raises the clock speed of the active cores above the base frequency, while staying within its rated thermal design power. Intel says server parts can reach up to 3.33 GHz this way. Power management also improved at the other end: Intel claims an idle power of only 10 watts per processor and about half the system idle power of the previous generation.

## My view

I think this is the most important change in Intel's server processors since the move to multiple cores. The front-side bus was an old design that held back every new generation, and removing it fixes the problem at its root. It is also a quiet admission that AMD's choice in 2003 was right. For data centres the timing is difficult, since budgets are tight in the current recession, but many companies running older servers can now replace several machines with one and save on power. The NUMA design means that software engineers will have to think a little more about where their data lives.

The [Microprocessors course](/teaching/microprocessors/?lang=en) on this site covers processor architecture from the ground up.

**Sources:** [Intel Xeon Processor 5500 series launch press release (Intel)](https://intel.com/pressroom/archive/releases/2009/20090330corp_sm.htm), [Intel startet Nehalem-basierte Xeon-5500-Serie (ComputerBase)](https://www.computerbase.de/news/prozessoren/intel-startet-nehalem-basierte-xeon-5500-serie.24531/), [Apple Introduces New Mac Pro (Apple press release, March 3, 2009)](https://www.apple.com/newsroom/2009/03/03Apple-Introduces-New-Mac-Pro/)
