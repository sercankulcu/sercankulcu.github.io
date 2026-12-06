---
title: AMD Advancing AI 2026 Shows a Broader Accelerator Ecosystem
excerpt: "AMD's Advancing AI 2026: the Instinct MI455X, rack-scale systems, ROCm and the cloud partners backing a second source for AI accelerators."
date: 2026-07-23
permalink: /posts/2026/07/amd-advancing-ai-2026-shows-a-broader-accelerator-ecosystem/
tags:
  - hardware
  - computing
  - history
---

AMD held its Advancing AI 2026 event in San Francisco on July 23, 2026. The headline product was the Instinct MI455X accelerator, but the more important message was that AMD now sells a whole rack, not just a chip. Helios, which AMD first previewed at Advancing AI 2025 in June last year, is now in production: one rack holds 72 MI455X GPUs and 18 sixth-generation EPYC "Venice" CPUs, connected with AMD's Pensando networking and programmed through the ROCm software stack.

## Why a rack and not a chip

For large AI models, the unit that matters is no longer a single GPU. A frontier model is served across dozens of accelerators that must exchange data constantly, so the speed of the links between them, the memory attached to them and the software that splits the work count as much as the arithmetic inside each chip. NVIDIA understood this early and sells its systems as racks; its next one, Vera Rubin NVL72, also has 72 GPUs. Helios is AMD's direct answer, and the matching number is not a coincidence.

AMD's claim is that Helios delivers up to 30% more tokens per dollar than the Vera Rubin NVL72. It is worth reading the footnote before repeating that figure. It is an estimate from AMD's own labs, based on one workload (the Kimi K2 Thinking model with long inputs) and on a projected hourly price for each GPU. Neither rack was in wide use when the number was made, so it is a statement of intent, not a measured result. The comparison AMD chose is still telling: it competes on cost per unit of output, not on peak speed.

## The partners

The customer list was the strongest part of the event. Microsoft announced three days earlier that it will deploy Helios in Azure for frontier-model inference, with AMD shipping racks from the second half of 2026. Anthropic said it plans to deploy up to 2 gigawatts of MI455X GPUs in Helios racks and will work with AMD on using Claude to speed up ROCm development. OpenAI, which signed a 6-gigawatt agreement with AMD in October 2025, expects to bring Helios online from the fourth quarter of 2026. Meta is testing workloads on Helios racks, and Oracle is among the other cloud providers on the list.

These names matter because they are the companies that buy accelerators in the largest volumes and that most want a second supplier. When almost all AI compute comes from one vendor, that vendor sets the price and the delivery dates. Even a buyer that stays mostly with NVIDIA gains bargaining power if a credible alternative exists.

## The software gap

ROCm is still AMD's hardest problem. Most AI code has been written for CUDA, and code written for NVIDIA GPUs does not run on AMD hardware as it is. HIP, AMD's CUDA-like programming interface, makes porting possible but not free, and it does not cover every CUDA feature. AMD said PyTorch, Hugging Face, vLLM and SGLang already run on the MI455X, which covers the main frameworks for training and serving models. That is a real improvement on a few years ago, when missing libraries were the first complaint about AMD GPUs.

The pattern in the partner list shows where the gap still bites. Microsoft, Meta, OpenAI and Anthropic all have engineers who can tune kernels and fix problems in the stack. A university lab or a small company without a dedicated GPU software team has less reason to take that risk, and for them NVIDIA remains the default.

AMD also gave a roadmap: MI500 GPUs in 2027 and MI600 in 2028, each with its own Helios rack.

## My view

I think this is the first year in which AMD looks like a full second source for AI data centres rather than a cheaper option for a few brave customers. The hardware is competitive on paper and the buyers are real. Whether it lasts depends less on the next chip than on whether ROCm becomes something an ordinary developer can install and forget about, the way most people treat CUDA today.

**Sources:** [AAI 2026: AMD Delivers Full-Stack Compute for the Agentic AI Era (AMD)](https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era), [Microsoft to Deploy Next-Gen AMD Instinct and AMD EPYC Processors (AMD)](https://ir.amd.com/news-events/press-releases/detail/1291/microsoft-to-deploy-next-gen-amd-instinct-and-amd-epyc-processors-as-the-companies-expand-their-long-term-strategic-partnership)
