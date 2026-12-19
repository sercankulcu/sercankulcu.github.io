---
title: Google Releases the Pixel 2
excerpt: "The Pixel 2 and Pixel 2 XL: a single-lens camera with dual-pixel Portrait Mode, HDR+ burst merging, and the Pixel Visual Core, Google's first custom image chip."
date: 2017-10-15
permalink: /posts/2017/10/google-releases-the-pixel-2/
tags:
  - hardware
  - software
  - technology-history
---

This autumn, the usual way to get a better phone camera is to add another camera. Apple's iPhone 8 Plus, released in September, has two 12 MP lenses (wide and telephoto), and Samsung's Galaxy Note 8 also has two. Google went the other way. The Pixel 2 and Pixel 2 XL, announced on October 4, 2017, have one rear camera, and Google says software will make up the difference.

## The phones

The Pixel 2 has a 5-inch 1080p OLED display and costs $649. The Pixel 2 XL has a 6-inch 2880×1440 pOLED display with thinner borders and costs $849. HTC builds the smaller phone and LG the larger one. Both use the Snapdragon 835 with 4 GB of RAM, are rated IP67 for water and dust, and have front-facing stereo speakers. Both drop the headphone jack, which Google kept on the first Pixel last year and even joked about when Apple removed it.

There are a few new software ideas. "Active Edge" lets you squeeze the sides of the phone to call the Assistant, a feature borrowed from HTC. "Now Playing" recognises songs playing nearby and shows the title on the lock screen, using an offline database on the phone rather than sending audio to Google. Google Lens, which identifies objects and text through the camera, appears first on these phones as a preview. Owners also get free unlimited Google Photos storage at original quality for pictures taken with the phone.

The HTC connection goes further than manufacturing. In September, Google agreed to pay HTC $1.1 billion to bring many of the engineers behind the Pixel into Google. It is a clear sign that Google wants to design its own hardware seriously, not just put its name on someone else's phone.

## One lens, and depth anyway

The camera is a 12.2 MP sensor with an f/1.8 lens and both optical and electronic stabilisation. The most interesting part is how it does Portrait Mode, the blurred-background effect that other phones produce by comparing images from two lenses.

The Pixel 2 uses a dual-pixel sensor. Each pixel is split into two halves, one seeing the scene slightly from the left and one slightly from the right. The difference between the two views is tiny, but it is enough to estimate rough depth, in the same way that two eyes judge distance. A neural network then separates the person from the background and decides what to blur. On the front camera, which lacks this sensor trick, Portrait Mode relies on the segmentation network alone.

HDR+ continues from the first Pixel. Instead of taking one picture, the camera captures a fast burst of short exposures, aligns them to remove hand shake, and merges them. Short exposures avoid blown highlights, and merging many of them reduces noise in the shadows. The result is a photo with more range than a single frame can hold.

DxOMark, the camera testing lab, gave the Pixel 2 a score of 98, the highest it has given a phone, ahead of the iPhone 8 Plus at 94. Reviews of the phones themselves are not out yet, so it is too early to say how they do in daily use.

## Why it matters

Google's bet is that a strong software team can beat extra hardware. Two lenses cost money and space, and the telephoto lens on the iPhone does give real optical zoom, which the Pixel cannot match. But for the photos most people take, the processing may matter more than the glass.

My opinion: this is the most interesting camera decision of the year. If one lens and good software really match two lenses, other phone makers will have to invest in computational photography rather than simply adding hardware. If not, the Pixel will look like a stubborn exception.

## Afterwards

On October 17, 2017, Google revealed that the Pixel 2 contained the Pixel Visual Core, its first custom image processor, which was inactive at launch. Google enabled it later through a software update, offloading HDR+ processing to the chip, which ran HDR+ five times faster than the application processor. The Visual Core contained eight cores, each with 512 ALUs, an early example of the dedicated image-processing silicon that later became standard in flagship phones.

**Sources:** [Pixel Visual Core: image processing and machine learning on Pixel 2 (Google)](https://blog.google/products-and-platforms/devices/pixel/pixel-visual-core-image-processing-and-machine-learning-pixel-2/), [Portrait mode on the Pixel 2 and Pixel 2 XL smartphones (Google Research)](https://research.google/blog/portrait-mode-on-the-pixel-2-and-pixel-2-xl-smartphones/), [Google Pixel 2 reviewed (DXOMARK)](https://www.dxomark.com/google-pixel-2-reviewed-sets-new-record-smartphone-camera-quality/), [Ask more of your phone: Google Pixel 2 (Google)](https://blog.google/products-and-platforms/devices/pixel/new-pixel-2/)
