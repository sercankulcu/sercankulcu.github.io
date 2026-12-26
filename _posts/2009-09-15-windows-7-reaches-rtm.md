---
title: Windows 7 Reaches RTM
excerpt: "Windows 7 reached RTM in July 2009: the OEM and enterprise preparation period, retail pricing, and why Vista's driver groundwork helped it sell quickly."
date: 2009-09-15
permalink: /posts/2009/09/windows-7-reaches-rtm/
tags:
  - software
  - programming
  - computing-history
---

Windows 7 has been finished since July 22, when Microsoft signed off build 7600.16385 as the release-to-manufacturing (RTM) code. The public launch is still five weeks away, on October 22. The gap between those two dates is a good place to see how much work happens around an operating system after the programmers stop.

## The timeline so far

- **July 22:** RTM. The code is frozen; any further fix will come as an update, not a new build.
- **July 24:** OEMs such as Dell, HP, Lenovo and Toshiba start receiving the build so they can prepare the machines they will sell in October.
- **August 6:** MSDN and TechNet subscribers can download it. Many developers and IT people have been running it for a month already.
- **October 22:** retail launch and new PCs with Windows 7 in shops.

The prices were announced in June. Home Premium costs $119.99 as an upgrade and $199.99 for the full version; Professional is $199.99 upgrade and $299.99 full. At the end of July, Microsoft added a limited "Family Pack" with three Home Premium upgrade licences for $149.99. That last one is a small but sensible change. Many homes now have two or three PCs, and asking a family to buy three separate upgrades was an easy way to push people towards piracy or towards staying on XP.

## What happens between RTM and launch

RTM does not mean the product is ready to buy. It means everyone else can now start their part.

PC makers have to build factory images on top of the final code: drivers for each model, recovery partitions, trial antivirus software, their own utilities. Each configuration has to pass Microsoft's certification. Enterprise IT departments test their internal applications, prepare group policies and build deployment images for tools like System Center Configuration Manager. Antivirus vendors need the exact final kernel to make sure their products load correctly.

All of this must be done against one fixed build, which is why the date matters so much. Microsoft is giving the ecosystem about three months, and the launch date was announced early so that nobody would be surprised.

## Why this launch looks different from Vista's

The most interesting part of Windows 7, for me, is that it is not very new underneath. It uses the same driver models as Vista, including the Windows Display Driver Model (WDDM) for graphics, which reached consumers with Vista in January 2007.

That was the source of much of Vista's bad reputation. Vista arrived when graphics, printer and scanner drivers for the new system were few and often unstable. Users blamed Windows for crashes that were really driver problems, and the first impression stayed. Two and a half years later, hardware makers have fixed and updated those drivers. Because Windows 7 uses the same models, most Vista drivers simply work on it.

There is also a much bigger test group this time. The public beta started in January 2009 and the release candidate followed in May, so millions of people have been reporting compatibility problems for months.

I think Windows 7 is the release Vista should have been, and that is meant as praise for both. Vista did the painful work of changing the driver model and the security model; Windows 7 takes that work, removes some friction, and gets the credit. Sometimes the second version of an idea is the one people remember.

## Afterwards

Windows 7 sold more than 60 million licences by the end of 2009, faster than any earlier version of Windows. The mature driver support inherited from Vista probably helped with the quick start.

**Sources:** [Windows 7 has been released to manufacturing (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2009/07/22/windows-7-has-been-released-to-manufacturing/), [When will you get Windows 7 RTM? (Windows Experience Blog)](http://blogs.windows.com/windowsexperience/2009/07/21/when-will-you-get-windows-7-rtm/), [Announcing the Windows 7 Upgrade Option Program and pricing (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2009/06/25/announcing-the-windows-7-upgrade-option-program-windows-7-pricing-bring-on-ga/), [Windows Anytime Upgrade and Family Pack pricing (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2009/07/31/windows-anytime-upgrade-and-family-pack-pricing/)
