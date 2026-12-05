---
title: Apple Introduces the A15 Bionic
excerpt: "Apple's A15 Bionic (2021): 5nm design, CPU and Neural Engine figures, 4-core vs 5-core GPU segmentation, and how Cinematic Mode used heterogeneous compute."
date: 2021-09-15
permalink: /posts/2021/09/apple-introduces-the-a15-bionic/
tags:
  - hardware
  - computing
  - history
---

Apple announced the A15 Bionic on September 14, 2021, together with the iPhone 13 lineup: iPhone 13 mini ($699), iPhone 13 ($799), iPhone 13 Pro ($999) and iPhone 13 Pro Max ($1,099). The same chip also goes into the new iPad mini, announced at the same event.

The A15 is a 5nm chip with 15 billion transistors, up from 11.8 billion in last year's A14. The CPU again has two high-performance cores and four efficiency cores, and the Neural Engine again has 16 cores, now rated at 15.8 trillion operations per second against the A14's 11 trillion.

## An unusual way to present a chip

Apple did something different this year: it did not compare the A15 with the A14. Instead, every performance claim was against "the competition". Apple says the CPU is up to 50% faster than the leading competitor, and the GPU up to 30% or 50% faster, depending on the version.

That choice tells us something. If the year-over-year CPU gain had been large, Apple would most likely have shown it. A fair guess is that the CPU improvement over the A14 is modest this year, and that most of the extra transistors went to the GPU, the Neural Engine, the image signal processor and the media engines. Independent benchmarks will show soon whether that guess is right. Even with a small step, though, Apple starts from far ahead of the Android chips.

## Two GPUs, one chip name

The "30% or 50%" depends on which iPhone you buy. The iPhone 13 and 13 mini get a 4-core GPU; the 13 Pro and Pro Max get a 5-core GPU. This is the first time Apple has split the same iPhone chip into two GPU versions to separate standard and Pro models. Apple did something similar last year with the M1, where the cheapest MacBook Air had one GPU core disabled.

From an engineering point of view this makes sense. A large chip made on a new process will have some units with defects. Selling chips with one GPU core turned off uses more of each wafer. From a marketing point of view, it gives the Pro phones a measurable difference that comes from the chip itself.

The Pro models also get two features that need that extra headroom. ProMotion brings an adaptive refresh rate from 10 Hz up to 120 Hz to the iPhone for the first time; Android flagships have had high refresh rates for a while, but the low end of the range matters for battery life. And Apple promised ProRes video recording in a later software update this year. On the 128 GB Pro models ProRes will be limited to 1080p at 30 fps; 4K needs a model with more storage, because ProRes files are very large.

## Cinematic mode

The feature that shows the A15's design best is Cinematic mode, available on all four phones. It records video with a shallow depth of field, like a film camera with a fast lens, and it can move the focus automatically from one person to another, for example when someone turns their head or a new person enters the frame. The focus can even be changed after recording, in the Photos app.

This is not a job for one processor. The image signal processor handles the camera data, the Neural Engine finds people and estimates depth, the GPU renders the blur, and the video encoder writes the result in Dolby Vision HDR, all frame by frame while you are recording. Apple did not publish how the work is divided, but the feature only works because these units sit on one chip and share memory. The CPU core count, which gets most of the attention in reviews, is a small part of this story.

## My take

The A15 looks like a year of balance rather than a big jump. That is fine. The interesting trend is that the iPhone's main selling points, the camera and video features, now depend more on the specialised blocks than on the CPU. Apple seems to be designing the chip around the features it wants to sell, and the features around the chip it can build.

## Afterwards

The A15 went on to power the third-generation iPhone SE (March 2022) and the third-generation Apple TV 4K (November 2022). In September 2022 Apple reused it in the iPhone 14, while the iPhone 14 Pro models got the new A16 Bionic. It was the first time Apple's standard and Pro iPhones used different chip generations.

**Sources:** [Apple introduces iPhone 13 and iPhone 13 mini (Apple Newsroom)](https://www.apple.com/newsroom/2021/09/apple-introduces-iphone-13-and-iphone-13-mini/)
