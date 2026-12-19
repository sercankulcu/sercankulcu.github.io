---
title: Google Introduces the Tensor Processing Unit
excerpt: "Google's 2016 Tensor Processing Unit: a 256x256 systolic array for neural-network inference, its performance claims, and how TPU v2 and v3 pushed rivals."
date: 2016-05-18
permalink: /posts/2016/05/google-introduces-the-tensor-processing-unit/
tags:
  - technology
  - computing-history
  - history
---

At Google I/O today, May 18, 2016, Google announced that it has built its own chip for machine learning, the Tensor Processing Unit (TPU). The surprise was not only the chip but the timing: Google says TPUs have been running inside its data centers for more than a year.

## What Google said

The details are few, so it is worth listing exactly what was announced:

- The TPU is a custom ASIC, a chip designed for one job, built for machine learning and tailored for TensorFlow.
- Google claims it delivers "an order of magnitude" better performance per watt for machine learning than the alternatives, which it compares to jumping about seven years ahead, or three generations of Moore's Law.
- It gets there partly by using reduced precision. Neural networks tolerate less exact arithmetic than scientific computing does, so each operation needs fewer transistors and more operations fit on the chip.
- A TPU board fits into a hard disk drive slot in Google's server racks.
- The team had the chips running real applications in data centers within 22 days of first tested silicon.
- TPUs already serve RankBrain, which helps rank search results, and Street View, and they powered AlphaGo in its March match against Lee Sedol.

Google did not publish the chip's architecture, clock speed, process node or benchmark numbers. It did not say whether the TPU is used for training networks or only for running trained ones.

## Why build a chip at all

Today most deep learning runs on GPUs, and Nvidia dominates. Only last month Nvidia announced the Tesla P100, its new data center GPU for deep learning. GPUs are good at this work because neural networks are mostly large matrix multiplications, and GPUs have thousands of simple arithmetic units. But a GPU is still a general design, with features for graphics and for high-precision computing that a neural network does not need.

Google's situation is unusual. It runs neural networks for search, speech, photos and translation for over a billion users, so even a small saving per request multiplies into a large saving in power and hardware. At that scale, the high fixed cost of designing a chip can pay off. Most companies cannot make that calculation work, which is why custom chips have so far been rare outside the largest firms.

The reduced precision point is the most interesting technical hint. My guess is that the TPU is aimed mainly at inference, serving answers from trained models, where 8-bit arithmetic is often good enough, while training still needs more precise floating point. But Google has not said this, and it is only a guess.

## My view

I am cautious about the numbers. "An order of magnitude better performance per watt" against what, on which workload, at what batch size? Without a paper, the claim cannot be checked. Still, the announcement shows something important about the direction of computing. For decades, general-purpose processors got faster every year, and special chips rarely made sense. Now that this progress is slowing, specialised hardware for the most common workloads looks attractive again. If Google is right, the most important machine-learning hardware of the next few years may not be sold in shops at all.

## Afterwards

Google published the details in an ISCA paper in 2017. The first TPU was an inference-only chip built on a 28 nm process, using about 40 watts when busy and connected to the host over PCIe. Its core was a 256×256 systolic array of 8-bit multiply-accumulate units, 65,536 in total, reaching 92 tera-operations per second. Data flowed through the array in waves, with weights fed from 8 GiB of off-chip DRAM and 28 MiB of on-chip memory, which reduced repeated memory fetches. On Google's own inference workloads, the paper reported the TPU as 15–30 times faster than contemporary Haswell CPUs and NVIDIA K80 GPUs and 30–80 times better in performance per watt, though these were workloads Google had chosen. TPU v2, announced in May 2017, added floating-point support for training, reached 180 TFLOPS per board with 64 GB of high-bandwidth memory, and became available to outside users as Cloud TPU. TPU v3 (May 2018) reached 420 TFLOPS per board and used liquid cooling. Other companies built their own accelerators in the same period: Intel bought Nervana in August 2016, Microsoft announced Project Brainwave on FPGAs in 2017, and Amazon announced Inferentia in 2018. By then, custom machine-learning silicon was common among the large cloud providers.

**Sources:** [Google supercharges machine learning tasks with TPU custom chip (Google Cloud Blog)](https://cloud.google.com/blog/products/ai-machine-learning/google-supercharges-machine-learning-tasks-with-custom-chip), [In-Datacenter Performance Analysis of a Tensor Processing Unit (Jouppi et al., ISCA 2017)](https://arxiv.org/abs/1704.04760), [Build and train machine learning models on our new Google Cloud TPUs (Google Blog)](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-offer-tpus-machine-learning/)
