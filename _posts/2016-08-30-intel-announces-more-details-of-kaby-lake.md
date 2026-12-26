---
title: Intel Announces More Details of Kaby Lake
excerpt: "Intel's Kaby Lake ended tick-tock for Process-Architecture-Optimization, added 4K video decode and exposed how Intel's 10nm delay stalled the roadmap."
date: 2016-08-30
permalink: /posts/2016/08/intel-announces-more-details-of-kaby-lake/
tags:
  - hardware
  - computing
  - history
---

Intel officially announced Kaby Lake, its 7th generation Core processors, on August 30, 2016. The first wave is six mobile chips: Y-series parts at 4.5 W for fanless 2-in-1s and U-series parts at 15 W for thin laptops. Laptops using them are expected in the autumn, and desktop and higher-power mobile chips are planned for January 2017.

## An optimization year, not a new architecture

Kaby Lake makes official something Intel had already admitted in its annual report earlier this year: the "tick-tock" rhythm is over. For about a decade Intel alternated a new manufacturing process (tick) with a new microarchitecture (tock). The new model has three steps, Process-Architecture-Optimization. Broadwell brought 14nm, Skylake brought the new architecture, and Kaby Lake is the optimization step on the same 14nm node.

The CPU core itself is the Skylake core. Instructions per clock, caches and the ring bus are unchanged. What changed is the process, which Intel calls 14nm+: taller fins and a better transistor channel let the chips run at higher clocks for the same power. The Core i7-7500U, for example, has a 2.7 GHz base clock and a 3.5 GHz turbo, against 2.5 / 3.1 GHz for last year's i7-6500U. Intel also made Speed Shift react faster, so the chip reaches its turbo frequency sooner when a web page or app starts loading.

Intel's own numbers are modest: up to 12% faster productivity (SYSmark 2014) and up to 19% faster web browsing (WebXPRT 2015) compared with the previous generation. Most of that comes from clock speed. Anyone with a Skylake laptop has no reason to upgrade.

## The real change is the media engine

The more interesting work is in the video block of the integrated GPU. Skylake could decode H.264 and 8-bit HEVC (H.265) fully in fixed-function hardware, but 10-bit HEVC and VP9 needed a hybrid path that used the GPU's shader units and the CPU. That works, but it costs power.

Kaby Lake adds full hardware decode for 10-bit HEVC, which is the format of most HDR video, and for VP9, the codec YouTube uses for its 4K streams. It can also encode 10-bit HEVC and 8-bit VP9 in hardware. Intel's demonstration figure was striking: playing 4K 10-bit HEVC video, the processor used about 0.5 W instead of about 10 W on Skylake, which Intel says gives up to 2.6 times longer battery life for that task. For 4K YouTube in Chrome the claimed gain is smaller, around 1.75 times. These are vendor tests, but the direction is clear.

This matters because 2016 is the year 4K and HDR streaming went mainstream. Netflix, Amazon and YouTube all push 4K, and a laptop that drains its battery in two hours of software decoding is a poor product. Dedicated hardware is the correct answer, and it is a good example of why chip makers add fixed-function blocks when general-purpose cores stop getting much faster.

## Why there is no 10nm yet

The optimization step exists because Intel's 10nm process is late. Under tick-tock, 10nm chips (Cannon Lake) would have arrived around 2016. Intel now says they will come in the second half of 2017, and in the meantime it needs a product to sell. Kaby Lake fills that gap. Intel has said little in public about the reasons, beyond the general statement that each new node is harder and more expensive than the last.

My view: Kaby Lake is a sensible product and a slightly worrying signal. The media engine is useful and the clock gains are real. But a company that set the pace of the industry for decades is now stretching one process node across three generations, and TSMC and Samsung are watching.

## Afterwards

Coffee Lake (8th gen, October 2017) added a second optimization pass, 14nm++, and brought six-core Core i5 and Core i7 desktop chips on the same process family that had served since Broadwell in 2014. Meanwhile TSMC and Samsung pulled ahead in manufacturing. Cannon Lake (originally the next "tick" on 10nm after Kaby Lake) reached the market in May 2018 only as a low-volume laptop chip, the Core i3-8121U, with its graphics disabled. Ice Lake (August 2019) became the first 10nm product made in large numbers, about three years behind schedule.

**Sources:** [Intel's seventh-generation Core CPUs will devour 4K video (Engadget)](https://www.engadget.com/2016-08-30-intel-7th-generation-core-cpus.html), [Intel Kaby Lake: 14nm+, Higher Clocks, New Media Engine (Tom's Hardware)](https://www.tomshardware.com/reviews/intel-7th-gen-core-kaby-lake-preview,4728-4.html), [Intel Kaby Lake chip is a must-have for 4K video fiends (PCWorld)](https://www.pcworld.com/article/416206/intels-kaby-lake-chip-is-a-must-have-for-4k-video-fiends.html), [Intel's First 10nm Processor Lands In China (Tom's Hardware)](https://www.tomshardware.com/news/intel-10nm-processor-core-i3-8121u,37054.html)
