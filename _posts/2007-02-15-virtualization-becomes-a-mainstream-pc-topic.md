---
title: Virtualization Becomes a Mainstream PC Topic
excerpt: "How Intel VT-x and AMD-V brought hardware virtualization to ordinary PCs by 2007, and how it led to VMware ESX, Amazon EC2, Xen and Hyper-V."
date: 2007-02-15
permalink: /posts/2007/02/virtualization-becomes-a-mainstream-pc-topic/
tags:
  - software
  - cloud
  - computing-history
---

A virtual machine is a complete computer made of software: it has its own processor state, memory, disk and network card, and it runs a normal operating system that does not know it is sharing the hardware with others. The idea is old, IBM mainframes did it in the 1970s, but until recently it was a specialist topic on the PC. That is changing quickly.

## The hardware caught up

The x86 architecture was not designed to be virtualized. A few privileged instructions behave differently in user mode instead of causing a trap, so a hypervisor cannot simply catch them. VMware solved this years ago with binary translation: it scans the guest's kernel code and rewrites the problem instructions on the fly. It works surprisingly well, but it is very complex software.

Intel and AMD have now added support in the processor itself. Intel shipped VT-x in the Pentium 4 662 and 672 in November 2005, and AMD shipped AMD-V in its socket AM2 Athlon 64 processors in May 2006. Both add a new mode in which the hypervisor runs "below" the guest kernel. The guest can run its privileged instructions normally, and the sensitive ones trap to the hypervisor, which handles them and returns.

Today many Core 2 and Athlon 64 X2 processors in ordinary shops have this support. Not all of them: some cheaper models have it switched off, and some motherboards disable it in the BIOS by default. So it is worth checking the exact model before buying a machine for this purpose.

## Who is using it

The most visible use is on Apple's new Intel Macs. Parallels Desktop for Mac, released in June 2006, runs Windows in a window next to Mac OS X, and it uses VT-x. For people who want a Mac but still need one Windows program for work, that is a strong argument.

On Windows and Linux there are now several free options. VMware Player and the free VMware Server can run existing virtual machines. Microsoft made Virtual PC free last year, and Virtual PC 2007 is close to release. InnoTek released an open-source edition of VirtualBox in January 2007. For a developer this means testing on three operating systems without three computers, or keeping a clean test machine that can be reset in seconds.

On servers the motivation is money. Many servers use only a small part of their processor time. VMware ESX Server lets a company run many of these lightly used servers on one strong machine, with less power, less space and easier backup.

## Xen and the cloud

The open-source Xen hypervisor took another path. It used paravirtualization: the guest kernel is modified so that it calls the hypervisor directly instead of using the problem instructions. That is fast, but it needs a changed kernel, so it works well for Linux and not for Windows. Xen 3.0 can use VT-x and AMD-V to run unmodified guests as "hardware virtual machines" as well.

Amazon's Elastic Compute Cloud (EC2), in beta since August 2006, rents Xen virtual machines by the hour. Its guests are paravirtualized Linux systems. Microsoft also plans its own hypervisor, code-named "Viridian", for the next Windows Server, and it will require 64-bit processors with hardware virtualization.

## Why I think it matters

For me the important point is that the operating system is no longer the lowest layer of software on the machine. A whole OS becomes a file that can be copied, paused, moved to another computer or thrown away. That changes how we test software and how we deploy servers, and it makes kernel experiments much less risky, because a broken virtual machine costs nothing. I expect virtualization to become a normal, almost boring part of every server within a few years. The [Operating Systems course](/teaching/operating-systems/?lang=en) covers the concepts behind this in more detail.

## Afterwards

VMware Workstation 6 came out in May 2007, and VMware Fusion launched in August 2007 to compete with Parallels on the Mac. VMware's revenue exceeded $1 billion in 2007, mostly from server virtualization. In February 2008 Sun Microsystems agreed to acquire InnoTek and VirtualBox, and Microsoft's Hyper-V arrived with Windows Server 2008, bringing a hypervisor into the standard server operating system. By April 2008, Parallels Desktop for Mac had sold over one million copies.

**Sources:** [Intel Delivers New Era For Virtualization](https://www.intel.com/pressroom/archive/releases/2005/20051114comp.htm), [Announcing Amazon Elastic Compute Cloud (Amazon EC2) - beta](https://aws.amazon.com/about-aws/whats-new/2006/08/24/announcing-amazon-elastic-compute-cloud-amazon-ec2---beta), [Parallels Desktop virtualization for Apple Mac surpasses one million units sold](https://macdailynews.com/2008/04/24/parallels_desktop_virtualization_for_apple_mac_surpasses_one_million_units/)
