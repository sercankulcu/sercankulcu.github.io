---
title: Apple Reveals iOS 7 and the New Mac Pro
excerpt: "At WWDC 2013 Apple unveiled flat iOS 7 and the cylindrical 'trash can' Mac Pro: what changed, how developers adapted, and why the Mac Pro design was reversed."
date: 2013-06-15
permalink: /posts/2013/06/apple-reveals-ios-7-and-the-new-mac-pro/
tags:
  - technology
  - computing-history
  - history
---

Apple's WWDC 2013 keynote on June 10, 2013 featured two redesigns that signaled different directions: iOS 7 replaced the skeuomorphic visual language that had defined iPhone software since 2007, and the new Mac Pro abandoned the aluminum tower form factor that had served professional desktops since the Power Mac era. iOS 7 was led by Jony Ive following the departure of Scott Forstall in October 2012 — Forstall had championed the leather-and-wood textures, torn paper, and felt-covered stitching that Apple called skeuomorphic design. iOS 7 replaced all of it with flat, translucent surfaces, a system-wide blur effect (processing layers beneath the current view as frosted glass), a new thinner system font (Helvetica Neue Light), redesigned icons with a consistent rounded-rectangle grid, and physics-based animations using UIKit Dynamics. New features included Control Center (swipe up from any screen to reach brightness, Wi-Fi, Bluetooth, and media controls without leaving the current app), AirDrop for peer-to-peer file transfer over Wi-Fi Direct and Bluetooth LE, and iTunes Radio as a streaming music service competing with Pandora.

The new Mac Pro was the more radical engineering departure. The cylindrical design — quickly nicknamed the "trash can" — placed a triangular aluminium thermal core at the center, with components arrayed radially around it so a single axial fan drew air through all of them simultaneously. The CPU (Intel Xeon E5 with 4, 6, 8, or 12 cores) sat on one face of the triangle, with two AMD FirePro workstation GPUs (D300, D500, or D700 variants with 2–6 GB GDDR5 each) on the other two faces. Flash storage was built-in and not user-replaceable in the conventional sense. All external connectivity used Thunderbolt 2 at 20 Gbps (six ports), HDMI 1.4, four USB 3.0 ports, and dual gigabit Ethernet — meaning external chassis were required for users who needed additional PCIe expansion cards, additional drives, or professional video capture boards.

For developers in 2013, iOS 7 demanded more immediate attention than the Mac Pro: virtually every iOS app required visual updates for the new system appearance, as third-party apps designed around leather textures and glossy chrome buttons looked anachronistic against iOS 7's flat aesthetic. Apple's HIG (Human Interface Guidelines) were rewritten almost entirely, and Apple's own apps — Calendar, Notes, Game Center, Newsstand — were redesigned to demonstrate the new visual principles developers were expected to follow.

## Afterwards

iOS 7 shipped on September 18, 2013 alongside the iPhone 5s and iPhone 5c, and within five days Apple reported that more than 200 million devices had updated, the fastest adoption rate for any iOS version to that point. The Mac Pro shipped on December 19, 2013, starting at $2,999 for a 4-core configuration. The thermal design proved to be a long-term limitation: the dual-GPU assumption locked Apple into a particular GPU upgrade path that became untenable as workload patterns shifted toward single-GPU compute (Metal, Final Cut Pro X) rather than the dual-GPU OpenCL configuration the 2013 design optimized for.

The 2013 Mac Pro remained Apple's professional desktop for over five years without an update. Apple publicly acknowledged this unusually long gap in April 2017, when executives admitted they had "designed ourselves into a bit of a thermal corner." The successor was announced at WWDC on June 3, 2019 and shipped in December 2019. It returned to a traditional tower form factor with full-length PCIe expansion slots, removable GPU cards, and expansion modules called MPX Modules, a direct reversal of nearly every design decision made in 2013.

**Sources:** [Apple Unveils iOS 7](https://www.apple.com/newsroom/2013/06/10Apple-Unveils-iOS-7/)
