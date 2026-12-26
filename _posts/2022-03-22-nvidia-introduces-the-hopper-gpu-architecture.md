---
title: NVIDIA Introduces the Hopper GPU Architecture
excerpt: "NVIDIA's Hopper H100: FP8 and the Transformer Engine, NVLink, MIG, Grace Hopper, and why H100 became the standard chip for training large AI models."
date: 2022-03-22
permalink: /posts/2022/03/nvidia-introduces-the-hopper-gpu-architecture/
tags:
  - hardware
  - computing
  - history
---

At its GTC conference today, NVIDIA CEO Jensen Huang announced Hopper, the company's new data center GPU architecture, named after the computer scientist Grace Hopper. The first product is the H100, the successor to the A100 that has powered many large AI training runs since 2020. NVIDIA plans to ship it from the third quarter of 2022, and Google Cloud, Microsoft Azure and Oracle Cloud are among the providers that plan to offer it.

The headline numbers are large, but the more interesting part is what NVIDIA chose to optimize. Hopper is clearly designed around one kind of program: the transformer, the neural network architecture behind today's large language models.

## A bigger chip with faster memory

The H100 is built on TSMC's 4N process and has 80 billion transistors, compared with about 54 billion in the A100. It is the first GPU to use HBM3 memory, with about 3 TB/s of bandwidth in the high-end SXM version, against roughly 2 TB/s for the A100. Memory bandwidth matters because large models spend much of their time moving weights and activations, not only multiplying them.

For the 16-bit formats most training uses today, NVIDIA quotes about three times the A100's throughput. The cost is power: the SXM module is rated at up to 700 W, while a PCIe card version for ordinary servers is limited to 350 W and uses slower HBM2e memory.

## FP8 and the Transformer Engine

The most important change is a new number format. Hopper's fourth-generation Tensor Cores support FP8, an 8-bit floating-point format. Using fewer bits per number means more operations per second and less memory traffic, but also less precision. If you lower precision carelessly, training becomes unstable.

NVIDIA's answer is what it calls the Transformer Engine, a combination of hardware and software that watches the range of values in each layer and decides when FP8 is safe and when to stay in 16-bit precision, scaling numbers as it goes. The goal is that model developers get most of the speed of FP8 without tuning precision by hand. If this works in practice, it may matter more than the extra transistors. If it does not, many teams will simply keep training in 16-bit formats.

## Connecting many GPUs

No large model is trained on one GPU, so communication is as important as computation. The fourth-generation NVLink gives each H100 900 GB/s of total bandwidth to other GPUs, up from 600 GB/s on the A100. NVIDIA also announced an NVLink Switch System that can connect up to 256 H100s across servers with 57.6 TB/s of all-to-all bandwidth. In effect, NVIDIA wants a rack of GPUs to behave more like one very large GPU.

## Features for the cloud

Two features are aimed at cloud providers. Multi-Instance GPU (MIG), introduced with the A100, can split one H100 into up to seven isolated GPU instances, each with its own memory and compute. Hopper adds confidential computing, which NVIDIA describes as the first in a GPU: data and models can stay protected even from the cloud operator while they are being processed. For companies training on medical or financial data, that could make shared cloud hardware acceptable where it was not before.

There is also a new set of DPX instructions for dynamic programming, the technique behind sequence alignment in genomics and shortest-path algorithms such as Floyd–Warshall. NVIDIA claims up to seven times the A100's speed on these. It is a reminder that GPUs now target many kinds of algorithms, not only graphics and neural networks.

## Grace Hopper

NVIDIA also gave more details of its Arm-based Grace CPU and the Grace Hopper Superchip, which places a Grace CPU and a Hopper GPU in one module connected by a 900 GB/s chip-to-chip link. The aim is to remove the PCIe bottleneck between CPU memory and GPU memory for models too large to fit in the GPU alone. NVIDIA expects Grace Hopper systems in the first half of 2023.

## My view

What stands out to me is how specific this design is. Ten years ago GPUs were general parallel processors that happened to be good at machine learning. The H100 has a format, an engine and an interconnect designed for transformers. That is a bet that the transformer will remain the dominant model architecture for years. It is a reasonable bet in March 2022, given how much of recent AI research it supports, but specialized hardware loses value quickly when the workload changes. Its price will also be high, so the people who benefit first will be the cloud providers and the largest research labs.

## Afterwards

The generative AI wave gathered speed with ChatGPT's launch in November 2022. H100 became the standard compute unit for training frontier LLMs: GPT-4 finished training in August 2022, before H100 shipped, and reportedly used about 25,000 A100s, while many later models, including Meta's, were trained on H100 clusters. Reported prices were about $25,000 to $40,000 per GPU, and some cards were listed on eBay for more than $40,000 in April 2023. NVIDIA's data center revenue grew from $15.0 billion in FY2023 (ending January 2023) to $47.5 billion in FY2024 (ending January 2024), driven primarily by H100 demand from hyperscalers and AI startups building training and inference infrastructure.

**Sources:** [NVIDIA Announces Hopper Architecture, the Next Generation of Accelerated Computing (NVIDIA Newsroom)](https://nvidianews.nvidia.com/news/nvidia-announces-hopper-architecture-the-next-generation-of-accelerated-computing), [NVIDIA Hopper Architecture In-Depth (NVIDIA Technical Blog)](https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/), [NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2024](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2024), [GPT-4 System Card (OpenAI)](https://cdn.openai.com/papers/gpt-4-system-card.pdf), [Nvidia's H100 AI chips selling for more than $40,000 on eBay (CNBC)](https://www.cnbc.com/2023/04/14/nvidias-h100-ai-chips-selling-for-more-than-40000-on-ebay.html)
