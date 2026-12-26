---
title: VMware Fusion Brings Virtualization to Intel Macs
excerpt: "VMware Fusion let Intel Macs run Windows or Linux beside Mac OS X without rebooting; the post explains why virtualization became an everyday developer tool."
date: 2007-08-15
permalink: /posts/2007/08/vmware-fusion-brings-virtualization-to-intel-macs/
tags:
  - hardware
  - computing
  - history
---

VMware Fusion 1.0 went on sale on 6 August, almost exactly a year after VMware first announced it and after about seven months of public beta testing. It costs $79.99, and there is a free 30-day trial. Fusion lets an Intel Mac run Windows, Linux and other x86 operating systems in a window next to Mac OS X. VMware is not first here, but VMware has been doing virtualization on PCs and servers since the late 1990s, and its arrival tells us the Mac is now a serious platform for this kind of software.

## Why this is possible at all

Two years ago, running Windows on a Mac meant emulation. Virtual PC on a PowerPC Mac had to translate every x86 instruction into PowerPC code, and it was painfully slow. Apple's move to Intel processors changed that. A virtual machine on an Intel Mac runs most guest code directly on the real processor. The virtualization layer only steps in for privileged operations, such as access to hardware or memory management. The Core Duo and Core 2 chips in current Macs also include Intel's VT hardware support, which makes this job simpler.

The result is that Windows in a virtual machine is fast enough for ordinary work: Office, a web browser with Internet Explorer for testing, or a business application that only exists for Windows.

## Three ways to get Windows on a Mac

Fusion enters a market with two existing options.

**Boot Camp**, which Apple released as a beta in April 2006, installs Windows on its own partition. Windows then runs at full native speed with full graphics support, but you have to restart the computer to switch systems.

**Parallels Desktop for Mac** arrived in June 2006 and was the first popular virtualization product for Intel Macs. It has had a year to mature, it has a loyal user base, and its Coherence mode shows Windows applications as separate windows on the Mac desktop. Parallels released version 3.0 this summer.

**Fusion** answers with Unity, a mode in which Windows applications appear as normal windows next to Mac applications, work with Exposé and minimise to the Dock. Early reviews put Unity slightly ahead of Coherence, while saying that Parallels is still better at mixing the two systems in other ways. Fusion also supports 64-bit guest systems on Macs with 64-bit processors, gives a virtual machine more than one processor, and can run ready-made virtual appliances from VMware's marketplace. It can also use an existing Boot Camp installation as a virtual machine, so you can boot Windows natively for games and run the same installation inside Mac OS X for everything else. In the release candidate, Windows Vista had to be reactivated after each switch, and VMware says it will fix this.

## Why developers should care

For people who write software, the most useful thing about a virtual machine is not Windows. It is the fact that a whole computer becomes a file. You can take a snapshot before a risky change and go back if something breaks. You can keep a clean test system for each browser version, or a Linux server identical to the one in production, on the same laptop. You can break a virtual machine without worrying about your real one.

That changes the Mac's position. Until now, many developers who liked Mac OS X still needed a Windows PC or a Linux box under the desk. A MacBook Pro with Fusion or Parallels can be the whole lab.

## My view

Competition is the best news here. Parallels moved fast while it was alone, and now it has a rival with years of experience in virtualization. Both products will improve, and prices are already low. I expect Fusion to win many technical users because they already use VMware on Windows and Linux and can move virtual machines between platforms. Parallels may stay stronger with home users who simply want Windows applications to feel at home on the Mac.

## Afterwards

Virtualization became a normal part of software development, security testing and infrastructure work. Containers later took over many lightweight deployment uses, but full virtual machines remained important when strong isolation and complete operating systems mattered.

**Sources:** [VMware Announces Fusion 1.0 Release (TidBITS, 6 August 2007)](https://tidbits.com/2007/08/06/vmware-announces-fusion-1-0-release/), [VMware Fusion 1.0 review (TechRadar)](https://techradar.com/reviews/pc-mac/software/utilities/other-software/vmware-fusion-1-0-38373/review)
