---
title: Intel Launches the Core 2 Duo
excerpt: "Intel's July 2006 Core 2 Duo launch ended NetBurst: a 14-stage pipeline, shared L2 cache and half the power beat Pentium D and Athlon 64 FX."
date: 2006-07-27
permalink: /posts/2006/07/intel-launches-the-core-2-duo/
tags:
  - hardware
  - computing
  - history
---

Intel launched its Core 2 Duo desktop processors, codenamed Conroe, on July 27, 2006. The range starts with the E6300 at 1.86 GHz for $183 and goes up through the E6400 (2.13 GHz, $224), E6600 (2.4 GHz, $316) and E6700 (2.67 GHz, $530) to the Core 2 Extreme X6800 at 2.93 GHz for $999.

The clock speeds look modest. The fastest Pentium 4 already runs at 3.8 GHz. Yet early reviews agree that these slower-clocked chips are the fastest desktop processors you can buy. That tells you most of what you need to know about the last six years of Intel's design.

## The end of NetBurst

Since the Pentium 4 appeared in November 2000, Intel has followed the NetBurst microarchitecture. The idea was to split work into many small pipeline stages so the chip could reach very high clock speeds. Prescott, introduced in 2004, had 31 stages.

The cost of a long pipeline is easy to explain. Every time the processor guesses a branch wrong, it has to throw away the work in all those stages and start again. So each clock cycle does less useful work, and to make up for it the clock must go higher, which means more power and heat. Prescott chips at 3.6 to 3.8 GHz have power ratings above 100 watts and need big coolers. The planned 4 GHz Pentium 4 was cancelled, and Intel's dual-core Pentium D, two such cores on one package, made the heat problem worse.

## Where Core 2 comes from

Core 2 comes from a different family. Intel's design team in Israel built the Pentium M for laptops in 2003, starting from the P6 design of the Pentium Pro and Pentium III. It ran at lower clocks but did a lot of work per cycle and used little power. The Core microarchitecture continues that line:

- a 14-stage pipeline instead of Prescott's 31
- up to four instructions issued per clock, where the Pentium 4 managed three
- a single 4 MB L2 cache shared by both cores (2 MB on the E6300 and E6400), instead of the Pentium D's two separate caches that can only talk through the front-side bus
- Intel's 65 nm process, which allows more transistors and less leakage than the old 90 nm Prescott

The shared cache deserves a note. When one core needs data that the other core just used, it can find it in the same cache. On the Pentium D, that data has to travel out of one chip and back into the other.

## The benchmark picture

The early reviews are clear. The E6600, a $316 chip with a 65 watt power rating, beats the Pentium D 960 at 3.6 GHz in most application tests, while the Pentium D is rated at 130 watts. Roughly the same performance class for half the power is not a small step.

At the top, the X6800 wins most gaming and application benchmarks against AMD's Athlon 64 FX-62, which also costs about $1,000. AMD has led on performance since the Athlon 64 arrived in September 2003, thanks to its 64-bit extensions, its integrated memory controller and HyperTransport. During the NetBurst years AMD won real market share, especially in servers. That lead is now gone, at least until AMD's next design.

Core is also a common design across all of Intel's segments: the Xeon 5100 server chips (Woodcrest) came out in June, and the mobile Core 2 Duo (Merom) for laptops follows soon after Conroe.

## What it means

For programmers, the lesson is not new but it is now louder: performance comes from doing more per cycle and from using more cores, not from waiting for the clock to rise. Code that keeps data in cache and avoids unpredictable branches benefits most, and multithreaded code finally has a cheap dual-core target on ordinary desktops.

My own view is that this is the most important Intel launch since the Pentium Pro. It is also a reminder that a company can admit a strategic mistake and recover, if it has a good design waiting in another building.

## Afterwards

Within a year, Core 2 had become the reference point for desktop CPUs. AMD's Phenom (codename Agena, 65 nm, November 2007) had a TLB erratum that required a BIOS workaround that reduced performance, which delayed AMD's recovery until the Phenom II (45 nm, January 2009). In January 2008, Intel brought Penryn, the 45 nm shrink of Core, to mainstream desktops with the Core 2 Duo E8000 and Core 2 Quad Q9000 series, adding SSE4.1, higher clocks (3.0 GHz for the E8400) and a 6 MB L2 cache on higher models. In November 2008, Nehalem (the first Core i7) became Core 2's true successor. It moved the memory controller on-die, as AMD's Athlon 64 had done in 2003, and brought back Hyper-Threading. The Core 2 generation established that work per clock and power efficiency, not clock speed alone, were the main axes of CPU competition, and the industry kept moving toward more cores.

**Sources:** [Intel Unveils World's Best Processor](https://www.intel.com/pressroom/archive/releases/2006/20060727comp.htm)
