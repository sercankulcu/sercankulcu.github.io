---
title: Microsoft Introduces the Maia 200 AI Accelerator
excerpt: "Microsoft's Maia 200 AI accelerator: 3nm process, 216 GB of HBM3e, memory bandwidth against NVIDIA's H100 and H200, and its role in Azure."
date: 2026-01-26
permalink: /posts/2026/01/microsoft-introduces-the-maia-200-ai-accelerator/
tags:
  - hardware
  - computing
  - history
---

Microsoft introduced Maia 200 on January 26, 2026, its second in-house AI accelerator. The first, Maia 100, was announced at Ignite in November 2023 and was only used on a small scale for Microsoft's own services. Maia 200 is different in one important way: Microsoft says it is already deployed in an Azure data center, where it will serve real models.

## The chip

Maia 200 is made on TSMC's 3 nm process and has more than 140 billion transistors. The headline numbers are:

- **Memory:** 216 GB of HBM3e with about 7 TB/s of bandwidth, plus 272 MB of SRAM on the chip.
- **Compute:** more than 10 petaFLOPS at FP4 and more than 5 petaFLOPS at FP8.
- **Power:** a 750 W envelope for the chip.

For comparison, NVIDIA's H100 SXM has 3.35 TB/s of memory bandwidth and the H200 has 4.8 TB/s, so Maia 200 has about twice the bandwidth of the H100 and roughly 45% more than the H200. NVIDIA's current Blackwell B200 is in the same range as Maia, at about 8 TB/s. Microsoft itself chose to compare with the other cloud companies: it claims three times the FP4 performance of Amazon's third-generation Trainium and higher FP8 performance than Google's seventh-generation TPU. It also claims 30% better performance per dollar than the latest hardware in its current fleet.

## Why memory bandwidth comes first

Microsoft calls Maia 200 an accelerator "built for inference", and the design follows from that. When a large language model generates text, it produces one token at a time, and for each step it must read a large part of its weights from memory. With small batches, the arithmetic units spend much of their time waiting for data. So the speed of token generation depends more on memory bandwidth than on raw FLOPS. Training is different: it works on large batches and can keep the compute units busy.

That is why Maia 200 puts so much into HBM capacity and bandwidth, and why it focuses on low-precision formats such as FP4 and FP8, which halve or quarter the bytes that must be moved for each weight compared with 16-bit formats. Low precision is acceptable for serving a trained model in a way it often is not for training one.

## Racks and networking

Microsoft did not build Maia 200 around NVIDIA's NVLink. It uses a two-tier scale-up network over standard Ethernet with its own transport layer. Each accelerator has 2.8 TB/s of bidirectional scale-up bandwidth, four chips in a tray are linked directly without a switch, and a cluster can grow to 6,144 accelerators. Using Ethernet means Microsoft can buy networking equipment from many vendors rather than one.

## Where it runs

The first Maia 200 systems are in Azure's US Central region near Des Moines, Iowa, with US West 3 near Phoenix next. Microsoft says they will serve several models, including OpenAI's GPT-5.2, and support Microsoft Foundry and Microsoft 365 Copilot. Its Superintelligence team will use them for synthetic data generation and reinforcement learning.

## Why build your own chip

The motivation is both economic and strategic. Microsoft spends enormous sums on NVIDIA GPUs to serve OpenAI's models and its own Copilot products, and for the last three years it has had to accept NVIDIA's prices, supply and schedule. A chip designed for its own inference workloads could lower the cost per token and give it some control over its hardware roadmap.

Microsoft is late to this. Google has used its own TPUs since 2015 and announced them in 2016. Amazon has offered Inferentia since 2019 and announced Trainium in 2020. Maia 100 left Microsoft clearly behind both.

## My view

The specifications are good, but the real news is the deployment. Many custom AI chips are announced and then quietly used for a few internal jobs. If Maia 200 really does serve GPT-5.2 and Copilot at scale, Microsoft will finally have joined Google and Amazon as a cloud company with a credible alternative to NVIDIA for inference. NVIDIA will still sell every GPU it makes for training; inference is where its share is most open to attack, and that is exactly where Microsoft aimed.

**Sources:** [Maia 200: The AI accelerator built for inference (Microsoft)](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/), [Azure Maia for the era of AI (Microsoft Azure blog, November 2023)](https://azure.microsoft.com/en-us/blog/azure-maia-for-the-era-of-ai-from-silicon-to-software-to-systems/)
