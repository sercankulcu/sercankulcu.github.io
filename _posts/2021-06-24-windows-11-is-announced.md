---
title: Windows 11 Is Announced
excerpt: "What Windows 11 changed in 2021, from the centered taskbar and Snap Layouts to stricter TPM 2.0 requirements and delayed Android app support."
date: 2021-06-24
permalink: /posts/2021/06/windows-11-is-announced/
tags:
  - software
  - programming
  - computing-history
---

In 2015 a Microsoft speaker called Windows 10 "the last version of Windows." Today, June 24, 2021, Microsoft announced Windows 11 at an online event led by Chief Product Officer Panos Panay. Much of it was no surprise: an early build had leaked on June 15 and had been examined closely for over a week. Still, the event added two things the leak could not show, which matter more than the new look: the hardware requirements and the plans for the Microsoft Store.

## The new look

The most visible change is the taskbar. The Start button and app icons now sit in the centre, as on macOS or Chrome OS, although they can be moved back to the left in Settings. The Start menu shows pinned apps and recent documents, and the live tiles of Windows 8 and 10 are gone. Windows, menus and dialogs have rounded corners, and a Widgets panel shows news, weather and calendar items from Microsoft services.

For people who work with many windows, the more useful feature is **Snap Layouts**. Hovering over a window's maximise button shows a few layout presets, such as two columns or one large and two small areas, and clicking one places the window there. Windows 11 also remembers these groups as **Snap Groups**, so a set of windows can be restored together, and it remembers where windows were when an external monitor is disconnected and reconnected. These are small things, but they address daily annoyances that Windows 10 never solved.

Microsoft Teams chat is now built into the taskbar, taking the place Skype once had as the default consumer messaging app.

## The Store and Android apps

For developers, the Store announcement may be the most important part. The Microsoft Store will accept traditional Win32 desktop applications, not only UWP or MSIX packages. Developers may also use their own payment systems for apps, and in that case Microsoft takes no share of the revenue; games are excluded from this rule. After years in which the Store was mostly ignored by developers, this is a real change of direction, and it is a pointed contrast with the current arguments about Apple's App Store fees.

Android apps will also run on Windows 11. They will come through the Amazon Appstore inside the Microsoft Store, and Intel Bridge Technology will translate ARM code where necessary so the apps can run on x86 processors. Microsoft says only that they will start to appear in the Store "later this year".

For gamers, Microsoft brought two features from the Xbox Series X: DirectStorage, an API that lets the GPU load and decompress game assets from an NVMe drive with much less CPU work, and Auto HDR, which adds high dynamic range to many DirectX 11 and 12 games without changes from the developer.

## The hardware requirements

This is where the reaction turned sour within hours. Windows 11 requires:

- a 64-bit processor with at least two cores at 1 GHz, from a list of compatible models,
- 4 GB of RAM and 64 GB of storage,
- UEFI firmware with Secure Boot capability,
- a TPM 2.0 security chip,
- DirectX 12 compatible graphics.

The processor list starts with Intel's 8th-generation Core chips and AMD's Ryzen 2000 series. That leaves out 7th-generation Intel processors such as the Core i7-7700K, and first-generation Ryzen, which are only about four years old and perfectly fast for everyday work. Microsoft's PC Health Check tool, released today, simply tells many owners that their computer cannot run Windows 11, without saying why. Microsoft's documents also mention both a "hard floor" and a "soft floor" for some requirements, and nobody outside Microsoft seems sure yet what that will mean in practice.

Windows 11 will be a free upgrade for eligible Windows 10 PCs, starting later this year, with the first Insider preview build next week. Windows 10 will be supported until October 14, 2025.

## My view

I like most of what was shown. Snap Layouts, the Store changes and Android apps are practical improvements, and the design is calmer than Windows 10. The centred taskbar is a matter of taste; it is good that it can be moved.

The requirements are a different story. I can see the security argument for TPM 2.0 and modern CPUs, and Microsoft has every reason to want a safer baseline. But announcing it in a way that makes millions of working computers look obsolete, with a check tool that gives no explanation, was badly handled. Many of those machines will keep running Windows 10 until 2025, and some will end up as electronic waste earlier than they need to. I expect Microsoft to explain much more in the coming days, and perhaps to adjust the list.

## Afterwards

A few days after the event, Microsoft temporarily withdrew the PC Health Check tool because of its unhelpful "This PC can't run Windows 11" message and relaunched it later. It explained that the requirements were meant to enable Virtualization-Based Security (VBS) and Memory Integrity (HVCI) by default on supported hardware; these features isolate sensitive memory in a hypervisor-protected area, even from compromised kernel code. The backlash was strong enough that Microsoft documented a registry key for upgrading PCs with TPM 1.2 or an unsupported processor, although the official list gained only a few 7th-generation Intel models. Windows 11 was released in October 2021 without Android app support, which entered public preview for US users in February 2022. DirectStorage was later also brought to Windows 10.

**Sources:** [Introducing Windows 11 (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2021/06/24/introducing-windows-11/), [Windows 11 requirements (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)
