---
title: NVIDIA Announces the RTX 40 Series
excerpt: "NVIDIA's RTX 40 series in 2022: Ada Lovelace, DLSS 3 Frame Generation, the withdrawn 12GB RTX 4080, 12VHPWR connector melting, and AMD's RX 7900 XTX answer."
date: 2022-09-20
permalink: /posts/2022/09/nvidia-announces-the-rtx-40-series/
tags:
  - hardware
  - computing
  - history
---

NVIDIA unveiled the GeForce RTX 40 series at a September 20, 2022 event, with the RTX 4090 and two versions of RTX 4080 (16GB and 12GB) announced. The RTX 4090 was priced at $1,599 and the 16GB RTX 4080 at $1,199. All used the Ada Lovelace architecture on TSMC's 4N process node (a customized version of 5nm). The RTX 4090 contained 76.3 billion transistors on the AD102 die, more than two and a half times the RTX 3090 Ti's 28.3 billion on Samsung 8N.

Ada's third-generation RT Cores doubled ray/triangle intersection throughput compared to Ampere; fourth-generation Tensor Cores added FP8 (8-bit floating point) support for faster DLSS inference. DLSS 3 introduced Frame Generation: the optical-flow accelerator analyzed motion vectors between two consecutive rendered frames and generated a synthetic intermediate frame using a neural network running on Tensor Cores. On an RTX 4090, Frame Generation could raise displayed frame rates from 60 fps to over 100 fps in CPU-bottlenecked scenarios at the cost of increased input latency because generated frames were not rendered from actual simulation state.

The RTX 4090's 450W TDP (up from 350W for the RTX 3090) required a 16-pin 12VHPWR connector. The power increase reflected NVIDIA's strategy of maximizing performance-per-generation by removing the watt ceiling rather than optimizing efficiency.

## Afterwards

The RTX 4090 launched on October 12 at $1,599. The 12GB "4080" was withdrawn after public backlash over the naming. The 16GB RTX 4080 launched on November 16 at $1,199. Early 12VHPWR adapters were prone to melting connectors when users bent them too sharply, leading to widespread user reports and a quiet revision of the adapter design. AMD's RX 7900 XTX, released in December 2022 at $999, offered competitive performance to the RTX 4080 at lower cost but without DLSS 3, which remained exclusive to NVIDIA hardware. In January 2023, the 12GB model was re-released as the RTX 4070 Ti at $799.

**Sources:** [GeForce RTX 40 Series Graphics Cards Announcements (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-graphics-cards-announcements/)
