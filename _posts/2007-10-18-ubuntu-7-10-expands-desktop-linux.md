---
title: Ubuntu 7.10 Expands Desktop Linux
excerpt: "Ubuntu 7.10 Gutsy Gibbon made Compiz desktop effects standard and added AppArmor and NTFS writing, arriving as Vista pushed users to look at Linux."
date: 2007-10-18
permalink: /posts/2007/10/ubuntu-7-10-expands-desktop-linux/
tags:
  - software
  - programming
  - computing-history
---

Canonical released Ubuntu 7.10, "Gutsy Gibbon", today, October 18, 2007. Ubuntu follows a fixed rhythm: a new version every six months, normally in April and October. This one is not a long-term support release, so it is aimed at desktop users who want the newest software rather than at companies that want stability for years.

## Effects on by default

The most visible change is that desktop effects are now switched on by default, using Compiz Fusion, on computers with supported graphics hardware. This brings animated windows and a view that shows all workspaces at once; the famous rotating desktop cube is there too, but it is off until you enable it. Novell showed similar effects with Xgl in early 2006 and they attracted a lot of attention, but until now most users had to install them or switch them on by hand.

The graphics driver situation is what makes this hard. Good 3D performance on NVIDIA and ATI cards still needs their proprietary drivers. Ubuntu 7.04 added a Restricted Drivers Manager that installs them from a simple dialog, so there is no need to edit `xorg.conf` in a text editor. Gutsy also has a new display configuration tool, and better support for a second monitor or a projector, which used to be one of the most frustrating parts of Linux on a laptop.

The situation is uneven between vendors. Intel's integrated graphics use free drivers that Intel itself develops, so effects work on many cheap laptops straight from the CD. NVIDIA users need the closed driver, which works well once installed. ATI owners have the hardest time: the closed fglrx driver still has problems with composited desktops. There is some hope here. In September AMD started publishing the technical documentation for its recent Radeon chips, and Novell developers are already writing a free driver from it. For that reason Gutsy checks the graphics card first and falls back to the plain desktop if the card or driver is on a list of known problems. Effects by default, but only where they are expected to work, seems a sensible compromise.

## The less visible changes

Several other improvements will matter more in daily use than spinning cubes:

- **GNOME 2.20**, the newest version of the desktop, released only a few weeks earlier.
- **Writing to NTFS.** Ubuntu now uses the NTFS-3G driver, so it can both read and write Windows partitions. For anyone who keeps Windows on the same disk, this removes a real annoyance.
- **AppArmor**, a security framework that limits which files and resources selected programs can use, even if they are compromised. Fedora and Red Hat use SELinux for the same purpose. SELinux labels every file and is very powerful but hard to configure; AppArmor describes rules by file paths, which is easier to read and write. Ubuntu ships only a few profiles so far, for example for the printing service, so this is a start rather than a finished system.
- **Linux 2.6.22.** The kernel can now stop the regular timer interrupt when the processor is idle (the "tickless" feature), which lets laptop processors stay in deep sleep states longer and saves battery.
- **Easier printing and plugins.** Printers are configured more automatically, and Firefox can find and install missing plugins such as Flash more easily.

There is also a Migration Assistant, added in Ubuntu 7.04, which can copy documents, wallpaper and browser bookmarks from an existing Windows installation during setup.

## The timing

Windows Vista arrived in shops in January 2007, and since then it has had a difficult press: frequent UAC prompts, missing drivers and high hardware requirements. Some power users who did not want to upgrade to Vista are looking at Linux for the first time, and Dell started selling selected PCs with Ubuntu preinstalled earlier this year. Gutsy arrives at a good moment for these people.

Ubuntu is based on Debian and uses its package system, but it releases far more often. Debian's stable releases come every two years or so. This gives Ubuntu users newer software, at the cost of a shorter support period: a normal release like Gutsy gets security updates for 18 months, while the long-term support releases get three years on the desktop.

## My view

I think the desktop effects are useful mainly as a demonstration. They show that a free desktop can look as modern as Vista or Mac OS X, and that matters for first impressions. The changes I would point a new user to are the quieter ones: NTFS writing, easier drivers, multi-monitor support and simpler printing. These are the things that used to send people back to Windows after a week.

Linux on the desktop still has problems, especially with wireless cards, some laptops and commercial software. But every six months the list of reasons to give up gets a little shorter.

## Afterwards

In April 2008, Ubuntu 8.04 LTS "Hardy Heron" followed as the second long-term support release after 6.06 "Dapper Drake", with five years of support for servers and three for desktops. It helped make Ubuntu a realistic choice for company deployments, beyond the desktop enthusiasts that Gutsy served.

**Sources:** [Ubuntu 7.10 release notes](https://documentation.ubuntu.com/release-notes/7.10/), [Announcing the Release Candidate for Ubuntu 7.10 (Canonical)](https://ubuntu.com/blog/announcing-the-release-candidate-for-ubuntu-7-10), [Ubuntu Gets Gutsy (Linux Journal)](https://www.linuxjournal.com/content/ubuntu-gets-gutsy), [Enable cube effect by default (Launchpad bug 137603)](https://bugs.launchpad.net/ubuntu/+source/compiz/+bug/137603)
