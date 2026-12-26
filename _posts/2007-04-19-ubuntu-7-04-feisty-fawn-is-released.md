---
title: Ubuntu 7.04 Feisty Fawn Is Released
excerpt: "Why Ubuntu 7.04 Feisty Fawn mattered in 2007: easier installs, better hardware support, and a Linux desktop that students could learn from."
date: 2007-04-19
permalink: /posts/2007/04/ubuntu-7-04-feisty-fawn-is-released/
tags:
  - software
  - programming
  - computing-history
---

Ubuntu 7.04, Feisty Fawn, came out today, right on Canonical's six-month schedule. It is not a long-term support release: it will get updates for 18 months, on both desktop and server. Under the hood it brings GNOME 2.18 and the Linux 2.6.20 kernel. That is the routine part. The more interesting part is what this release tries to fix: the first hour a new user spends with Linux.

## The first hour

Anyone who has installed Linux on a friend's laptop knows how that hour can go. The wireless card is not detected. The graphics card runs at the wrong resolution because the good driver is proprietary. The first MP3 or video file refuses to play, and the help pages talk about licences and repositories. Many people give up there, long before they reach the parts of Linux that are worth learning.

Feisty goes after these problems one by one.

**Restricted Drivers Manager.** Some hardware, especially wireless and graphics chips, has no fully free driver. Ubuntu does not turn on the closed ATI and NVIDIA graphics drivers by default, but now a small tool tells you which proprietary drivers are available for your machine and installs them with a click. It also shows clearly which non-free drivers are in use, which is a fair compromise between ideals and working hardware.

**Codec installation.** When you open a file that needs a codec Ubuntu does not ship, the system now offers to find and install the right package. It does not solve the legal questions around formats like MP3, but it turns a forum search into a dialog box.

**Windows migration assistant.** During installation, Ubuntu can import some settings from an existing Windows installation, such as bookmarks and wallpaper. This is small, but it sends a clear message about who Canonical wants to reach.

**Desktop effects.** Compiz-based effects, with wobbly windows and the rotating cube, are included as a technology preview. They are off by default because they need a capable graphics card and the right driver. That is the sensible choice. A desktop that crashes to impress people is worse than a plain one.

Wireless support and laptop hardware support are also better, and there is a new help centre. If you are on 6.10 you can upgrade directly once your system is fully updated.

## What it does not solve

Early reports from the beta already show the limits. The restricted drivers tool works best on a default configuration, and people who edited their X configuration by hand have run into trouble. Hardware support still depends on whether a vendor cares about Linux at all. Feisty makes the common cases easy. It cannot make every machine work.

Desktop effects also raise a fair question. They make good screenshots, but I am not convinced they bring many new users. Working wireless and a video that plays on first click are what make people stay.

## Why I care about this

Installing Linux has always been one of the best ways to learn how a computer is put together. Fixing a driver or reading a configuration file teaches you about filesystems, permissions, packages and services almost by accident. The [Operating Systems course](/teaching/operating-systems/?lang=en) on this site covers many of the same ideas in a structured way. But that learning only happens if the first hour does not end in frustration.

Linux will not replace Windows on most home computers this year. Feisty is still a step in the right direction, because it spends its effort on boring problems that real users hit, not on features for people who already run Linux. I expect the next releases to continue on the same path.

**Sources:** [Congratulations Ubuntu (Canonical, 19 April 2007)](https://ubuntu.com/blog/congratulations-ubuntu), [Ubuntu Feisty Fawn 7.04 has been released (official announcement text)](https://www.debuntu.org/ubuntu-feisty-fawn-7-04-has-been-released/), [Ubuntu 7.04 beta announcement (Canonical)](https://ubuntu.com/blog/ubuntu-7-04-beta), [Ubuntu Reverts Video Driver Stance (Linux Today)](https://www.linuxtoday.com/infrastructure/larabel-ubuntu-reverts-video-driver-stance)
