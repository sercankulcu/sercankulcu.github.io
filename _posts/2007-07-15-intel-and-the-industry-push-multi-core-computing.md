---
title: Intel and the Industry Push Multi-Core Computing
excerpt: "Why the clock-speed race ended and Intel moved from Core 2 Duo to quad-core in 2007, and the software challenge of Amdahl's Law and threads."
date: 2007-07-15
permalink: /posts/2007/07/intel-and-the-industry-push-multi-core-computing/
tags:
  - hardware
  - computing
  - history
---

A year ago, on 27 July 2006, Intel launched the Core 2 Duo. Today a dual-core processor is simply what you get in a new desktop or laptop, and quad-core chips are already on sale. It is a good moment to look at how quickly the industry changed direction, and at the part of the problem that has not been solved yet: the software.

## The end of the clock-speed race

For about twenty years, PC progress was measured in megahertz and then gigahertz. That race stopped with the Pentium 4. The Prescott version, built on a 90 nm process, reached 3.8 GHz in 2004, and the fastest models were rated at more than 100 watts. Intel then cancelled its plans for a 4 GHz Pentium 4. Higher clocks meant more heat than a normal desktop cooler could remove, and more power than anyone wanted to pay for.

If you cannot make one core much faster, the remaining option is to put more cores on the chip. Transistor budgets keep growing with each process generation, so the extra transistors now go into a second core, and soon a third and fourth, instead of a longer pipeline.

## Who did what

AMD did it better at first. The Athlon 64 X2 arrived in 2005, days after Intel's Pentium D, and was the better dual-core design for most of that year and the next. The Pentium D chips were, in effect, two Pentium 4 cores side by side, with the same heat problems.

Core 2 changed that. The Conroe design, built at 65 nm, went back to a shorter and more efficient pipeline, and it took the performance lead back from AMD. In January 2007 Intel added the Core 2 Quad Q6600, with four cores at 2.4 GHz for $851. Kentsfield, as the design is called, is really two dual-core dies in one package, but for software it looks like four processors. Its price has already fallen to $530, and quad-core is slowly moving from workstations into enthusiast desktops. AMD's own quad-core chips are still on the way.

## The software problem

Here is the hard part. A program written as a single thread does not get faster on a second core. It uses one core and leaves the others idle.

The operating system helps a little. Windows Vista and Linux 2.6 already schedule threads across all available cores, so a virus scan, an indexing service or a download can run on one core while your main application uses another. The machine feels smoother, but that single application is not faster.

To use several cores, a program must be split into parts that can run at the same time. And Amdahl's Law sets the limit: if 25% of a program's work is serial, even an infinite number of cores cannot make it more than four times faster. With four cores the realistic gain is much smaller.

Some workloads split naturally. Video encoding, 3D rendering, compiling many files and scientific simulations already scale well. Interactive desktop programs are much harder. Their work is often a chain of steps, each waiting for the one before, and splitting them means locks, shared data and race conditions, which are some of the hardest bugs to find.

Tools are improving. Java 5 added the java.util.concurrent package in 2004, with thread pools, concurrent collections and atomic variables that are much safer than raw threads and locks. OpenMP lets C, C++ and Fortran programmers parallelise loops with a few annotations. Intel's Threading Building Blocks library provides parallel algorithms for C++. The [Operating Systems course](/teaching/operating-systems/?lang=en) covers threads, Amdahl's Law and multicore scheduling.

## My view

I think the hardware side of this transition was the easy part. Adding cores is mostly a question of transistors and power, and the chip makers have the factories. Writing correct parallel programs is a question of people, and most programmers, myself included, learned to think in one sequence of steps. The free performance increase that every program got from a faster clock is over. From now on, software gets faster only if someone makes it parallel.

## Afterwards

Later in July 2007 Intel launched the Core 2 Extreme QX6850 at 3.0 GHz for $999, and the Q6600's price fell to $266, which made quad-core affordable for many enthusiasts and developers. AMD's Phenom quad-core shipped in November 2007, the same month Intel's 45 nm Penryn chips appeared. Six-core processors followed: the Xeon 7400 "Dunnington" for servers in 2008 and the Core i7-980X for desktops in March 2010. Microsoft added the Task Parallel Library to .NET 4.0 in 2010.

**Sources:** [Intel refreshes Core 2 lineup, lowers prices (bit-tech, 16 July 2007)](https://bit-tech.net/news/tech/intel_refreshes_core_2_price_cuts/1/), [Intel price cuts (The Register, 24 July 2007)](https://www.theregister.com/off-prem/2007/07/24/intel-cuts-desktop-prices-by-up-to-50/1523441)
