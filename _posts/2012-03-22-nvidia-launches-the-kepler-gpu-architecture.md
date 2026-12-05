---
title: NVIDIA Launches the Kepler GPU Architecture
excerpt: "NVIDIA's 2012 Kepler GPUs, led by the GTX 680: SMX cores, GPU Boost and Dynamic Parallelism, and Kepler's early role in the deep-learning boom."
date: 2012-03-22
permalink: /posts/2012/03/nvidia-launches-the-kepler-gpu-architecture/
tags:
  - hardware
  - computing
  - history
---

NVIDIA launched the Kepler architecture on March 22, 2012 with the GeForce GTX 680 at $499. The GK104 die at the heart of the GTX 680 contained 3.54 billion transistors on a 28nm TSMC process, delivering 3.09 TFLOPS of single-precision compute. The GTX 680 matched or outperformed AMD's Radeon HD 7970 (launched January 2012 at $549) in most games while drawing significantly less power — 195W vs. 250W under load. NVIDIA followed with the GTX 670 in May 2012 at $399, using a cut-down GK104 that offered most of the GTX 680's performance at lower cost.

Kepler replaced Fermi's 32-core SMs with 192-core SMX units, running the shaders at lower clock rates (1006 MHz base on GTX 680 vs. Fermi's 1544 MHz shader clock on GTX 580) while multiplying throughput via parallelism rather than raw clock speed. The architecture also introduced GPU Boost, which monitored power and temperature headroom and automatically raised GPU clock above the base frequency when conditions allowed — an approach similar to the Turbo Boost that Intel CPUs already used. NVIDIA's Kepler compute cards (K20, K40) used the GK110 die with 7.08 billion transistors and Dynamic Parallelism, which allowed a GPU kernel to launch child kernels from the GPU itself, enabling recursive algorithms and adaptive mesh refinement without stalling the device to return control to the CPU.

In 2012, GPU computing was gaining traction beyond graphics: the ImageNet 2012 competition was won in September by Alex Krizhevsky and Geoffrey Hinton using a convolutional neural network trained on two GTX 580s, demonstrating a 10.9 percentage-point accuracy advantage over the next best entry and effectively launching the modern deep-learning era. Kepler's GK110 became the GPU of choice for early deep-learning research through 2013–2014, before NVIDIA began explicitly targeting the market with the K80 and the CUDA deep neural network library (cuDNN) released in 2014.

**Sources:** [NVIDIA Launches First GeForce GPUs Based on Next-Generation Kepler Architecture](https://nvidianews.nvidia.com/news/nvidia-launches-first-geforce-gpus-based-on-next-generation-kepler-architecture)
