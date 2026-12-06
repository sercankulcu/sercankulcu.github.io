---
title: Microsoft Introduces Copilot Plus PCs
excerpt: "Microsoft's Copilot+ PCs of 2024: the 40 TOPS NPU requirement, the Recall privacy controversy, and Arm Windows finally running x86 apps via Prism."
date: 2024-05-20
permalink: /posts/2024/05/microsoft-introduces-copilot-plus-pcs/
tags:
  - artificial-intelligence
  - hardware
  - computing-history
---

At an event on its Redmond campus on May 20, 2024, the day before Build, Microsoft announced a new class of Windows laptops called Copilot+ PCs. The name is awkward, but the idea behind it is clear: Microsoft wants part of its AI to run on the laptop itself, not only in its data centres, and it has written a hardware rule to make that possible.

## A hardware rule for AI

A Copilot+ PC must have a neural processing unit (NPU) able to do at least 40 TOPS (trillion operations per second). No Windows laptop on sale today meets the NPU requirement. The first machines all use Qualcomm's Snapdragon X Elite and X Plus chips, which combine Oryon CPU cores (designed by the team Qualcomm gained when it bought Nuvia), an Adreno GPU and a Hexagon NPU rated at 45 TOPS.

Surface, Acer, ASUS, Dell, HP, Lenovo and Samsung all showed devices. Pre-orders opened today, prices start at $999, and the machines ship on June 18. Intel and AMD say chips that qualify will follow. Microsoft compared the new laptops directly with Apple: up to 58% more sustained multi-core performance than a 15-inch MacBook Air with M3, and up to 22 hours of local video playback. These are Microsoft's tests, so I would wait for independent reviews, but the choice of rival says a lot about who Microsoft thinks it is competing with.

## Recall: the feature everyone will argue about

The headline feature is Recall. It takes a snapshot of the screen every few seconds, uses the NPU to read the text and understand the images, and builds a searchable timeline of everything you have seen: websites, documents, chats, photos. You can then search it in plain language, for example for a document or a web page you remember only vaguely from two weeks ago. Microsoft described it as giving your PC a photographic memory.

Microsoft's privacy answer is that everything stays on the device. The snapshots and the index are stored locally, not in the cloud. You can pause Recall from the system tray, delete single snapshots or whole time ranges, and filter out specific apps and websites so they are never saved. Anything you do not filter, though, is captured, and that includes whatever sensitive text happens to be on screen.

That is my main worry. Local storage protects you from Microsoft's servers, but not from what is already on your machine. A single file containing months of your screen is exactly what malware, a stolen laptop or a curious person with access to your account would want. A feature like this needs very strong protection of its own database, and I would turn it off until that protection has been tested by outside security researchers.

## The other features

The less controversial features may turn out to be more useful. Live Captions can translate audio from more than 40 languages into English subtitles in real time, offline, in any app. Cocreator in Paint generates images from a sketch and a text prompt using the NPU. Windows Studio Effects improves webcam video, and Auto Super Resolution upscales games. None of these needs a network connection, which is the point of a local NPU: lower latency, no per-request cloud cost for Microsoft, and data that does not leave the device.

## Arm Windows, third attempt

The bigger long-term story may be the processor. Windows RT in 2012 failed largely because it could not run normal x86 applications. Later Windows on Arm laptops could emulate them, but slowly. With Copilot+ PCs, Microsoft introduced a new emulator called Prism and claims that most existing applications now run well, whether they are native Arm builds or emulated. Many big applications, including Chrome, Office and Photoshop, have native Arm versions or are getting them.

If the performance and battery claims hold up, this is the first time Windows laptops can seriously compete with Apple's M-series machines on battery life. The NPU requirement is new, but the Arm question is the one I will watch most closely in the reviews.

## Afterwards

The first Copilot+ PCs did go on sale on June 18, 2024, and Intel Lunar Lake and AMD Strix Point laptops followed later in 2024. Security researchers soon showed that the Recall database was stored unencrypted on disk, readable by any process with the user's permissions, so malware could copy the whole history of a user's screen activity. Microsoft postponed Recall's launch to a later Windows Insider preview (late 2024), moved it behind Windows Hello biometric authentication, encrypted the database, and made it off by default before eventually shipping it more broadly.

**Sources:** [Introducing Copilot+ PCs (Microsoft, May 20, 2024)](https://blogs.microsoft.com/blog/2024/05/20/introducing-copilot-pcs/), [Update on the Recall preview feature for Copilot+ PCs (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2024/06/07/update-on-the-recall-preview-feature-for-copilot-pcs/)
