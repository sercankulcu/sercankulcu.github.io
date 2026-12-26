---
title: Intel Introduces the Sandy Bridge Architecture
excerpt: "A look at Intel's Sandy Bridge architecture: tighter integration, integrated graphics, better Turbo Boost, and why these CPUs aged so well."
date: 2011-01-15
permalink: /posts/2011/01/intel-introduces-the-sandy-bridge-architecture/
tags:
  - hardware
  - computing
  - history
---

At CES this month, Intel launched its "2nd Generation Core" processors, known by the code name Sandy Bridge. Quad-core desktop systems went on sale on January 9, and dual-core versions are due in February. The first reviews are out, and they are unusually positive for what is, on paper, the same 32 nm process Intel already used last year.

The interesting part is that most of the gains come from design, not from a smaller transistor. Intel calls this a "tock": a new microarchitecture on an existing process.

## One die instead of two

The previous Core i3 and i5 chips with graphics, the Clarkdale family, were really two chips in one package: a 32 nm CPU die and a separate 45 nm die with the graphics and memory controller. Sandy Bridge puts the CPU cores, the graphics unit, the memory controller and the last-level cache on a single piece of silicon.

To connect all of these, Intel uses a ring bus. Each core, the graphics unit and the "system agent" (memory and I/O) sit on a ring, and the shared L3 cache is split into slices along it. Data travels around the ring to whichever unit needs it. The practical result is lower latency to the cache and memory, and a graphics unit that can share the L3 cache with the CPU instead of always going out to main memory.

## The new features

Three additions stand out to me:

- **AVX (Advanced Vector Extensions):** SIMD registers grow from 128 to 256 bits, so one instruction can work on eight single-precision numbers at once instead of four. This matters for scientific code, image processing and audio, but only when compilers and libraries are updated to use it. Old programs will not see a difference.
- **Turbo Boost 2.0:** the chip can run above its rated power for short periods, as long as it stays within its temperature limit. A cold processor can sprint for several seconds before settling down. For interactive use, where most work comes in short bursts, this is exactly the right trade-off.
- **Quick Sync Video:** a fixed-function block for video encoding and decoding. Early reviews show it converting video much faster than software encoders running on the CPU cores, at a fraction of the power.

The integrated graphics, Intel HD Graphics 2000 and 3000, are also much better than before. They will not satisfy a serious gamer, but for a normal laptop they remove much of the reason to add a separate graphics chip.

## The costs

Sandy Bridge needs a new socket, LGA 1155, and new motherboards with 6-series chipsets. People who bought an LGA 1156 board for a Core i5 last year cannot simply drop in a new chip. Intel has also limited overclocking: only the "K" models, such as the Core i5-2500K ($216) and Core i7-2600K ($317), have an unlocked multiplier. For enthusiasts, the choice of chip now decides whether overclocking is possible at all.

## Where AMD stands

AMD's current desktop chips, the Phenom II line, already trailed Intel's previous generation in most benchmarks. Sandy Bridge makes the gap wider. AMD's first Fusion chips, which also combine CPU and graphics, appeared this month too, but they are small ones for netbooks and cheap laptops. The real answers, the Bulldozer architecture and the larger Fusion chips, are expected later this year. Until then, Intel is competing mostly with its own older products.

## My view

Often a new processor generation means only a few percent here and there. Sandy Bridge looks like a bigger step for ordinary users: faster in everyday tasks, more efficient, and with graphics good enough for most people. I am most curious about AVX, because it will show how quickly software actually adopts new instructions. That is usually where the real speed-up goes missing.

## Afterwards

Many Sandy Bridge desktops and laptops stayed useful for years, especially with more memory and an SSD, and the generation built a strong reputation among enthusiasts. Intel kept a clear performance lead over AMD in many consumer segments for several years.

**Sources:** [Intel Introduces New Processor Family (Digital Engineering 24/7)](https://www.digitalengineering247.com/article/intel-introduces-new-processor-family), [Intel 2nd-Gen Core Processors Get Official With WiDi 2.0 (SlashGear)](https://www.slashgear.com/intel-2nd-gen-core-processors-get-official-with-widi-2-0-15122461), [Intel's Second-Gen Core CPUs: The Sandy Bridge Review (Tom's Hardware)](https://www.tomshardware.com/reviews/sandy-bridge-core-i7-2600k-core-i5-2500k,2833.html), [AMD Fusion APU Era Begins (AMD, January 4, 2011)](https://ir.amd.com/news-events/press-releases/detail/168/amd-fusion-apu-era-begins)
