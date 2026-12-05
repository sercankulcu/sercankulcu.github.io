---
title: Google Releases Android Source Code
excerpt: "Why Google's 2008 Android source release mattered: a platform for manufacturers and developers, the fragmentation tradeoff, and the smartphone era it enabled."
date: 2008-11-15
permalink: /posts/2008/11/google-releases-android-source-code/
tags:
  - hardware
  - software
  - technology-history
---

On 21 October Google and the Open Handset Alliance published the full source code of Android under the new Android Open Source Project. The next day, the first Android phone went on sale in the United States. Google had promised an open platform when it announced Android a year ago, and many people were sceptical until the code actually appeared. Now anyone can download it.

## The phone and the code

The phone is the T-Mobile G1, made by HTC. It was announced on 23 September and costs $179 with a two-year T-Mobile contract, or $399 without one. It has a touch screen, a slide-out keyboard and a trackball, and it comes with the Android Market, where developers can publish applications directly. The Market opened with a small number of applications, but the important thing is that it exists and that anyone can publish there.

The source code is the other half of the story. Most of Android is released under the Apache 2.0 licence, which lets companies use and modify the code, and even keep their changes private, without paying royalties. The Linux kernel underneath stays under the GPL, as Linux always has. The code lives in public git repositories, the same tools many open-source projects use, so outside developers can follow changes and send patches.

## Why the licence choice matters

The Apache licence was chosen on purpose. A phone maker or operator can take Android, add its own interface and services, and ship it without publishing those additions. The GPL would have required them to share their changes. For a company that sees its custom interface as a competitive advantage, this difference decides whether it uses the platform at all.

So the licence is designed for adoption, not for keeping the community in control. That is a reasonable business choice, but it is worth being clear about. "Open source" here means the base platform is open. It does not mean every Android phone will be open. The G1 itself, for example, does not let ordinary users replace the system software.

## What developers and researchers gain

For application developers, the source is the best documentation. When a framework class behaves strangely, you can read the code instead of guessing from the reference pages. For researchers and students of operating systems, Android is now a complete, modern mobile system to study: a Linux kernel, a new virtual machine called Dalvik, a permission system for applications, and system services for power, telephony and location. Until now, mobile systems of this quality were closed.

## The risk: many different Androids

The same freedom that makes Android attractive to manufacturers creates a risk for developers. If every company changes the interface, adds its own services and decides when to ship updates, phones will drift apart. An application that works on one Android phone may not work on the next. Phone software has had this problem for years, with Java ME applications behaving differently on different handsets.

Google seems to know this. Its own applications, such as Gmail, Maps and the Market, are not part of the open-source release, so a manufacturer who wants them has to deal with Google, and that gives Google some leverage to keep phones compatible. Whether that leverage is enough will only become clear when there are many Android phones from different makers. For now there is one.

## My view

I think releasing the code was necessary, not generous. Android cannot compete with the iPhone on one device. It can compete by being on many devices from many companies, and companies will only commit if they can see and control the code. I am optimistic, but I would watch two things over the next year: how many manufacturers actually ship Android phones, and how quickly those phones get new versions of the system.

## Afterwards

Releasing the Android source helped accelerate the smartphone era. It supported an ecosystem where many companies made devices at many price points, and app-based mobile computing became global. The fragmentation trade-off became one of Android's defining characteristics: broad reach and hardware diversity on one side, uneven updates and compatibility work on the other.

**Sources:** [Google and the Open Handset Alliance Announce Android Open Source Availability](https://openhandsetalliance.com/press_102108.html), [Android Is Now Open Source - Android Developers Blog](https://android-developers.googleblog.com/2008/10/android-is-now-open-source.html), [T-Mobile G1 gets release date and pricing (Engadget)](https://www.engadget.com/2008/09/23/t-mobiles-g1-gets-release-date-and-pricing/)
