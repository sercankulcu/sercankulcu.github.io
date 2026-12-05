---
title: NVIDIA Becomes Central to the AI Infrastructure Boom
excerpt: "Why NVIDIA became central to AI in 2024: H100 and Blackwell hardware, the CUDA software ecosystem, and the power and cooling engineering behind the moat."
date: 2024-11-15
permalink: /posts/2024/11/nvidia-becomes-central-to-the-ai-infrastructure-boom/
tags:
  - hardware
  - computing
  - history
---

Two years ago, NVIDIA was best known as a graphics card company that also sold chips to data centres. In the quarter that ended in October 2022, a month before ChatGPT appeared, its data-centre business made $3.8 billion. In the quarter that ended in July 2024, the same business made $26.3 billion. In June this year NVIDIA's market value briefly passed $3.3 trillion, and for a short time it was the most valuable company in the world.

Numbers like these are easy to repeat and hard to understand. So here is my attempt to explain, without too much jargon, why almost every large AI project today runs on NVIDIA hardware.

## The chip

Training a large language model means doing an enormous number of matrix multiplications, over and over, for weeks. NVIDIA's H100 GPU, launched in 2022, has become the standard tool for this. It has 80 GB of very fast memory (HBM3) next to the chip and can do close to a thousand trillion operations per second at the precision used in training, at a power draw of up to 700 W. When AI labs talk about the size of their clusters, they usually count H100s, the way people once counted servers.

The successor family is already here. The H200, announced in November 2023, uses the same compute design but has 141 GB of faster memory. That matters because answering questions with a trained model (inference) is often limited by how fast the weights can be read from memory, not by raw compute. NVIDIA says the H200 almost doubles inference speed on some large models. The next generation, Blackwell, was announced in March 2024 and is expected to ship in large volume from around the end of this year.

## Many chips acting as one

A single GPU is not enough for a frontier model. Thousands of them must work together, and they spend a lot of their time exchanging data. This is where NVIDIA's lead becomes wider than the chip.

Inside a server, NVIDIA's NVLink connects eight H100s at around 900 GB/s per GPU, many times faster than a normal PCIe slot. Between servers, the usual choice is InfiniBand networking, made by Mellanox, a company NVIDIA bought in 2020 for $6.9 billion. So NVIDIA sells not just the processors but also the connections between them.

Blackwell takes this further. The GB200 NVL72 is a full rack with 72 Blackwell GPUs and 36 Grace CPUs, all connected by NVLink so that they can act like one very large GPU. NVIDIA rates it at 1.44 exaflops at the low FP4 precision used for inference. Such a rack is reported to draw around 120 kW, which is far more than most existing data centres can cool with air. It needs liquid cooling, and in practice new buildings.

## The software

The part that is hardest to copy is CUDA, NVIDIA's programming platform, first released in 2007. CUDA itself is just a way to write programs for the GPU. Around it, though, there is a large set of tuned libraries: cuBLAS for matrix math, cuDNN for neural network layers, NCCL for moving data between GPUs, and TensorRT-LLM for fast inference. Frameworks like PyTorch are built and tested first on this stack.

A competitor therefore has to match not only the hardware but also years of software tuning. AMD's MI300X, launched in December 2023, has 192 GB of memory and is a serious option for inference; Microsoft is using it in Azure. The big cloud companies are also building their own chips: Google's TPU v5p, Amazon's Trainium2 and Microsoft's Maia 100 were all announced in late 2023. These can be very efficient for the work their owners care about, but each one asks developers to leave some of the CUDA world behind.

## My view

I do not think NVIDIA's position comes from one great product. It comes from a full stack that it built slowly, long before anyone was talking about an AI boom: chips, networking, racks and, most of all, software. That is what makes it hard to replace in the short term.

But the same numbers that make NVIDIA strong also invite competition. When one supplier takes such a large share of everyone's budget, every big customer has a strong reason to build or buy an alternative. The cooling and power problems are also real limits. I expect the next few years to be less about who has the fastest chip and more about who can supply complete, efficient systems, and about how much electricity the world is willing to give to AI.

**Sources:** [NVIDIA H100 Tensor Core GPU](https://www.nvidia.com/en-us/data-center/h100/), [NVIDIA Supercharges Hopper (H200)](https://nvidianews.nvidia.com/news/nvidia-supercharges-hopper-the-worlds-leading-ai-computing-platform), [NVIDIA Blackwell Platform Arrives](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing)
