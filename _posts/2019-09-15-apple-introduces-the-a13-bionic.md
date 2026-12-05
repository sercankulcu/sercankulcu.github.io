---
title: Apple Introduces the A13 Bionic
excerpt: "Apple's A13 Bionic in the 2019 iPhone 11 line: 7nm N7P, faster CPU cores, power management, a eight-core Neural Engine and Deep Fusion computational photography."
date: 2019-09-15
permalink: /posts/2019/09/apple-introduces-the-a13-bionic/
tags:
  - hardware
  - computing
  - history
---

Apple introduced the A13 Bionic on September 10, 2019, inside three new phones: the iPhone 11 ($699), the iPhone 11 Pro ($999) and the iPhone 11 Pro Max ($1,099). Every year Apple's chip gets faster, so "faster" alone is not news. What was interesting in this year's presentation was how much of the time went to power instead of speed.

## The numbers

The A13 is made on TSMC's second-generation 7nm process (widely reported as N7P) and has about 8.5 billion transistors, up from 6.9 billion in last year's A12. The layout is familiar: two high-performance CPU cores, four efficiency cores, a four-core GPU and an eight-core Neural Engine.

Apple's claims, all compared with the A12:

- the two performance cores are up to 20% faster and use up to 30% less power;
- the four efficiency cores are up to 20% faster and use up to 40% less power;
- the GPU is up to 20% faster and uses up to 40% less power;
- the Neural Engine is up to 20% faster and uses up to 15% less power.

There is also something new inside the CPU: a pair of "machine learning accelerators" that speed up matrix multiplication. Apple says they make matrix operations up to six times faster and let the CPU reach more than one trillion operations per second.

## Why power was the headline

Notice that every line in that list has two numbers, and the power number is usually the bigger one. A phone is limited by heat and battery, not by peak speed. Most of the time it is doing light work: scrolling, messaging, playing music. If the efficiency cores can handle more of that at lower power, the big cores and the GPU can stay asleep longer.

Apple says it worked on power control across the whole chip, so blocks that are not in use can be slowed down or switched off at a fine level. The result shows up in the battery claims: Apple says the iPhone 11 Pro lasts up to four hours longer than the iPhone XS, and the Pro Max up to five hours longer than the XS Max. That is a large jump for one generation, and the chip is only part of it (the batteries are bigger too), but it shows where the engineering effort went.

The machine learning parts follow the same logic. A camera feature that runs on dedicated hardware can finish quickly and let everything else stay in a low-power state. Doing the same work on general CPU cores would cost more energy.

## The camera is the real customer

The clearest example is Deep Fusion, which Apple says will arrive in a software update this fall. Before you press the shutter, the camera is already capturing frames. Deep Fusion takes eight of those frames plus one longer exposure and uses the Neural Engine to merge them pixel by pixel, choosing the best detail and texture for each part of the image. It is aimed at medium and low light, where a single frame looks soft or noisy.

All three phones also get a new ultra-wide camera, and all of them get Night mode. The Pro models add a third, telephoto camera. In other words, the hardware cameras are only part of the story; much of what makes the photos better is processing done by the chip after capture.

## My take

Apple calls the A13 the fastest CPU and GPU in any smartphone. Independent tests will show how big the lead really is, but I am more interested in the shape of the design than in the lead. Apple is spending its transistor budget on efficiency and on specialised units for photos and machine learning, not only on bigger general-purpose cores. I expect other phone chip makers to follow the same path, because once a phone is "fast enough" for most tasks, battery life and camera quality are what people notice.

**Sources:** [iPhone 11 Pro and iPhone 11 Pro Max: the most powerful and advanced smartphones (Apple Newsroom)](https://www.apple.com/newsroom/2019/09/iphone-11-pro-and-iphone-11-pro-max-the-most-powerful-and-advanced-smartphones/), [More power with less: Apple's A13 Bionic is faster and more power efficient (AppleInsider)](https://appleinsider.com/articles/19/09/11/more-power-with-less-apples-a13-fusion-is-faster-and-more-power-efficient)
