---
title: NVIDIA Announces Fermi GeForce GTX 480
excerpt: "The GeForce GTX 480 and the Fermi architecture: caches, heat and power draw, and why Fermi mattered for GPU computing and the AlexNet training run."
date: 2010-03-26
permalink: /posts/2010/03/nvidia-announces-fermi-geforce-gtx-480/
tags:
  - hardware
  - software
  - computing-history
---

After months of delays, NVIDIA has finally launched its first Fermi graphics cards. The GeForce GTX 480 costs $499 and the GTX 470 costs $349, and NVIDIA says they will be in shops in the week of April 12. Reviews went up today, and they tell a mixed story: Fermi is fast, but it is also hot, loud and power-hungry. To understand why NVIDIA accepted that, you have to look past games.

## A long wait

NVIDIA first described Fermi at its GPU Technology Conference in September 2009, with a detailed architecture paper aimed more at scientists than at gamers. At the same event, the card Jen-Hsun Huang held up on stage turned out to be a mock-up, which did not help confidence. Meanwhile AMD launched the Radeon HD 5870 on September 23, 2009, at $379, with DirectX 11 support and a power rating of 188 W. For six months AMD had the only DirectX 11 cards on the market.

## What is inside

The GF100 chip is huge. It has about 3 billion transistors on a die of roughly 529 mm², made on TSMC's 40 nm process. The previous generation, GT200 in the GTX 280, had 1.4 billion transistors. A full GF100 has 512 CUDA cores in 16 streaming multiprocessors (SMs) of 32 cores each. The GTX 480 ships with one SM disabled, giving 480 cores, which is a common way to get more usable chips from a difficult process. The card has 1.5 GB of GDDR5 memory on a 384-bit bus.

The biggest change for programmers is the memory hierarchy. Earlier NVIDIA GPUs had a small programmer-managed shared memory in each SM and no general cache. In Fermi each SM has 64 KB that can be split as 48 KB shared memory and 16 KB L1 cache, or the other way around, and all SMs share a 768 KB L2 cache. That makes the GPU behave much more like a normal processor for code with irregular memory access.

For graphics, Fermi spreads geometry work across the chip, with a tessellation unit in every SM. This is why the GTX 480 does especially well in DirectX 11 tessellation tests such as Unigine Heaven.

## Heat and power

Power is the most discussed part of the launch. The GTX 480 is rated at 250 W, up from 183 W for the GTX 285. It needs a six-pin and an eight-pin power connector, and NVIDIA recommends a 600 W power supply. Reviewers report GPU temperatures above 90 °C under load and a fan that is clearly audible.

In games, the GTX 480 is usually the fastest single-GPU card, but not by a large margin. Against the HD 5870 it wins in many titles, loses in some, and costs about $100 more at today's prices while using much more power. AMD's dual-GPU HD 5970 is still faster overall.

## Why Fermi matters anyway

Fermi was designed as much for computing as for graphics. Its CUDA features include ECC memory support, which matters in long scientific simulations where one flipped bit can spoil a result. It can run several kernels at the same time, it has a unified address space, its atomic operations are much faster, and its double-precision performance is far higher than before. The GeForce version is limited to one eighth of single-precision speed for double precision, about 168 GFLOPS against 1.35 TFLOPS single precision. The Tesla C2050 and C2070 compute cards, due later this year, will run double precision at half the single-precision rate.

## My view

As a gaming card, the GTX 480 is hard to recommend over the HD 5870 unless you want the very fastest single GPU and do not mind the noise and power bill. As a computing chip, it is a big step. For anyone writing CUDA code, caches and ECC turn the GPU from a clever trick into something closer to a general parallel processor. I suspect NVIDIA will be judged on that second role in the long run, not on this year's benchmarks.

## Afterwards

The Tesla C2050 and C2070 launched in 2010, and Fermi-based Tesla cards spread quickly in supercomputers. The Tianhe-1A, ranked first on the TOP500 list in November 2010, used 7,168 Tesla M2050 GPUs. The GTX 580 (November 2010, $499) was a refined Fermi with all 512 cores enabled and better cooling. In 2012 Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton trained AlexNet on two GTX 580 cards with 3 GB of memory each, in five to six days. Its result started the modern deep learning era and made consumer GPUs the standard hardware for training neural networks.

**Sources:** [NVIDIA GeForce GTX 480 - GF100 Has Landed (Techgage)](https://techgage.com/article/nvidia_geforce_gtx_480_-_gf100_has_landed/), [NVIDIA's GeForce GTX 480 Finally Unleashed (HEXUS)](https://hexus.net/tech/reviews/graphics/24000-nvidias-geforce-gtx-480-finally-unleashed-reviewed-rated/?page=2), [NVIDIA GeForce GTX 480: GF100 Has Landed (HotHardware)](https://hothardware.com/reviews/nvidia-geforce-gtx-480-gf100-has-landed?page=17), [ImageNet Classification with Deep Convolutional Neural Networks (Communications of the ACM)](https://cacm.acm.org/research/imagenet-classification-with-deep-convolutional-neural-networks)
