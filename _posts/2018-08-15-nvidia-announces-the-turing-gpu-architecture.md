---
title: NVIDIA Announces the Turing GPU Architecture
excerpt: "How NVIDIA's Turing architecture brought RT Cores and Tensor Cores to GeForce RTX cards, what ray tracing and DLSS did, and why the pricing drew criticism."
date: 2018-08-15
permalink: /posts/2018/08/nvidia-announces-the-turing-gpu-architecture/
tags:
  - hardware
  - computing
  - history
---

Two days ago, at SIGGRAPH in Vancouver, Jensen Huang announced Turing, NVIDIA's new GPU architecture. He called it the company's most important innovation in computer graphics in more than a decade, and described real-time ray tracing as "the holy grail of our industry". The first products are professional cards: the Quadro RTX 8000 ($10,000, 48 GB of GDDR6), the RTX 6000 ($6,300, 24 GB) and the RTX 5000 ($2,300, 16 GB), due in the fourth quarter. Two cards can be joined with NVLink to share up to 96 GB of memory.

The largest Turing chip has 18.6 billion transistors, made on TSMC's 12 nm process. For comparison, the GP102 chip in the GTX 1080 Ti has about 12 billion. Most of the extra silicon goes into two kinds of new hardware.

## RT Cores

Ray tracing simulates light by following rays from the camera into the scene and checking what each ray hits. It produces correct reflections, shadows and indirect light, which is why films use it, but it is very expensive. For each ray, the GPU must search a tree structure called a bounding volume hierarchy (BVH) to find which objects the ray might hit, and then compute the exact intersection with triangles. On earlier GPUs this search ran on ordinary shader cores and took most of the time.

Turing adds RT Cores, fixed-function units that do the BVH search and the ray-triangle tests in hardware. NVIDIA claims up to 10 billion rays per second ("10 GigaRays") and up to 25 times the ray-tracing speed of Pascal. Even so, Turing does not ray trace everything. The plan is hybrid rendering: the scene is still drawn with traditional rasterization, and rays are used for the effects where rasterization's tricks look worst, such as reflections, soft shadows and ambient occlusion.

## Tensor Cores

The second block comes from Volta, NVIDIA's data-centre GPU from 2017. Tensor Cores perform small matrix multiply-and-add operations at reduced precision, the basic operation of neural networks. NVIDIA quotes up to 500 trillion tensor operations per second for the top chip. In graphics, their first job is cleaning up: with only one or two rays per pixel, a ray-traced image is noisy, and a trained neural network can remove the noise quickly. NVIDIA also listed other AI features through its new NGX software kit, including deep-learning anti-aliasing, resolution scaling and slow-motion video.

## Why the timing works

The software side is already in place. In March, Microsoft announced DirectX Raytracing (DXR) at GDC, an extension of DirectX 12 that lets games send rays through a standard API, and game engines have started experimenting with it. NVIDIA's hardware arrives just as the API does.

The obvious question is when this reaches gamers. NVIDIA has scheduled an event in Cologne on August 20, on the eve of Gamescom, and the industry expects GeForce cards based on Turing there. Prices and performance in existing games are unknown.

## My view

Turing is a brave design. Large parts of the chip do nothing in today's games, which only use rasterization, and they will stay idle until developers add ray-traced effects. That is a chicken-and-egg problem: developers will not invest until enough players own the hardware, and players will not pay for the hardware until there are games. Somebody has to go first, and with no competition at the top end, NVIDIA can afford to. I expect the first generation to be expensive and the first games to use ray tracing for one or two effects. The interesting part is that a GPU about to go on sale treats a neural network as part of the rendering pipeline.

## Afterwards

NVIDIA introduced the GeForce RTX 2080 Ti ($999/$1,199), RTX 2080 ($699/$799) and RTX 2070 ($499) at Gamescom on August 20, 2018, with the first two going on sale September 20, 2018 and the 2070 in October. At the same event NVIDIA presented DLSS (Deep Learning Super Sampling), in which a network trained offline on high-resolution frames used the Tensor Cores to upscale a lower-resolution image. The RTX 2080 Ti's $999 starting price was $300 more than the GTX 1080 Ti had been at launch about eighteen months earlier, generating criticism that NVIDIA had priced RT hardware beyond the reach of most gamers. In September 2018, performance on traditional rasterized games (without RT or DLSS) turned out to be approximately 25–35% faster than the GTX 1080 Ti, a meaningful improvement but not enough to justify the price premium for gamers who didn't use the RT/DLSS features. DirectX Raytracing reached users with the Windows 10 October 2018 Update, and Battlefield V became the first game with ray-traced effects in November 2018; for months it was almost the only one. DLSS 1.0 arrived in Battlefield V, Metro Exodus and a handful of other titles in early 2019. It used game-specific trained models and received mixed reviews: some implementations improved performance significantly (30–40% more frame rate by rendering at 1440p internally and outputting 4K) but with visible softness compared to native resolution. AMD's RDNA 1 (RX 5700 series, July 2019) offered no RT hardware.

DLSS 2.0 (March 2020, released with Control and Wolfenstein Youngblood patches) replaced the game-specific model with a general temporal upscaling network using motion vectors and per-pixel depth, dramatically improving quality and requiring no per-game training. AMD's first RT hardware (RDNA 2, RX 6000 series) launched in November 2020, two years after Turing established RT as a standard GPU feature. Turing's Tensor Cores also marked the first time consumer GPU hardware executed neural network inference as a first-class rendering feature, establishing the GPU as the natural hardware for AI-augmented graphics that continued through DLSS 3 (frame generation, Ada Lovelace, 2022) and DLSS 4 (multi-frame generation, Blackwell, 2025).

**Sources:** [NVIDIA Reinvents Computer Graphics with Turing Architecture (NVIDIA, August 13, 2018)](https://nvidianews.nvidia.com/news/nvidia-reinvents-computer-graphics-with-turing-architecture), [NVIDIA: 10 Years in the Making, Real-Time Ray Tracing Comes to Gamers with GeForce RTX](https://nvidianews.nvidia.com/news/10-years-in-the-making-nvidia-brings-real-time-ray-tracing-to-gamers-with-geforce-rtx), [AnandTech: NVIDIA Announces the GeForce RTX 20 Series](https://www.anandtech.com/show/13249)
