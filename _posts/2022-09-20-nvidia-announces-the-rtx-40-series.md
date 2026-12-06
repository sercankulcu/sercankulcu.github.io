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

NVIDIA announced the GeForce RTX 40 series today at its GTC keynote. Three cards were shown: the RTX 4090 at $1,599, arriving on October 12, and two cards both called RTX 4080, a 16 GB model at $1,199 and a 12 GB model at $899, due in November. All use the new Ada Lovelace architecture, built on TSMC's 4N process, a customised version of its 5 nm node.

The timing is unusual. Five days ago Ethereum completed the Merge and stopped using proof-of-work, so GPU mining, which drove the shortage of the last two years, is effectively over. Cards from mining farms are expected to reach the second-hand market, and shops still hold a lot of new RTX 30 stock. Four days ago EVGA, one of NVIDIA's best-known board partners, said it would stop making graphics cards, partly because of how NVIDIA treats its partners. So NVIDIA launches its new generation into a market that is suddenly full of cheaper alternatives.

## The chips

The RTX 4090 uses the AD102 chip with 76.3 billion transistors, more than two and a half times the 28.3 billion of the RTX 3090 Ti's GA102 on Samsung 8N. It has 16,384 CUDA cores and 24 GB of GDDR6X. Ada's third-generation RT cores double the rate of ray-triangle intersection tests compared with Ampere, and its fourth-generation Tensor cores add support for 8-bit floating point (FP8). A new feature called Shader Execution Reordering lets the GPU regroup ray-tracing work on the fly, so that threads doing similar work run together.

The two "4080" cards are where the trouble starts. The 16 GB model uses the AD103 chip with 9,728 CUDA cores; the 12 GB model uses a smaller chip, AD104, with 7,680 cores and a narrower 192-bit memory bus. These are not the same card with different memory. In earlier generations the 12 GB card would have been called a 4070, and many reviewers already say so. Giving it the 4080 name makes the $899 price look more reasonable than it is.

## DLSS 3 and frame generation

The headline feature is DLSS 3. Earlier versions of DLSS render a frame at a lower resolution and upscale it with a neural network. DLSS 3 keeps that and adds Frame Generation: the GPU's optical flow accelerator compares two rendered frames, and a network running on the Tensor cores creates an extra frame between them. NVIDIA's own demos show frame rates two to four times higher than on the RTX 3090 Ti, and it says more than 35 games and applications will support it.

There is a cost. A generated frame is not produced by the game engine, so it does not react to your input. To create a frame between two real ones, the GPU must also wait for the second real frame, which adds delay. NVIDIA pairs DLSS 3 with its Reflex low-latency technology to hide part of this. The frame rate counter will go up much more than the responsiveness of the game, and benchmark charts will need to say clearly which kind of frames they are counting.

## Power

The RTX 4090 is rated at 450 W, up from 350 W for the RTX 3090, and it uses the 16-pin 12VHPWR connector that first appeared on the RTX 3090 Ti. Most power supplies do not have this plug yet, so cards come with an adapter that joins several 8-pin cables. Efficiency per watt is clearly better than Ampere, but NVIDIA has chosen to spend that gain on more performance rather than lower power.

My view: the 4090 looks like a genuine jump, and the engineering in Ada is impressive. The rest of the line-up is a pricing story. A $1,199 RTX 4080 is $500 more than the RTX 3080 cost at launch, and calling a different chip "4080 12 GB" feels like marketing at the buyer's expense. I would wait for independent reviews, and for AMD's RDNA 3 announcement in November.

## Afterwards

The RTX 4090 launched on October 12 at $1,599. The 12 GB "4080" was withdrawn after public backlash over the naming. The 16 GB RTX 4080 launched on November 16 at $1,199. Some early 12VHPWR connectors melted, which led to many user reports and investigations; NVIDIA later said the main cause was plugs that had not been fully inserted, although tight bending near the plug was also discussed as a factor. AMD's RX 7900 XTX, released in December 2022 at $999, offered competitive performance to the RTX 4080 at lower cost but without DLSS 3, which remained exclusive to NVIDIA hardware. In January 2023, the 12 GB model was re-released as the RTX 4070 Ti at $799.

**Sources:** [GeForce RTX 40 Series Graphics Cards Announcements (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/rtx-40-series-graphics-cards-announcements/)
