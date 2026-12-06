---
title: AMD Launches the Threadripper Platform
excerpt: "AMD's Threadripper in 2017: 16 cores, a multi-chip design on Infinity Fabric, 64 PCIe lanes, and how it pushed Intel to ship higher core counts."
date: 2017-08-15
permalink: /posts/2017/08/amd-launches-the-threadripper-platform/
tags:
  - hardware
  - computing
  - history
---

AMD launched Ryzen Threadripper on August 10, 2017, with the Threadripper 1950X (16 cores, 32 threads) at $999 and the Threadripper 1920X (12 cores, 24 threads) at $799. An 8-core 1900X at $549 is due at the end of the month. All of them use the TR4 socket, a physically huge 4094-pin LGA package, on X399 motherboards.

The 1950X is priced directly against Intel's Core i9-7900X, a 10-core chip that also costs $999 and went on sale in June. Sixteen cores against ten is 60% more for the same money. A year ago, this price point was Intel's alone.

## Two Ryzen dies in one package

Threadripper is not a new, large chip. It is a multi-chip module: two 8-core Zen dies, the same silicon used in ordinary Ryzen desktop processors, mounted side by side under one heat spreader and connected by Infinity Fabric, AMD's interconnect between dies. Overclockers who removed the heat spreader found four dies inside; AMD has confirmed that two of them are inactive and are there only for mechanical support.

This approach is clever economics. AMD makes one 8-core die and uses it everywhere: Ryzen 3, 5 and 7, Threadripper, and the EPYC server chips launched in June, which put four of these dies in one package. Small dies have better yields than one large die, so AMD can sell 16 cores at a price Intel finds hard to match with a monolithic design.

Each die brings its own two memory channels, its own L3 cache and its own PCIe lanes. Together that means quad-channel DDR4 across eight DIMM slots and 64 PCIe 3.0 lanes, compared with 44 on the i9-7900X. A user can run several graphics cards, a few NVMe drives and a fast network card without the lane sharing that is common on desktop boards.

## The NUMA question

The price of this design is that memory is not uniform. A core reading memory attached to its own die gets it faster than a core reading memory attached to the other die, because the request must cross Infinity Fabric. This is the NUMA (non-uniform memory access) arrangement familiar from dual-socket servers, now on a desktop.

AMD gives users some control. In its Ryzen Master software, a "Creator Mode" keeps all 16 cores active and spreads memory across both dies, which suits rendering and compiling. "Game Mode" turns off one die, leaving an 8-core chip with local memory only, because some games run better with fewer cores and lower latency, and a few refuse to start with that many threads. Needing a reboot to switch modes is clumsy, but it shows AMD understands the trade-off.

Infinity Fabric also runs at the memory clock, so faster DDR4 directly improves communication between the dies. On Threadripper, memory choice matters more than usual.

## Who it is for

Reviews so far match the design. Blender rendering, video encoding in HandBrake and large C++ builds scale well across 16 cores, and the 1950X beats the i9-7900X clearly in these tasks. In games, the Intel chip and even ordinary quad-core desktops are often faster. Threadripper also has a 180 W rated power draw, and AMD ships a bracket for common liquid coolers in the box, since a cooler large enough to cover the package is not yet common.

For people who render, compile or run many virtual machines, this is a lot of hardware for the money. For a pure gaming machine, it makes little sense.

My own view: the most important thing about Threadripper may not be the chip itself but the price list. Sixteen cores for $999 resets what high-end desktop buyers will expect, and Intel will have to answer with its 16- and 18-core parts.

## Afterwards

Intel's 16-core i9-7960X at $1,699 and 18-core i9-7980XE at $1,999 went on sale in September 2017. AMD's second-generation Threadripper 2990WX (32 cores, $1,799) was released in August 2018, and the third-generation Threadripper 3970X (32 cores, 7 nm Zen 2, $1,999) in November 2019. Both continued to push core counts and forced Intel to respond.

**Sources:** [AMD Launches the Highest-Performance Desktop Processor, Ever, with Ryzen Threadripper](https://ir.amd.com/news-events/press-releases/detail/786/amd-launches-the-highest-performance-desktop-processor-ever-with-ryzen-threadripper-high-end-desktop-processors), [AMD Announces Ryzen Threadripper, Challenges Intel With 12C/16C For $799 and $999 (Tom's Hardware)](https://www.tomshardware.com/news/amd-threadripper-1920x-1950x-intel,34999.html)
