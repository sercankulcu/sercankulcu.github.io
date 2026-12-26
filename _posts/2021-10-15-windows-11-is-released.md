---
title: Windows 11 Is Released
excerpt: "Windows 11 in October 2021: the centered Start menu and Snap Layouts, DirectStorage, the TPM 2.0 requirement controversy, and the phased rollout."
date: 2021-10-15
permalink: /posts/2021/10/windows-11-is-released/
tags:
  - software
  - programming
  - computing-history
---

Windows 11 was released on October 5, 2021, as a free upgrade for eligible Windows 10 PCs. In 2015 a Microsoft speaker called Windows 10 "the last version of Windows", so a new name was a surprise in itself. Ten days after launch, the interesting question is less what the new desktop looks like and more which computers are allowed to run it.

## What changes on the screen

The most visible change is the centered taskbar and Start button; a setting moves them back to the left. Windows now have rounded corners, and the old Live Tiles are gone from the Start menu. Snap Layouts appear when you hover over a window's maximize button or press Windows key + Z, offering preset arrangements for two to four windows. A Widgets panel shows news, weather and calendar items, and Microsoft Teams chat is built into the taskbar.

Some changes matter more to developers than the design does. The Microsoft Store has been rebuilt and now accepts traditional Win32 applications, not only UWP apps, and developers can use their own payment systems for apps. The Windows Subsystem for Linux gains WSLg, which lets Linux programs with graphical interfaces run in their own windows next to Windows programs. For games, Auto HDR adds high dynamic range to many DirectX 11 and DirectX 12 titles, and Microsoft says Windows 11 is the best platform for DirectStorage, the Xbox Series X and Series S technology for loading game data from fast NVMe drives with less CPU work. The DirectStorage API itself has so far reached developers only as a preview, so its benefits are still a promise.

One promised feature is missing: Android apps through the Amazon Appstore were shown in June, but they did not ship with the October release.

## The hardware requirements

The real debate is about the minimum requirements. Windows 11 needs a 64-bit processor from Microsoft's supported list, 4 GB of RAM, 64 GB of storage, UEFI firmware with Secure Boot, and TPM 2.0, a security chip (or firmware feature) that stores encryption keys.

TPM 2.0 got the headlines, but the processor list excludes more machines. Microsoft has required TPM 2.0 on new PCs since 2016, and many desktop motherboards have a firmware TPM that is simply turned off by default. The processor list, on the other hand, starts with Intel's 8th-generation Core chips (late 2017) and AMD's Ryzen 2000 series (2018). A fast 7th-generation Core i7 from 2017 is officially unsupported, even though it runs Windows 11 without trouble; Microsoft added only a few 7th-generation models, including the one in its own Surface Studio 2. The PC Health Check app, which tells users whether their PC qualifies, was pulled soon after its first release in June because it gave unclear answers, and returned later with better explanations.

Microsoft's argument is about security and reliability. On new hardware, Windows 11 can turn on virtualization-based security and memory integrity (HVCI) by default, using the Hyper-V hypervisor to keep sensitive parts of the kernel isolated even if a driver or program is compromised. Older processors can run these features, but with a larger performance cost. Microsoft also says the supported chips have better driver support and fewer crashes.

The counter-argument is simple: millions of PCs that work well today are being told they are too old, and Windows 10 support ends on October 14, 2025. Users can still install Windows 11 on unsupported hardware, either with a registry setting Microsoft has documented or with a clean installation, but Microsoft warns that such machines may not be entitled to updates.

## A slow rollout

Microsoft is not offering the upgrade to everyone at once. According to its announcement, it uses device health data and other signals to decide how fast the upgrade is offered, starting with new devices and the PCs most likely to upgrade without problems. If a known compatibility problem appears, the upgrade is held back on affected machines until it is fixed. Microsoft expects all eligible Windows 10 devices to receive the offer by mid-2022.

## My view

I like the direction on security. Having the hypervisor protect the kernel by default on consumer PCs is a real improvement, and it is the kind of change that only happens when a vendor is willing to draw a hard line. But the line has been drawn in a confusing place. The requirement is explained as security, while the exact processor list looks more like a support decision, and many users will hear only that their working computer has expired. For most people there is no hurry: Windows 10 has four more years of updates, and a phased rollout means early bugs will be found by others first.

## Afterwards

Android application support entered public beta in February 2022, with the US as the initial market.

**Sources:** [How to get Windows 11 (Windows Experience Blog)](http://blogs.windows.com/windowsexperience/2021/10/04/how-to-get-windows-11/)
