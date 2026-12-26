---
title: NVIDIA Announces the RTX 30 Series
excerpt: "NVIDIA's RTX 30 series and Ampere: doubled FP32 per SM, second-gen RT cores, DLSS 2.0, and why cards were scarce through 2020 and 2021."
date: 2020-09-15
permalink: /posts/2020/09/nvidia-announces-the-rtx-30-series/
tags:
  - hardware
  - computing
  - history
---

Two years ago, NVIDIA's RTX 20 series introduced ray tracing to gaming graphics cards, and many buyers were disappointed: the cards were expensive, few games used the new features, and turning ray tracing on cut frame rates badly. The RTX 30 series, which Jensen Huang presented from his kitchen in an online event on September 1, 2020, looks like NVIDIA's answer to those complaints. It promises much more performance for the same money or less.

## The prices

Three cards were announced. The RTX 3080 costs $699 and is due on September 17. The RTX 3090, a huge card with 24 GB of memory, costs $1,499 and follows on September 24. The RTX 3070 costs $499 and is promised for October. NVIDIA claims that the 3070 is faster than the RTX 2080 Ti, which sold for $1,199 in NVIDIA's own Founders Edition. If that is true, the top performance of 2018 now costs less than half as much.

NVIDIA calls this its "greatest-ever generational leap" and says the new cards are up to twice as fast as the previous generation. Independent reviews of the 3080 are expected tomorrow, so for now these are NVIDIA's own numbers, which usually come from the most favourable games and settings.

## What changed inside

The new architecture is called Ampere. The chips are made by Samsung on its 8 nm process, a change from Turing, which TSMC built on 12 nm.

The most important change is inside each streaming multiprocessor (SM), the basic building block of the GPU. In Turing, each SM had one path for floating-point (FP32) work and a separate path for integer (INT32) work. In Ampere, the second path can do either FP32 or INT32. When a game needs mostly floating-point maths, which is common in shading, each SM can do twice as much of it. This is why the official CUDA core counts jump so much: 8,704 on the RTX 3080 and 10,496 on the RTX 3090, against 4,352 on the RTX 2080 Ti. On paper the 3080 reaches about 29.8 TFLOPS of FP32, against about 14.2 for the 2080 Ti. Real games will not scale this well, because they also need integer work, memory bandwidth and other parts of the chip.

The two top cards use GDDR6X, a new memory type developed with Micron. It sends two bits per signal step instead of one, using a method called PAM4. The 3080 has 10 GB on a 320-bit bus, and the 3090 has 24 GB with 936 GB/s of bandwidth.

All this has a cost in power. The RTX 3080 is rated at 320 W and the 3090 at 350 W, and NVIDIA's own cards use a new 12-pin power connector. Many people will need a new power supply as well.

## Ray tracing and DLSS

The second-generation RT cores speed up the search for which triangle a ray hits, the most expensive part of ray tracing. The third-generation Tensor Cores, used for AI work, add support for "structured sparsity", which skips half of the weights in a specially prepared neural network.

For games, the Tensor Cores matter because of DLSS 2.0, released earlier this year in games such as Control. The game renders each frame at a lower resolution, for example 1440p, and a neural network trained by NVIDIA builds a sharper image at the output resolution, using information from earlier frames. The first version of DLSS, in 2019, often looked blurry. Version 2.0 is much better and, in several games, close to native 4K. Together with faster RT cores, it could finally make ray tracing practical at high resolutions.

## My view

The timing is not an accident. Microsoft's Xbox Series X arrives on November 10 and Sony's PlayStation 5 is due this holiday season, both with AMD graphics and hardware ray tracing, and AMD will present its own new Radeon cards on October 28. NVIDIA wants PC players to buy now.

I think the prices are the real story. The RTX 20 series felt like paying extra to test new features. If reviews confirm even part of NVIDIA's claims, the 3080 will be the first card in years that clearly gives more for less. The open question is supply: in the middle of a pandemic, nobody knows how many cards there will be on September 17.

## Afterwards

The RTX 3070 went on sale on October 29. The cards sold out within seconds on launch day and stayed hard to find at retail prices through 2020 and most of 2021. Three things limited supply. The pandemic disrupted chip production and logistics while demand rose for all kinds of chips. Ethereum mining made GPUs very profitable; with Ethereum above $4,000 in May 2021, miners could pay double the retail price and still earn money. General shortages also affected memory supply. NVIDIA introduced "LHR" (Lite Hash Rate) versions in May 2021 with Ethereum mining speed limited to about half. The RTX 30 series remained the standard for PC gaming and local machine learning work until the RTX 40 series (Ada Lovelace), announced in September 2022, arrived with another large performance jump and better availability.

**Sources:** [NVIDIA Delivers Greatest-Ever Generational Leap with GeForce RTX 30 Series GPUs (NVIDIA Newsroom)](https://nvidianews.nvidia.com/news/nvidia-delivers-greatest-ever-generational-leap-in-performance-with-geforce-rtx-30-series-gpus), [GeForce RTX 3080 graphics card (NVIDIA)](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3080-3080ti/), [GeForce RTX 3090 graphics card (NVIDIA)](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090-3090ti/)
