---
title: NVIDIA Introduces RTX Graphics to More Laptop Systems
excerpt: "NVIDIA's RTX 20-series laptop GPUs at CES 2019: Max-Q power limits, ray tracing on mobile hardware, and why DLSS upscaling was needed."
date: 2019-01-15
permalink: /posts/2019/01/nvidia-introduces-rtx-graphics-to-more-laptop-systems/
tags:
  - hardware
  - computing
  - history
---

At CES in Las Vegas this month, NVIDIA announced that its GeForce RTX 20-series GPUs are coming to laptops. The numbers are large for a launch: more than 40 laptop models in over 100 configurations, from the RTX 2060 up to the RTX 2080, with 17 of those models using NVIDIA's thin-and-light Max-Q design. They go on sale on January 29.

Desktop RTX cards came out only last autumn. Moving the same Turing architecture into laptops this quickly is a strong statement, but it also raises the question every laptop GPU raises: how much of the desktop chip survives when you take away most of its power?

## What RTX adds

Turing is the first consumer GPU architecture with two kinds of special units besides the normal shader cores. RT cores speed up ray tracing, the technique of following light rays through a scene to compute realistic reflections, shadows and lighting. Tensor cores speed up the matrix math used by neural networks. NVIDIA uses the Tensor cores for DLSS (Deep Learning Super Sampling): the game renders at a lower resolution, and a trained network upscales the image to the screen's resolution.

The two ideas are linked. Real-time ray tracing is very expensive, even on a desktop RTX 2080. DLSS is NVIDIA's way to win back the frame rate that ray tracing costs.

## The power problem

A desktop RTX 2080 is rated at about 215 W. A laptop cannot cool that. The Max-Q version of the laptop RTX 2080 is tuned to around 80 W, which is achieved mainly with lower base and boost clocks. Turing's GPU Boost 4.0 then keeps adjusting the clock speed based on temperature and power draw, so real performance depends heavily on how well the laptop is cooled.

Max-Q is not only a chip setting. NVIDIA introduced the program with the GTX 10-series in 2017, and it requires laptop makers to design the cooling system together with NVIDIA so that the GPU can stay at its target without throttling. The result is gaming laptops that are actually thin enough to carry every day.

The downside is naming. "RTX 2080" in a thick laptop with a big cooler and "RTX 2080 Max-Q" in a thin one are quite different products, and the gap between them can be larger than the gap between two model numbers. Buyers will need to read reviews, not just the sticker.

## Ray tracing on a laptop: real, but early

This is the first time ray tracing hardware is available in a portable computer, and that is worth noting. The software side, however, is still thin. Battlefield V is the main game shipping with ray-traced reflections today. Metro Exodus, due in February, promises ray-traced global illumination. DLSS has been announced for a long list of games, but it is only now starting to appear in real titles.

So in January 2019, buying an RTX laptop for ray tracing means buying for the future. On a mobile GPU with a fraction of the desktop power budget, ray-traced effects will very likely need DLSS to stay playable, and how good DLSS looks in practice is something we will only learn as games support it.

My own view is that the more important part of this launch is not ray tracing at all. It is that a thin laptop can now carry a GPU from the current architecture, months after the desktop version, with machine learning hardware built in. For people who use laptops for CUDA work or small neural network experiments, the Tensor cores may matter more than the RT cores.

**Sources:** [NVIDIA GeForce RTX Powers Record Number of New Gaming Laptops (NVIDIA)](https://nvidianews.nvidia.com/news/nvidia-geforce-rtx-powers-record-number-of-new-gaming-laptops)
