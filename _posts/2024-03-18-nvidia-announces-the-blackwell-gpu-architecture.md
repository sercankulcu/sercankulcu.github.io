---
title: NVIDIA Announces the Blackwell GPU Architecture
excerpt: "NVIDIA's Blackwell at GTC 2024: the B200's dual-die design, FP4 Transformer Engine, NVLink 5, and the rack-scale GB200 NVL72 with liquid cooling."
date: 2024-03-18
permalink: /posts/2024/03/nvidia-announces-the-blackwell-gpu-architecture/
tags:
  - hardware
  - computing
  - history
---

GTC was an in-person event again this year, and Jensen Huang used a full arena in San Jose on March 18, 2024 to announce Blackwell, the successor to the Hopper architecture behind the H100. The name honours David Blackwell, a mathematician who worked in game theory and statistics and was the first Black scholar inducted into the US National Academy of Sciences.

The context is unusual. The H100 has been the most wanted chip in the industry for a year, with long waiting lists and prices far above any normal GPU. So Blackwell is not only a product launch. It is a message to every cloud provider and AI lab about what they should be planning to buy next.

## Two dies acting as one

The flagship B200 is built from two large dies joined by a 10 TB/s chip-to-chip link, so that software sees a single GPU. Together they hold 208 billion transistors on TSMC's custom 4NP process, compared with 80 billion on the H100. NVIDIA went this way because a single die cannot grow much larger: chips are limited by the maximum area a lithography machine can expose at once. If you want more transistors on the same process, you have to join dies, and the hard part is making the join fast enough to be invisible.

Each B200 carries 192 GB of HBM3e memory with 8 TB/s of bandwidth, against 80 GB and 3.35 TB/s on the H100 SXM. For large language models, memory size and bandwidth often matter as much as raw arithmetic, because the weights have to be streamed through the chip for every generated token.

## The FP4 number needs care

NVIDIA quotes 20 petaFLOPS of AI performance for the B200, against roughly 4 petaFLOPS for the H100. But the B200 figure is for FP4, a new 4-bit floating-point format, while the H100 figure is for FP8. Halving the number of bits roughly doubles throughput on the same hardware, so a fair same-precision comparison gives about 2.5 times, not five.

The second-generation Transformer Engine is what makes FP4 usable. Like the first one in Hopper, it tracks the range of values in each part of the model and scales them so that low-precision numbers lose as little information as possible. NVIDIA says this doubles the compute and the model size it can support. Whether 4-bit inference keeps enough accuracy will depend on the model, and we will only know once people run their own tests.

## The rack is the product

The most interesting part of the keynote was not the chip. It was the GB200 NVL72, a full liquid-cooled rack with 36 Grace CPUs and 72 Blackwell GPUs. Fifth-generation NVLink gives each GPU 1.8 TB/s of bidirectional bandwidth, and the NVLink switches connect all 72 GPUs so that they behave like one very large GPU with 1.4 exaflops of AI performance and, by NVIDIA's count, 30 TB of fast memory. The NVLink domain can grow to 576 GPUs.

NVIDIA claims up to 30 times the LLM inference performance of the same number of H100s, and up to 25 times lower cost and energy. Huang's training example was a 1.8-trillion-parameter mixture-of-experts model: about 8,000 Hopper GPUs drawing 15 MW for 90 days, or 2,000 Blackwell GPUs drawing 4 MW for the same time. These are vendor numbers for chosen workloads, but the direction is clear.

The cost of this density is power. A rack like this is expected to draw around 120 kW, many times what a traditional data-centre rack was designed for, and it cannot be air-cooled. Many existing data centres will need new cooling and power just to install it.

AWS, Dell, Google, Meta, Microsoft, OpenAI, Oracle, Tesla and xAI were all named as expected adopters, and NVIDIA said partner products would be available later in 2024.

## My view

The FP4 headline is marketing, and I would ignore it when comparing generations. What I find more important is the shift in what NVIDIA sells. It used to sell chips; now it sells racks, switches, cables and software as one system, and the competition has to match all of it, not just the GPU. That is a strong position, and also a sign of how expensive frontier AI is becoming in electricity, not only in money.

**Sources:** [NVIDIA Blackwell Platform Arrives to Power a New Era of Computing](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing), [GTC Wrap-Up (NVIDIA blog)](https://blogs.nvidia.com/blog/2024-gtc-keynote/), [TechCrunch on the GTC 2024 keynote](https://techcrunch.com/2024/03/19/nvidia-keynote-gtc-2024/)
