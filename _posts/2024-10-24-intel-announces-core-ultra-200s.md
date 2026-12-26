---
title: Intel Announces Core Ultra 200S
excerpt: "Intel's Core Ultra 200S (Arrow Lake) dropped HyperThreading, used a tiled design with TSMC and added an NPU; see how reviews judged it against Raptor Lake."
date: 2024-10-24
permalink: /posts/2024/10/intel-announces-core-ultra-200s/
tags:
  - hardware
  - computing
  - history
---

Intel's new desktop processors, the Core Ultra 200S series (code name Arrow Lake), go on sale today, October 24, 2024, two weeks after their announcement. They need a new socket, LGA1851, and new Z890 motherboards. The first independent reviews are out, and the reaction is mixed in a way that tells us a lot about where Intel is right now.

The timing is difficult. Intel has spent most of this year dealing with crashes on high-end 13th- and 14th-gen Core processors, which it traced to the chips requesting too much voltage and has been fixing with a series of microcode updates. Many buyers want to know whether the new generation leaves those problems behind. At the same time, AMD's Ryzen 9000 series has been on sale since August.

## What is new

The flagship Core Ultra 9 285K, at $589, has 24 cores: 8 Lion Cove performance cores and 16 Skymont efficiency cores. It boosts to 5.7 GHz, with a base power of 125 W and a maximum turbo power of 250 W. Below it are the Core Ultra 7 265K at $394 and the Core Ultra 5 245K at $309, plus cheaper "KF" versions without integrated graphics.

The biggest design change is that **HyperThreading is gone**. Intel brought two threads per core to the desktop in 2002, and its fastest chips have had them for most of the years since. Lion Cove drops simultaneous multithreading, so the 285K runs 24 threads, against 32 on the Core i9-14900K. Intel's reasoning is that SMT costs power and chip area, and that with 16 efficient E-cores available for background and parallel work, it is better to make each P-core simpler and more efficient. Intel claims about 9% higher IPC for Lion Cove and much larger gains for the new Skymont E-cores.

The second change is **how the chip is made**. Arrow Lake is not one piece of silicon but several tiles stacked on a base with Intel's Foveros packaging, as in the Meteor Lake laptop chips of December 2023. Most of the tiles are made by TSMC, not Intel: the compute tile on TSMC N3B, the graphics tile on N5P, and the SoC and I/O tiles on N6. For a company that built its identity on owning its factories, that is a remarkable admission of where the best process technology is today.

Other changes:

- An **integrated GPU** with four Xe cores and hardware ray tracing, much stronger than the UHD Graphics 770 of the last three generations.
- An **NPU** rated at 13 TOPS, Intel's first in a desktop chip. That is well below the 40 TOPS Microsoft requires for Copilot+ PCs, so it is useful mainly for lighter tasks such as webcam effects.
- Official memory support rises from DDR5-5600 to DDR5-6400, with support for the new CUDIMM modules.
- More PCIe 5.0 lanes from the CPU (16 for graphics plus 4 for an SSD) and integrated Thunderbolt 4.

## What the reviews found

Tom's Hardware summed it up in its headline: big gains in productivity and power efficiency, but not in gaming. In single-threaded and many multi-threaded tests, the 285K is at or near the top of the charts, and it does this while using far less power than the 14900K. That alone is a big improvement for anyone who has fought to cool a Raptor Lake chip.

Gaming is the weak point. In many games the 285K is slower than the 14900K it replaces, and it is well behind AMD's Ryzen 7 7800X3D, which costs less. Reviewers pointed to higher memory latency, since the memory controller now sits on a different tile from the cores, and the lack of SMT also hurts in a few heavily threaded workloads. Some results may improve with BIOS and Windows updates, but buyers should judge the chip as it is today.

## My view

Arrow Lake looks like a reset more than a product to win this year. Intel gave up HyperThreading, moved to tiles and handed its most important silicon to TSMC, and the first result is a cooler, more efficient chip that does not beat its predecessor where gamers look first. For a workstation that runs compiles and simulations all day, I find it attractive. For a gaming PC, I would still choose AMD this autumn.

**Sources:** [Intel Core Ultra 9 Processor 285K specifications (Intel)](https://www.intel.com/content/www/us/en/products/sku/241060/intel-core-ultra-9-processor-285k-36m-cache-up-to-5-70-ghz/specifications.html), [Intel Launches Arrow Lake Core Ultra 200S (Tom's Hardware)](https://www.tomshardware.com/pc-components/cpus/intel-launches-arrow-lake-core-ultra-200s-big-gains-in-productivity-and-power-efficiency-but-not-in-gaming)
