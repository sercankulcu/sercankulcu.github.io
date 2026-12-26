---
title: Android 1.0 Arrives
excerpt: "Android 1.0 and the T-Mobile G1 in 2008: hardware, Linux process isolation, Dalvik, permissions and intents, and how Android later overtook the iPhone."
date: 2008-10-22
permalink: /posts/2008/10/android-1-0-arrives/
tags:
  - hardware
  - software
  - computing-history
---

The first Android phone goes on sale in the United States today, October 22, 2008. It is the T-Mobile G1, made by HTC (which calls it the Dream), announced on September 23 and priced at $179 with a two-year T-Mobile contract. Yesterday Google also published the Android source code under the Apache licence, so the platform is now open in practice and not only in promises.

## The phone

The G1 is built around a Qualcomm MSM7201A processor at 528 MHz, with 192 MB of RAM, 256 MB of internal storage and a microSD slot. It has a 3.2-inch 320×480 touchscreen, a 3-megapixel camera, GPS, Wi-Fi and 3G. Its most visible feature is the screen that slides sideways to reveal a full QWERTY keyboard. That keyboard is necessary: Android 1.0 has no on-screen keyboard.

Google's own services are built in: Gmail, Google Maps with Street View, YouTube, Google Talk, and contacts and calendar that synchronise with a Google account over the air. Android Market opens today with over 50 applications, all free for now. Paid apps are planned for early 2009, with 70 percent of the price going to the developer and the rest to carriers and billing; Google says it takes no share. Developers pay a one-time $25 fee and can publish without an approval step.

## The software design

Android runs on a Linux kernel, and each application runs in its own Linux process with its own user ID. That gives isolation between apps at the kernel level. Applications are written in Java, but they do not run on a standard Java virtual machine. Google's Dalvik VM executes its own .dex bytecode, a register-based format designed for devices with little memory and slow storage, where many class files and a stack-based JVM would cost too much.

Two ideas stand out to me. The first is permissions: each app lists in its manifest what it needs, for example access to contacts, location or the network, and the user sees that list before installing. The second is intents, Android's messaging system between applications. An app can ask for "send an email" or "show this place on a map" without knowing which application will do it, and the user can replace the built-in components with others. On the iPhone, third-party applications are largely sealed off from each other; Android is designed for them to cooperate.

## What is missing

Android 1.0 is clearly a first version. There is no video recording, no stereo Bluetooth for headphones, no on-screen keyboard and no support for Microsoft Exchange. The interface is functional but less polished than the iPhone's, which got its App Store with iPhone OS 2.0 three months ago. The G1 itself is thick and heavy compared with Apple's phone.

## Why it matters

What Android has that the iPhone does not is a model for the whole industry. Google bought Android Inc. in 2005, and Andy Rubin, Android's co-founder, leads the platform at Google. In November 2007, Google formed the Open Handset Alliance with 34 companies, among them HTC, Motorola, Samsung, LG, Qualcomm, Texas Instruments and T-Mobile. Any manufacturer can use Android without paying a licence fee and change it to fit its own phones. Apple makes one phone; Android can appear on many, at many prices.

My view is that the G1 will not beat the iPhone, and it does not need to. If several manufacturers ship Android phones next year, the open model could grow faster than any single phone. The open questions are whether manufacturers and operators will keep the platform consistent, and whether an open Market without approval will stay free of harmful apps.

## Afterwards

Android 1.5 (Cupcake, April 2009) added a virtual keyboard and video recording, and Android 2.0 (Eclair, October 2009) added multi-touch support. In the fourth quarter of 2010, Android overtook Symbian as the world's best-selling smartphone platform, according to Canalys, helped by dozens of handsets at many price points. Andy Rubin led Android until he moved away from the division in 2013.

**Sources:** [Android Market now available for users (Android Developers Blog)](https://android-developers.googleblog.com/2008/10/android-market-now-available-for-users.html), [Canalys: Android overtakes Symbian as world's best-selling smartphone platform in Q4 2010 (Engadget)](https://www.engadget.com/2011-01-31-canalys-android-overtakes-symbian-as-worlds-best-selling-smart.html)
