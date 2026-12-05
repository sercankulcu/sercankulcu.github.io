---
title: Apple Introduces the A9 and 3D Touch
excerpt: "The iPhone 6s brought the A9 chip and 3D Touch with Peek and Pop. Why pressure sensing was hard to discover and was replaced by Haptic Touch."
date: 2015-09-15
permalink: /posts/2015/09/apple-introduces-the-a9-and-3d-touch/
tags:
  - hardware
  - computing
  - history
---

Apple announced the iPhone 6s and 6s Plus on September 9, 2015, introducing the A9 processor and 3D Touch. The A9 was co-manufactured by both TSMC (16nm FinFET) and Samsung (14nm FinFET) — an unusual dual-source arrangement. The A9 carried approximately 2 billion transistors, two high-performance CPU cores clocked at 1.85 GHz, and a six-core PowerVR GT7600 GPU. Compared to the A8, Apple claimed 70% faster CPU performance and 90% faster GPU performance while using the same battery size.

3D Touch added a layer of capacitive sensors beneath the display that could measure the force of a press in addition to its position. The Taptic Engine — a linear actuator with higher fidelity than a rotary vibration motor — gave immediate haptic feedback calibrated to the press depth, creating a physical sensation of clicking or resistance. Apple defined two interaction levels: Peek (a light press to preview content without navigating away) and Pop (a deeper press to open it fully). Developers could add Peek/Pop to their apps via the UIViewControllerPreviewingDelegate API and add Quick Actions to the home screen icon via UIApplicationShortcutItem — for example, the Camera icon offered shortcuts to selfie, video, slow-mo, and photo without opening the app.

## Afterwards

After the launch, the dual-source arrangement caused public concern about performance differences between the two A9 variants, though Apple stated the real-world gap was within a few percent. Despite critical praise for the engineering, 3D Touch never became a widely understood interaction pattern. Discoverability was the core problem: there was no visual affordance indicating which elements responded to pressure. User research and App Store analytics consistently showed that most iPhone 6s owners never discovered many 3D Touch features. Apple removed 3D Touch hardware with the iPhone XR (2018) and replaced it with Haptic Touch (a long-press triggering the same UI actions via software timer) across the whole lineup from 2019. iOS 13 backfilled the long-press behavior onto older iPhones. The Taptic Engine survived and improved in subsequent models; the pressure-sensing layer did not.

**Sources:** [Apple introduces iPhone 6s and iPhone 6s Plus](https://www.apple.com/newsroom/2015/09/09Apple-Introduces-iPhone-6s-iPhone-6s-Plus/)
