---
title: Intel Launches the Skylake-X Platform
excerpt: "Intel's 2017 Skylake-X and X299 platform: Core i9 pricing, the move from ring bus to mesh interconnect, and how AMD's Threadripper pushed Intel's core counts."
date: 2017-07-15
permalink: /posts/2017/07/intel-launches-the-skylake-x-platform/
tags:
  - hardware
  - computing
  - history
---

For most of this decade, Intel's high-end desktop line moved slowly. A new generation added two cores at most, last year's top model reached $1,723, and there was no real competitor. Skylake-X, which went on sale on June 26, 2017, is the first launch in years where Intel is clearly reacting to AMD.

## The lineup

Skylake-X uses the new LGA 2066 socket and the X299 chipset (the "Basin Falls" platform) and replaces Broadwell-E. The chips on sale now are the 6-core Core i7-7800X at $389, the 8-core i7-7820X at $599 and the 10-core Core i9-7900X at $999. Intel has also announced larger models: the 12-core i9-7920X at $1,199, expected in August, and 14-, 16- and 18-core chips later in the year, topped by the i9-7980XE at $1,999.

Core i9 is a new brand. Intel created it because "i7" no longer separated its most expensive parts from ordinary desktop chips. The Skylake-X processors support quad-channel DDR4, and the top models have 44 PCIe 3.0 lanes; the i7-7800X and i7-7820X are cut to 28.

The platform also accepts two odd guests: the quad-core Kaby Lake-X i7-7740X ($339) and i5-7640X ($242). They are essentially desktop Kaby Lake chips without integrated graphics, with only dual-channel memory and 16 lanes, placed on expensive X299 boards. Most reviewers found it hard to see who they are for, and I agree.

## From ring to mesh

The most interesting change is inside the die. Haswell-E and Broadwell-E connected cores with a ring bus: a loop that carries data between cores, cache slices and memory controllers. A ring works well with a few cores, but as it grows, a request may have to travel a long way around the loop, and latency and bandwidth suffer.

Skylake-X uses a mesh instead, the same design as in the Xeon Scalable server chips Intel launched on July 11. Cores and cache slices sit on a two-dimensional grid, and data moves along rows and columns to reach its destination. The worst-case path is much shorter on a large die, which is what an 18-core chip needs.

The cache also changed. Each core now has 1 MB of L2 cache, four times more than before, while the shared L3 shrank to 1.375 MB per core and is no longer inclusive. Together with the mesh, this makes Skylake-X behave differently from earlier Intel chips. In some games the 10-core i9-7900X is slower than the four-core i7-7700K, partly because of the higher memory latency and partly because games still prefer a few fast cores.

## The criticism

Reviews were positive about multi-threaded performance and less positive about everything else. Under heavy load, especially with AVX-512 code, the i9-7900X draws a lot of power and runs hot. Intel uses thermal paste rather than solder between the die and the heat spreader, which many reviewers blamed for the temperatures. X299 motherboards are expensive, and features such as VROC, Intel's RAID for NVMe drives, need a separate hardware key for some modes.

## AMD's shadow

None of this would matter as much without Ryzen. AMD's eight-core Ryzen 7 1800X arrived in March at $499, and on July 13 AMD gave prices for its high-end Threadripper chips: the 16-core 1950X at $999 and the 12-core 1920X at $799, with 64 PCIe lanes, due in early August. That puts sixteen AMD cores at the same price as ten Intel cores.

Early reports before Computex pointed to 12 cores as the top of Skylake-X, and many observers believe the 14- to 18-core models were added because of Threadripper. Intel has not said so, and the timing alone does not prove it. What is clear is that the comfortable gap between workstation core counts and enthusiast desktops, which Intel held for about four years, has closed.

My view: the mesh is a sensible long-term design, and the i9-7900X is a fast chip. But at the same price, I would wait a few weeks to see Threadripper reviews before buying either.

## Afterwards

AMD launched Threadripper in August 2017, a few weeks before Intel's 16- and 18-core Skylake-X chips arrived, with the Threadripper 1950X offering 16 cores for $999.

**Sources:** [AMD Launches the Highest-Performance Desktop Processor, Ever, with Ryzen Threadripper (AMD, August 10, 2017)](https://ir.amd.com/news-events/press-releases/detail/786/amd-launches-the-highest-performance-desktop-processor-ever-with-ryzen-threadripper-high-end-desktop-processors), [Intel Announces X299, Skylake-X, and Kaby Lake-X Release Schedule (AnandTech)](https://www.anandtech.com/show/11542), [Intel Fires Back, Announces X-Series 18-core Core-i9 (Tom's Hardware)](https://www.tomshardware.com/news/intel-x-series-skylake-x-kaby-lake-x-x299-basin-falls-core-i9,34545.html), [Broadwell-E: Intel Core i7-6950X, 6900K, 6850K & 6800K Review (Tom's Hardware)](https://www.tomshardware.com/reviews/intel-core-i7-broadwell-e-6950x-6900k-6850k-6800k,4587.html)
