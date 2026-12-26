---
title: NVIDIA Unveils Vera Rubin at GTC
excerpt: "NVIDIA's Vera Rubin platform at GTC 2026: the Rubin GPU, the custom Arm-based Vera CPU, NVLink-C2C and AI computing sold as a whole system."
date: 2026-03-16
permalink: /posts/2026/03/nvidia-unveils-vera-rubin-at-gtc/
tags:
  - artificial-intelligence
  - hardware
  - computing-history
---

Jensen Huang opened GTC 2026 in San Jose today, March 16, with the full presentation of the Vera Rubin platform. NVIDIA had already shown the main chips in January, but today's keynote made the message clear: NVIDIA no longer wants to be seen as a company that sells GPUs. It wants to sell the whole rack, and increasingly the whole data center.

## Seven chips, five racks

NVIDIA's own slogan for the platform is "seven breakthrough chips, five racks, one giant supercomputer." The chips are:

- the **Rubin GPU**,
- the **Vera CPU**, NVIDIA's own Arm server processor and the successor to Grace,
- the **NVLink 6 switch** for connecting GPUs inside a rack,
- the **ConnectX-9 SuperNIC** and **Spectrum-6** Ethernet switch for connecting racks,
- the **BlueField-4 DPU** for storage and networking offload,
- and the **Groq 3 LPU**, an inference chip that NVIDIA has now brought into the platform.

NVIDIA says all seven are in full production, and partner products should ship from the second half of 2026. AWS, Google Cloud, Microsoft Azure and Oracle are named as cloud customers, and Anthropic, Meta, Mistral AI and OpenAI as AI labs planning to use it.

## The numbers that matter

The **Rubin GPU** has 336 billion transistors (Blackwell has 208 billion) and up to 288 GB of HBM4 memory with up to 22 TB/s of bandwidth, about 2.8 times Blackwell's HBM3e. For inference in NVIDIA's 4-bit NVFP4 format, it is rated at 50 petaflops, against 10 for Blackwell. One small detail is telling: FP64 vector performance goes *down*, from 40 to 33 teraflops. The chip is built for AI, and traditional scientific computing is no longer the priority.

The **Vera CPU** has 88 custom Olympus Arm cores and up to 1.5 TB of LPDDR5X memory. It connects to the GPUs over **NVLink-C2C** at 1.8 TB/s, twice the bandwidth of Grace and roughly seven times a PCIe Gen6 x16 link. This lets CPU and GPU share memory coherently instead of copying data back and forth over PCIe.

Inside a rack, **NVLink 6** gives each GPU 3.6 TB/s of bandwidth, twice Blackwell's. The flagship **Vera Rubin NVL72** rack connects 72 Rubin GPUs and 36 Vera CPUs so that they behave like one large accelerator, with about 260 TB/s of total NVLink bandwidth in the rack.

NVIDIA's headline claims are that the NVL72 can train large mixture-of-experts models with a quarter of the GPUs Blackwell needs, and deliver up to ten times the inference throughput per watt at a tenth of the cost per token. These are vendor numbers for chosen workloads, so independent results will be worth waiting for.

## Why the system, not the chip

Today's large models are far too big for one GPU and often too big for one rack. Training and serving them is mostly a problem of moving data: between memory and compute, between GPUs, between racks. A fast GPU on a slow network spends much of its time waiting. NVIDIA learned this with the GB200 NVL72, which made a rack of 72 GPUs with shared NVLink the standard unit of AI computing. Vera Rubin continues that idea and adds NVIDIA's own CPU, NICs, switches, storage processors and now an inference chip.

There is one notable step towards openness. NVLink Fusion, announced in May 2025, lets cloud providers connect their own custom chips to NVIDIA's NVLink fabric. Before that, NVLink was almost a closed world: apart from IBM's POWER8 and POWER9 processors, it connected only NVIDIA hardware.

## My view

Technically, the Rubin numbers are impressive, especially the memory bandwidth, which is usually the real limit for inference. But the more important story is the business model. When one company designs the GPU, the CPU, the network, the switches and the rack, customers get a system that works well together, and they also become very dependent on one supplier. NVLink Fusion opens the door a little, but only on NVIDIA's terms. For the large cloud providers that are building their own AI chips, today's keynote was both an offer and a warning.

**Sources:** [NVIDIA Vera Rubin Opens Agentic AI Frontier (NVIDIA)](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Vera-Rubin-Opens-Agentic-AI-Frontier/), [Inside the NVIDIA Vera Rubin Platform (NVIDIA Technical Blog)](https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/), [NVIDIA Unveils NVLink Fusion (NVIDIA Newsroom)](https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem), [IBM raises performance bar with new dual-CPU/quad-GPU server (TOP500)](https://www.top500.org/news/ibm-raises-performance-bar-with-new-dual-cpuquad-gpu-server/)
