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

NVIDIA launched the Kepler architecture on March 22, 2012 with the GeForce GTX 680 at $499. Two years ago NVIDIA's answer to AMD was Fermi, a big, hot chip that arrived late; Kepler is the attempt to show that the company has learned to care about power as much as speed. On the first day of reviews, it looks like the attempt worked.

## The card

The GTX 680 is built on the GK104 chip: 3.54 billion transistors in a 294 mm² die, made on TSMC's 28 nm process. It has 1,536 CUDA cores, a 256-bit bus to 2 GB of GDDR5 memory running at 6 GT/s, and a rated board power of 195 W, low enough for two 6-pin power connectors instead of the 8-pin plug that high-end cards usually need. Peak single-precision throughput is about 3.09 TFLOPS. In most games it matches or beats AMD's Radeon HD 7970, which went on sale in January at $549 and is rated at 250 W.

## Wider and slower

The main architectural change is how the cores are organised. Fermi grouped its cores into streaming multiprocessors (SMs) of 32 and ran them on a separate shader clock at twice the main clock, 1544 MHz on the GTX 580. Kepler drops the double-speed shader clock and puts 192 cores in each new SMX unit; the GTX 680 has eight of them running at a 1006 MHz base clock. More cores at a lower clock is the classic way to buy performance per watt, because power rises steeply with frequency and voltage.

The second idea is GPU Boost. The card watches its own power draw and temperature, and when there is headroom it raises the clock above the base value, typically to around 1058 MHz and sometimes higher. Intel's Turbo Boost has done the same for CPUs for a few years. It also means that two identical cards in different cases may not run at exactly the same speed, which makes benchmarking slightly messier.

The launch brings smaller features too: a hardware H.264 encoder (NVENC) for recording and streaming, Adaptive VSync, which turns vertical sync off when the frame rate drops so that the game stutters less, a new anti-aliasing mode called TXAA, and support for up to four displays from one card. The card also uses PCI Express 3.0.

## The compute question

There is a catch for people who use GPUs for more than games. GK104 is a gaming chip. Most of its cores cannot do double-precision arithmetic, so its 64-bit throughput is only a small fraction of its 32-bit rate, and in several compute benchmarks the GTX 680 is no faster than the older GTX 580. That matters because GPUs are now serious scientific hardware. Last October Oak Ridge National Laboratory announced that it would turn its Jaguar supercomputer into Titan, with up to 18,000 Tesla GPUs based on Kepler in a second phase planned for 2012. Those chips will clearly not be GK104. NVIDIA has said little so far about the larger Kepler chip that compute customers are waiting for.

My view is that this is a sensible split. Gamers get a fast, quiet, efficient card now, and the people who need double precision will get a different chip later. It is the first time in a while that NVIDIA's gaming flagship has been the more efficient choice, and that alone makes this launch worth noticing.

## Afterwards

In May 2012, NVIDIA followed with the GTX 670 at $399, using a cut-down GK104 that offered most of the GTX 680's performance at lower cost. NVIDIA's Kepler compute cards (K20, K40) used the GK110 die with 7.08 billion transistors and Dynamic Parallelism, which allowed a GPU kernel to launch child kernels from the GPU itself, enabling recursive algorithms and adaptive mesh refinement without stalling the device to return control to the CPU. In September 2012, the ImageNet competition was won by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton using a convolutional neural network trained on two GTX 580s, with a 10.9 percentage-point accuracy advantage over the next best entry, effectively launching the modern deep-learning era. Kepler's GK110 became the GPU of choice for early deep-learning research through 2013–2014. In 2014, NVIDIA began explicitly targeting the market with the K80 and the CUDA deep neural network library (cuDNN).

**Sources:** [NVIDIA Launches First GeForce GPUs Based on Next-Generation Kepler Architecture](https://nvidianews.nvidia.com/news/nvidia-launches-first-geforce-gpus-based-on-next-generation-kepler-architecture), [GeForce 600 series (Wikipedia)](https://en.wikipedia.org/wiki/GeForce_600_series), [Oak Ridge National Lab Turns to NVIDIA Tesla GPUs (NVIDIA)](https://nvidianews.nvidia.com/news/oak-ridge-national-lab-turns-to-nvidia-tesla-gpus-to-deploy-world-s-leading-supercomputer)
