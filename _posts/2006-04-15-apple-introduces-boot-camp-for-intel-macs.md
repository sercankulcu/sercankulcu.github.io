---
title: Apple Introduces Boot Camp for Intel Macs
excerpt: "Apple's April 2006 Boot Camp beta let Intel Macs dual-boot Windows XP; how EFI-to-BIOS emulation worked and why it ended with Apple silicon in 2020."
date: 2006-04-15
permalink: /posts/2006/04/apple-introduces-boot-camp-for-intel-macs/
tags:
  - hardware
  - computing
  - history
---

When Apple moved the Mac to Intel processors in January, the most common question was simple: will it run Windows? Apple's answer at the time was that it would not sell or support Windows, but would not stop anyone from trying. On April 5, 2006 it went much further and released Boot Camp, a free public beta that lets an Intel Mac start Windows XP natively.

## What is in the package

Boot Camp has three parts. A firmware update adds the support Windows needs to boot. An assistant program resizes the Mac's disk and creates a separate partition for Windows without erasing Mac OS X. And it burns a CD with Windows drivers for the Mac's own hardware: graphics, audio, networking, the keyboard's special keys, the trackpad, the iSight camera and Bluetooth.

The requirements are short but strict. You need an Intel Mac running Mac OS X 10.4.6, at least 10 GB of free disk space, a blank CD and a full, single-disc copy of Windows XP with Service Pack 2. Upgrade discs and older XP versions do not work. After installation, holding the Option key at startup shows a menu where you choose Mac OS X or Windows.

## Why it was not trivial

Since January, an Intel Mac has used the same kind of processor as any Windows PC, so many people assumed Windows would simply install. It did not, and the reason is firmware. PCs start through the old BIOS, which hands control to a boot loader in the disk's Master Boot Record. Intel Macs use EFI, the newer Extensible Firmware Interface, and a different partition scheme. The 32-bit Windows XP knows nothing about EFI and expects a BIOS environment.

Apple's firmware update adds a BIOS compatibility layer, so Windows sees a familiar legacy boot process while Mac OS X keeps booting through EFI. The disk is also set up so that both systems can find their own partitions.

Apple was not the first to get there. In March, two hackers won a community contest, with a prize fund of more than $13,000, by booting Windows XP on an Intel Mac using their own patched boot loader. Their method was clever but complicated and came without drivers. Boot Camp makes the same thing a supported, documented procedure, and Apple says it will become part of Mac OS X 10.5 Leopard.

## What it changes

Boot Camp changes the argument for buying a Mac. A buyer who needs one Windows-only program, a company tool, an engineering package or a game, no longer needs a second computer. The Mac becomes the only machine that can legally run Mac OS X, Windows and Linux. That will matter to students and to IT departments that have so far rejected Macs because of one application.

The limitation is rebooting. You cannot use Mac and Windows programs at the same time, and switching takes a minute or two. Only a day after Apple's announcement, a company called Parallels released a beta of virtualization software that runs Windows inside a window on Mac OS X, so the two approaches will now compete.

There are also risks. Windows on a Mac needs antivirus software like any Windows PC, Apple does not offer Windows support, and the drivers are beta quality.

## My view

I find this a confident move. Apple used to treat Windows as the enemy. Now it is betting that people who try a Mac for its hardware will stay for its software, and it is removing the last excuse not to try. There is a small risk that software companies stop writing Mac versions because "you can just boot Windows", but I think the gain in new users is larger than that risk.

## Afterwards

In March 2007, Boot Camp 1.2 added support for Windows Vista. In October 2007, Apple included Boot Camp as a standard utility in Mac OS X 10.5 Leopard, which ended the "beta" label. Boot Camp was not available on Apple silicon Macs, starting in November 2020, because the M1's ARM architecture cannot run x86 Windows natively. That ended a 14-year capability that had been a practical selling point throughout the Intel Mac era.

**Sources:** [Apple Introduces Boot Camp (Apple Newsroom)](https://www.apple.com/newsroom/2006/04/05Apple-Introduces-Boot-Camp/), [Parallels offers Mac virtualization beta (The Register, 6 April 2006)](https://www.theregister.com/on-prem/2006/04/06/firm-follows-apple-with-windows-on-mac-code/363517)
