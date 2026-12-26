---
title: Apple Introduces the A12 Bionic
excerpt: "Apple's A12 Bionic: TSMC 7nm, Vortex and Tempest cores, an eight-core Neural Engine, Core ML and Smart HDR, and the shift to heterogeneous smartphone chips."
date: 2018-09-15
permalink: /posts/2018/09/apple-introduces-the-a12-bionic/
tags:
  - hardware
  - computing
  - history
---

On September 12, Apple introduced three new iPhones: the iPhone XS ($999), the XS Max ($1,099) and the cheaper iPhone XR ($749, shipping on October 26). The phones look much like last year's iPhone X. The more interesting part is the chip inside all three, the A12 Bionic.

## A 7 nm chip in a phone

The A12 is made by TSMC on its first-generation 7 nm process and contains about 6.9 billion transistors. Huawei announced its own 7 nm chip, the Kirin 980, at IFA in Berlin two weeks earlier and called it the first, but the iPhone XS goes on sale on September 21, so Apple's chip will be in customers' hands first. A smaller process allows more transistors in the same area and lower power at the same speed, and on a phone the second point matters more.

The CPU keeps the arrangement of last year's A11 Bionic: two high-performance cores (2.49 GHz in the first benchmark listings) and four efficiency cores. It is the same idea as ARM's big.LITTLE. Light work, such as scrolling a page, runs on the small cores, and the large cores wake up only when needed. Apple says the performance cores are up to 15% faster than last year's and the efficiency cores use up to 50% less power. The four-core GPU, Apple's own design, is said to be up to 50% faster than the A11's.

## The Neural Engine

The biggest jump is in the Neural Engine, the block designed for neural-network calculations. Last year's A11 had a two-core version rated at 600 billion operations per second, one of the first such units in a phone, alongside Huawei's Kirin 970. The A12's version has eight cores and is rated at 5 trillion operations per second. Apple says Core ML models run up to nine times faster than on the A11, using as little as one-tenth of the energy.

Core ML, introduced at WWDC 2017, is how apps reach this hardware. Developers bring a trained model, and the framework decides whether to run it on the CPU, the GPU or the Neural Engine. Core ML 2, part of iOS 12, adds batch prediction and model quantization down to as little as one bit per weight, which makes models much smaller. Alongside it, Apple released Create ML, a separate tool for training simple models on a Mac. The point of all this is on-device inference: recognizing an image or a phrase without sending it to a server, which is faster and keeps the data on the phone.

The camera is the clearest example. The new Smart HDR feature captures several frames at different exposures and merges them. The Neural Engine helps by recognizing parts of the scene, such as faces, sky and dark areas, so that each can be treated differently instead of applying one adjustment to the whole picture.

## A collection of specialists

Looking at the A12 as a list of parts tells you where phone chips are going. Besides the CPU, GPU and Neural Engine, the die holds an image signal processor, video encode and decode hardware for H.264 and HEVC, the Secure Enclave that protects Face ID data and keys, a display engine and the memory controllers. Apple's frameworks (AVFoundation for video, ARKit for augmented reality, Core ML for models) decide which block does the work, so developers rarely deal with the hardware directly.

For many tasks, the speed of the CPU is no longer the main question. The question is whether there is a dedicated block for the job and whether software can use it.

## My view

Apple's numbers are its own and will need independent tests. Still, I find the direction convincing. The phone is turning into a small heterogeneous computer, and the company that designs both the chip and the operating system can move faster here than anyone who has to coordinate between separate companies. The weakness is that this hardware is reachable only through Apple's frameworks, so its usefulness depends on how open Apple chooses to make them.

## Afterwards

Reviews in October used Apple's internal names for the two core types, Vortex and Tempest. Qualcomm's Snapdragon 855 also used TSMC's 7nm process, but it was announced in December 2018, and Samsung's own 7nm process reached phones in August 2019 with the Exynos 9825.

**Sources:** [iPhone XS and iPhone XS Max bring the best and biggest displays to iPhone (Apple Newsroom)](https://www.apple.com/newsroom/2018/09/iphone-xs-and-iphone-xs-max-bring-the-best-and-biggest-displays-to-iphone/), [iPhone XS has 4GB of RAM, 2.49 GHz A12 chip according to benchmarks (AppleInsider)](https://appleinsider.com/articles/18/09/13/iphone-xs-has-4gb-of-ram-249-ghz-a12-chip-according-to-benchmarks), [Samsung Announces the Exynos 9825 SoC (AnandTech)](https://www.anandtech.com/show/14645)
