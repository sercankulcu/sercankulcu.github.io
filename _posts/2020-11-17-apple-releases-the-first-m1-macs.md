---
title: Apple Releases the First M1 Macs
excerpt: "Apple's first M1 Macs in November 2020: the chip's CPU, GPU and unified memory design, unchanged or lower prices, and how Rosetta 2 kept Intel apps running."
date: 2020-11-17
permalink: /posts/2020/11/apple-releases-the-first-m1-macs/
tags:
  - hardware
  - computing
  - history
---

The first Macs with Apple's own processor go on sale today, November 17, 2020: the MacBook Air, the 13-inch MacBook Pro and the Mac mini, all with the M1 chip. The MacBook Air starts at $999, the MacBook Pro at $1,299 and the Mac mini at $699. The two laptops keep the prices of the Intel models they replace, and the Mac mini is $100 cheaper than its Intel version.

Apple announced the move from Intel to Apple silicon at WWDC in June and promised a first Mac by the end of the year and a complete transition within about two years. Developers could rent a Developer Transition Kit, a Mac mini running on the iPad Pro's A12Z chip, to prepare their software. Three models only five months later is quick work, and few people expected them to be this fast.

## What is inside M1

M1 is a system on a chip made on TSMC's 5 nm process, with 16 billion transistors. It contains:

- four high-performance CPU cores and four efficiency cores,
- an eight-core GPU (seven cores in the cheapest MacBook Air),
- a 16-core Neural Engine rated at 11 trillion operations per second,
- hardware engines for video encoding and decoding (H.264 and HEVC),
- 8 GB or 16 GB of LPDDR4X memory in the same package.

The design idea will be familiar to anyone who has followed the iPhone. Apple has built its own ARM-based chips since the A4 in 2010, and each year they have closed the gap with laptop processors. M1 is in effect a larger version of the same family, with more cores and more memory bandwidth, designed for a machine that can draw more power than a phone.

## Unified memory

The part I find most interesting is the memory design. In M1, the CPU, GPU and Neural Engine all read and write the same pool of memory, with a bandwidth of about 68 GB/s. On an Intel Mac with a discrete graphics card, the GPU has its own memory, and data must be copied across the PCIe bus before it can be used. Removing that copy saves time and energy, especially for image and video work where large buffers move between CPU and GPU.

There is a trade-off. Because the memory sits inside the chip package, it cannot be upgraded, and the maximum is 16 GB. Some developers and video editors already use 32 GB or more on their Intel machines, so for them these first models are not a replacement yet.

## Speed, and the old software

Early Geekbench 5 results put M1's single-core score at around 1,700, higher than any Intel Mac Apple has ever sold, including the 2019 Mac Pro. Reviews published today confirm that everyday performance is very strong, and that battery life on the laptops is far longer than on the Intel models. The MacBook Air no longer has a fan at all. It stays silent, but it slows down under long, heavy loads, where the fan-cooled MacBook Pro can hold its speed.

The big question was always old software. Apple's answer is Rosetta 2, which translates x86-64 programs to ARM code, mostly when they are installed rather than while they run. In early tests many translated apps run at roughly 70–80% of native speed, and on M1 that is often still faster than on the Intel Macs they were written for. Developers can also ship "Universal" apps that contain both versions, and iPhone and iPad apps can run directly on these Macs.

## What is missing

The first models have clear limits. The laptops support only one external display. The MacBook Air and the MacBook Pro have just two Thunderbolt/USB 4 ports. There is no Boot Camp, so Windows cannot be installed natively, and external GPUs are not supported. These are the cheaper, lower-power Macs, and the larger MacBook Pros and iMacs are still to come.

## My view

Apple has changed processor architecture twice before, from 68k to PowerPC in 1994 and from PowerPC to Intel in 2006. Both times the new machines were faster, but the transition was a compromise for a while. This time the first machines are already better than what they replace at the same price, at least for most users. That is unusual. It also shows how far the ARM ecosystem has come since it was mainly about phones. I expect other laptop makers, and Intel itself, to take this very seriously.

## Afterwards

Apple completed the Mac transition to Apple silicon in June 2023, when the last Intel Mac Pro was discontinued, a year past the two-year timeline Apple had promised.

**Sources:** [Apple unleashes M1 (Apple Newsroom)](https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/), [Apple introduces M2 Ultra (Apple Newsroom)](https://www.apple.com/newsroom/2023/06/apple-introduces-m2-ultra/)
