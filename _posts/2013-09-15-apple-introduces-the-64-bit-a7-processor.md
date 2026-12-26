---
title: Apple Introduces the 64-Bit A7 Processor
excerpt: "Apple's 64-bit A7 in the iPhone 5s: the ARMv8 Cyclone design, the 'marketing gimmick' dispute with Qualcomm, and why controlling the stack let Apple move first."
date: 2013-09-15
permalink: /posts/2013/09/apple-introduces-the-64-bit-a7-processor/
tags:
  - hardware
  - computing
  - history
---

Apple announced the iPhone 5s on September 10, 2013, introducing the A7 — which Apple described as the first 64-bit processor in a consumer smartphone. The A7 is built around the ARMv8 architecture and contains over 1 billion transistors. Apple claims up to 2× CPU and 2× GPU performance compared to the A6, but it has not given a clock speed.

The surprise was the timing. ARM had published the ARMv8 architecture in late 2011, and most people expected 64-bit phones to arrive in 2014 or later, when phones would carry more memory. Apple got there first, and apparently with its own core design, as in last year's A6, rather than a licensed ARM core.

## Why 64 bits, with so little RAM?

The obvious objection is memory. The iPhone 5 has 1GB of RAM, and Apple does not say how much the 5s has. The best-known reason to move to 64 bits is to address more than 4GB of memory, and this phone is nowhere near that limit. Seen only from that angle, the 64-bit label looks like a number on a slide.

But the move to ARMv8 is a change of instruction set, not just of address width. The new AArch64 mode has 31 general-purpose 64-bit registers instead of ARMv7's 16 32-bit ones, so compilers can keep more values in registers and spill less to memory. Floating-point and SIMD got a cleaner register model, and the instruction encodings were redesigned rather than extended. ARMv8 also adds dedicated instructions for AES and SHA, which matter on a phone that encrypts storage and network traffic all the time. These gains have nothing to do with how much RAM is installed.

There is a cost as well. Pointers double in size, so 64-bit code and data structures take more memory, and on a phone that is not free. Apple's bet is that the extra registers and cleaner design win back more than the larger pointers lose.

The A7 also carries a "Secure Enclave", a separate protected area that Apple says stores the encrypted fingerprint data for the new Touch ID sensor. Next to it sits the M7, a small coprocessor that collects motion data from the accelerometer, gyroscope and compass without waking the main CPU.

## Controlling the stack

The strategic value of the A7 is that Apple controls the entire software stack. Apple compiled iOS 7 and its own apps as 64-bit binaries for A7 hardware while keeping 32-bit support for older devices and for third-party apps that had not been updated. Developers could rebuild for ARMv8 in Xcode, often with few code changes; Epic Games showed Infinity Blade III running as a 64-bit app on stage.

Android does not have this path. Google writes the operating system, but chip vendors, phone makers and carriers decide what reaches users and when. Even if a 64-bit ARM core were ready today, getting a coordinated 64-bit Android release onto shipping phones would involve many companies. The A7 is a concrete example of what vertical integration buys: one company designing the chip, the compiler, the OS and the store can change all of them in the same year.

My view is that the immediate speed gain is modest for most users, and the real value is in preparation. When phones do have more than 4GB of RAM, iOS will already have a mature 64-bit software base, and Apple's chip team has shown it can design a core rather than only license one.

## Afterwards

Reviews and teardowns later in September showed that the A7 had two Apple-designed cores, called Cyclone, running at 1.3 GHz, with 1GB of LPDDR3 RAM, and that Samsung made it on a 28nm process. Soon after the launch, Qualcomm senior vice president and chief marketing officer Anand Chandrasekher publicly dismissed the 64-bit A7 as a "marketing gimmick," noting the iPhone 5s had only 1GB RAM. Qualcomm retracted the statement the following week, calling his comments inaccurate. ARM-based Android SoCs did not reach phones with 64-bit support until late 2014 (Qualcomm's Snapdragon 410), with high-end chips such as the Snapdragon 810 following in 2015. By 2015, Apple required all new App Store submissions to include 64-bit binaries.

**Sources:** [Apple announces iPhone 5s (Apple Newsroom)](https://www.apple.com/newsroom/2013/09/10Apple-Announces-iPhone-5s-The-Most-Forward-Thinking-Smartphone-in-the-World/), [Qualcomm Marketing Executive Calls Apple's 64-Bit A7 Chip a 'Marketing Gimmick' (MacRumors)](https://www.macrumors.com/2013/10/02/qualcomm-marketing-executive-calls-apples-64-bit-a7-chip-a-marketing-gimmick/), [Apple A7 (Wikipedia)](https://en.wikipedia.org/wiki/Apple_A7), [Apple A7 uses Samsung's 28 nm manufacturing process (iFixit)](https://www.ifixit.com/News/5341/apple-a7-uses-samsungs-28-nm-manufacturing-process)
