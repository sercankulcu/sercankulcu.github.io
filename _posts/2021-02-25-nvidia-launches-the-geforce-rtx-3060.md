---
title: NVIDIA Launches the GeForce RTX 3060
excerpt: "The $329 RTX 3060 shipped with 12 GB of memory and DLSS, but launched into a mining-driven GPU shortage. NVIDIA's mining limiter and the CMP cards are covered."
date: 2021-02-25
permalink: /posts/2021/02/nvidia-launches-the-geforce-rtx-3060/
tags:
  - hardware
  - computing
  - history
---

The GeForce RTX 3060 goes on sale today, February 25, 2021, at a suggested price of $329. NVIDIA announced it at CES in January as the card that would bring the RTX 30 series to the price range where most people actually buy graphics cards. On paper it does that. In practice, almost nobody will be able to buy one at that price.

## The card

The RTX 3060 uses the GA106 chip, made on Samsung's 8 nm process. It has 3,584 CUDA cores, which NVIDIA rates at about 13 shader TFLOPS, a boost clock around 1.78 GHz and a board power of 170 W. The surprising number is the memory: 12 GB of GDDR6 on a 192-bit bus. That is more than the RTX 3060 Ti ($399, December 2020), which has 8 GB, and even more than the RTX 3080's 10 GB.

The reason is partly technical. Memory capacity follows bus width: each 32-bit channel connects to one memory chip, and GDDR6 chips come in 1 GB and 2 GB sizes. A 192-bit bus has six channels, so the choice was between 6 GB and 12 GB. Six gigabytes already looks tight for new games at high texture settings, so NVIDIA went for twelve. The result is a mid-range card with a lot of memory, which is also useful for video editing, 3D work and training small machine learning models.

## Ray tracing and DLSS

Like the rest of the series, the card has second-generation RT cores for ray tracing and third-generation Tensor cores. The Tensor cores matter mostly because of DLSS 2.0, introduced in March 2020. DLSS renders the game at a lower resolution and uses a neural network, trained on high-resolution reference frames, to reconstruct a sharper image. At its "quality" setting, a game shown at 4K is rendered internally at 1440p. The faster settings start from a lower resolution still. In supported games such as Cyberpunk 2077, DLSS can roughly double the frame rate compared with native rendering, with an image that is often close to native.

For a card in this class, I think DLSS is the more important feature. Ray tracing is expensive, and on a mid-range GPU it is only playable because DLSS gives back the performance it costs.

## A launch into a shortage

The problem is not the card but the market. GPUs have been scarce since the RTX 30 series and AMD's RX 6000 series launched last autumn, and one big reason is cryptocurrency mining. Ethereum's price has more than doubled since the start of the year, and Ethereum can be mined efficiently on gaming GPUs. When a card can pay for itself in a few months, miners buy everything they can find. Retail stock disappeared within minutes of the launch, and resale listings are already far above the suggested price.

NVIDIA tried to respond before the launch. On February 18, the company announced two things:

- The RTX 3060 drivers detect the Ethereum mining algorithm and cut the hash rate by about half.
- A separate CMP (Cryptocurrency Mining Processor) line, starting with the 30HX, 40HX, 50HX and 90HX, is sold directly for mining. CMP cards have no display outputs, so they are useless for gaming and have less resale value.

NVIDIA says the limiter is protected by a check between the driver, the GPU and its firmware, and that it cannot simply be removed. It applies only to the RTX 3060, not to cards already sold.

## My view

I understand why NVIDIA did this, and I think the intention is fair. But I am sceptical that a software limiter will survive long. Miners have strong financial reasons to break it, and other cryptocurrencies use different algorithms that the limiter does not target. It also sets an uncomfortable precedent: the hardware you buy behaves differently depending on what software you run on it. If mining stays this profitable, the only real fix is more supply, and that will take time.

## Afterwards

Within weeks, NVIDIA accidentally published a developer driver that removed the limiter. Later drivers reinstated it, but the cat-and-mouse dynamic continued. The GPU shortage lasted into 2022.

**Sources:** [GeForce RTX 3060 (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/geforce-rtx-3060/), [GeForce RTX 3060 Out Now (NVIDIA)](https://www.nvidia.com/en-us/geforce/news/geforce-rtx-3060-out-now/), [GeForce Is Made for Gaming, CMP Is Made to Mine (NVIDIA Blog, February 18, 2021)](https://web.archive.org/web/20210218144433/https://blogs.nvidia.com/blog/2021/02/18/geforce-cmp/)
