---
title: Google Introduces Stadia
excerpt: "Google's Stadia cloud gaming service, announced in 2019, ran into latency limits and missing features and shut down in January 2023; the post explains why."
date: 2019-03-19
permalink: /posts/2019/03/google-introduces-stadia/
tags:
  - technology
  - computing-history
  - history
---

Google announced Stadia at GDC in March 2019, promising a cloud gaming service that would stream games running on data-center hardware directly to Chrome browsers, Chromecast Ultras, and Pixel phones.

Stadia's custom AMD GPU delivered 10.7 TFLOPS of compute — between a PlayStation 4 Pro (4.2 TFLOPS) and an Xbox One X (6 TFLOPS), though Google emphasized that a rack-scale system could dynamically allocate more GPU resources for a single player. The fundamental physics problem was latency: a controller input had to travel to a Google data center, the game had to simulate and render the frame, and the encoded video had to travel back before the next input arrived. At 60fps, the entire round trip budget was 16.7ms — achievable only for players close to a data center on low-latency fiber connections, which excluded most of Stadia's potential market.

## Afterwards

The platform launched on November 19, 2019 in 14 countries with a Founder's Edition bundle ($129) containing a Stadia Controller, a Chromecast Ultra, and three months of Stadia Pro ($9.99/month), which offered 4K/60fps streaming and a rotating selection of free games. A free tier at 1080p/60fps was announced but not released until April 2020. Google shut Stadia down on January 18, 2023, refunding hardware purchases and game library credits. The failure was not purely technical: the service launched without YouTube integration that had been part of its reveal, lacked exclusive titles, and offered no offline play. Microsoft xCloud (now Xbox Cloud Gaming), NVIDIA GeForce Now, and Amazon Luna continued operating cloud streaming as supplementary services for players with existing game libraries, rather than as primary gaming platforms, which proved the more viable model.

**Sources:** [Stadia: a new way to play (Google blog)](https://blog.google/products/stadia/stadia-a-new-way-to-play/), [Become a Stadia founder (Google blog)](https://blog.google/products/stadia/summer-announcement/)
