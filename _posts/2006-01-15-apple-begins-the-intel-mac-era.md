---
title: Apple Begins the Intel Mac Era
excerpt: "Apple's January 2006 switch to Intel Core Duo: the first Intel iMac and MacBook Pro, Rosetta, Universal Binary, Boot Camp, and the later Apple Silicon move."
date: 2006-01-15
permalink: /posts/2006/01/apple-begins-the-intel-mac-era/
tags:
  - hardware
  - computing
  - history
---

Steve Jobs opened Macworld Expo on January 10, 2006 at the Moscone Center in San Francisco with news that many people still found hard to believe: the first Intel-based Macs were ready. The new iMac went on sale the same day, and a new laptop called the MacBook Pro was promised for February.

When Jobs first announced the switch from PowerPC to Intel at WWDC in June 2005, he gave the transition two years. Seven months later, two of the most important machines in the lineup have already moved.

## The machines

The iMac keeps its familiar all-in-one design, but inside it now has an Intel Core Duo at 1.83 or 2.0 GHz. The 17-inch model costs $1,299 and the 20-inch model $1,699, the same prices as the iMac G5 it replaces. Apple says the new iMac is two to three times faster than the G5 version.

The MacBook Pro replaces the PowerBook G4, and the change of name is a clear signal that Apple wants a clean break. It comes with a 1.67 GHz Core Duo for $1,999 or a 1.83 GHz chip for $2,499, a 15.4-inch screen, a built-in iSight camera and the new MagSafe magnetic power connector.

The Core Duo (codename Yonah) is a dual-core chip built on Intel's 65 nm process. Its two cores share a 2 MB L2 cache, and its power budget is about 31 watts. That number explains the whole move better than any benchmark. IBM's G5 was fast in a desktop tower, but it ran too hot for a laptop, so Apple never shipped a G5 PowerBook. The PowerBook G4 stopped at 1.67 GHz while Intel's Pentium M laptops kept improving. Apple was not short of good ideas; it was short of a chip roadmap for thin machines.

## The software problem

The real engineering problem is software. PowerPC and x86 are completely different instruction sets, so a program compiled for one cannot run on the other. Apple's answer has two parts.

The first is **Rosetta**, a dynamic binary translator built into Mac OS X for Intel. When you start a PowerPC application, Rosetta translates its instructions into x86 code while the program runs, and caches the result. It works without the user doing anything, and it is based on technology licensed from a company called Transitive. Translation has a cost, though. Ordinary applications such as Microsoft Office 2004 feel fine, but heavy programs that depend on the G4's AltiVec vector unit run noticeably slower, and Rosetta does not support some code at all, such as kernel extensions.

The second is the **Universal Binary**, a "fat" application bundle that contains both PowerPC and Intel code. Mac OS X picks the right version at launch. Developers build these with Xcode 2.1 or later, which Apple released at WWDC 2005. All of Apple's own applications, including iLife and the professional apps that are being updated, are moving to Universal format. For a developer with clean Cocoa code, the port can be a recompile. For one with old Carbon code, endian assumptions or hand-written AltiVec routines, it is real work.

## What is still uncertain

The big question is the professional software that many Mac buyers depend on. Adobe has not shipped Intel-native versions of Photoshop and the rest of Creative Suite, and Microsoft has not given a date for a Universal version of Office. Until they do, a professional who buys a MacBook Pro will run some key tools through Rosetta. The Power Mac and the PowerBook's smaller siblings also still use PowerPC chips.

## My view

I think this is the right decision, even if it is a painful one for people who loved the PowerPC story. Apple has done a CPU switch before, from 68k to PowerPC in 1994, and it is clearly using that experience: a translator for the old code, a fat binary for the new, and a short timeline. The interesting side effect is that a Mac now uses the same processor as a Windows PC. Apple says it will not sell or support Windows, but I expect someone will try to boot it very soon.

## Afterwards

The Mac mini received Intel Core Solo and Core Duo processors on February 28, 2006. Boot Camp, a free utility that let Intel Macs boot Windows XP natively, entered public beta on April 5, 2006. Parallels Desktop for Mac followed as the first commercial virtualization product for Intel Macs. The Mac Pro, replacing the Power Mac G5 tower, was announced on August 7, 2006 with dual Intel Xeon 5100 (Woodcrest) processors, so the whole Mac lineup moved in about 14 months instead of the 24 months Jobs had announced. IBM acquired Transitive, the company behind Rosetta's technology, in 2008.

Adobe Creative Suite 3, shipping in April 2007, was the first Intel-native version of Photoshop, Illustrator and InDesign, so CS2 users on Intel Macs ran Adobe's tools under Rosetta for more than a year. VMware Fusion followed in August 2007, Boot Camp became part of Mac OS X 10.5 Leopard on October 26, 2007, and Microsoft Office 2008 (January 2008) was the first Universal Binary version of Office. In June 2020, Apple announced the move from Intel to Apple Silicon (ARM-based M-series chips), using the same strategy again with Universal 2 binaries and Rosetta 2.
