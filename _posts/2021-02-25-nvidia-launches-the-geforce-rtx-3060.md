---
title: NVIDIA Launches the GeForce RTX 3060
excerpt: "The $329 RTX 3060 shipped with 12 GB of memory and DLSS, but launched into a mining-driven GPU shortage. NVIDIA's mining limiter and the CMP cards are covered."
date: 2021-02-25
permalink: /posts/2021/02/nvidia-launches-the-geforce-rtx-3060/
tags:
  - hardware
  - computing
  - history
---

NVIDIA released the GeForce RTX 3060 on February 25, 2021 at an MSRP of $329. It used the GA106 die on Samsung's 8nm process with 3,584 CUDA cores, 13 Shader TFLOPS, and — unusually for its price tier — 12 GB of GDDR6 memory on a 192-bit bus. The RTX 3060 Ti ($399, December 2020) used a cut-down GA104 die with 8 GB; the standard RTX 3060's larger memory allocation was a deliberate decision to make it attractive for content creation workloads where VRAM capacity matters as much as throughput.

Like the rest of the RTX 30 series, the RTX 3060 included second-generation RT Cores for real-time ray tracing and third-generation Tensor Cores for DLSS (Deep Learning Super Sampling). DLSS 2.0 (introduced in March 2020) used a neural network trained on high-resolution reference frames to reconstruct a sharper image from a lower-resolution render, typically allowing games to run internally at 1440p and display at 4K with visual quality close to native 4K. In supported titles like Cyberpunk 2077, DLSS could double frame rates at 4K compared to native rendering on the same GPU.

The RTX 3060 launched into severe GPU scarcity. Ethereum's ETH/USD price had risen from ~$700 in January 2021 to over $1,600 by late February, making GPU mining profitable enough that miners bought every available card. RTX 3060 units sold for $600–$1,000 on eBay within hours of release. NVIDIA simultaneously launched the CMP (Cryptocurrency Mining Processor) 30HX — a GPU with no display output, reduced boost clocks, and no resale value to gamers — and implemented a software-based mining limiter in the RTX 3060 drivers that cut Ethereum hash rate by approximately 50% to reduce miner interest. The mining demand contributed to a GPU shortage that had begun in late 2020, with cards consistently selling above MSRP.

## Afterwards

Within weeks, NVIDIA accidentally published an unlocked driver that bypassed the limiter. A subsequent driver API change aimed to make bypassing harder, but the cat-and-mouse dynamic continued. The GPU shortage lasted through most of 2022.

**Sources:** [GeForce RTX 3060 (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/geforce-rtx-3060/), [GeForce RTX 3060 Out Now (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/geforce-rtx-3060-out-now/)
