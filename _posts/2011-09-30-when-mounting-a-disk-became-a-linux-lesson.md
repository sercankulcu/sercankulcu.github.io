---
title: "When Mounting a Disk Became a Linux Lesson"
excerpt: "A slow NTFS disk and ntfs-3g in 2011 became a lesson on leaky abstractions, shaky causal conclusions, systems near capacity and when to stop digging."
date: 2011-09-30
permalink: /posts/2011/09/when-mounting-a-disk-became-a-linux-lesson/
tags:
  - open-source
  - debugging
  - engineering
  - memories
---

Some technical problems begin with a sentence so innocent that you already know the evening is lost: "I just need to write something to this disk." The disk was NTFS, the system was Linux, and the tool was `ntfs-3g`. Mount the disk, copy the files, continue with life. Instead, the computer slowly became heavy and unresponsive, and every operation seemed to require negotiation.

## The complaint

In September 2011 I wrote an angry little entry about `ntfs-3g`. Because it runs in user space, it was using an uncomfortable amount of CPU on my system, and it got especially bad when the disk was around 88 percent full. Writes became painfully slow, other programs became hard to use, and the whole machine felt stuck. The exact behaviour depended on that machine, that version and that workload, and probably on details I was not measuring. But the experience was real: I wanted to write files, and instead I was watching the operating system suffer.

"Copy this file" sounds like one action. Underneath, metadata changes, buffers fill, the filesystem decides where each block goes, and free space starts to matter. In my case a compatibility layer was also translating a Windows filesystem format outside the kernel, with a trip between user space and kernel space for each operation.

At university we learn systems as clean layers: application, operating system, filesystem, device. Each one sits politely on the one below. That picture holds until performance collapses. Then you notice the filesystem because the CPU is suddenly busy, and free-space handling because writes slow down. The user sees "just a disk"; the system is working hard to keep that illusion alive.

## Download, compile, strip

I did what Linux encourages you to do when software annoys you: I downloaded the source. Maybe the packaged version was the problem; maybe different compiler options would help. With open source, the distance between "this is annoying me" and "I am compiling filesystem software at night" is surprisingly short.

So I built `ntfs-3g` myself and then ran `strip ntfs-3g`. In my note I wrote that things seemed somewhat better afterwards, and that at least I could keep writing until the disk filled further.

I would be more careful with that conclusion now. `strip` removes symbol and debugging information and makes the binary smaller; it is not a switch for runtime speed. Any improvement could have come from the fresh build, different build options, caching, or a workload that was simply not identical. I ran no controlled benchmark. I was trying to make the machine usable, not writing a paper.

That gap between "this fixed it" and "this happened together with an improvement, once, on my machine" is where a lot of engineering folklore comes from. Learning to ask what else changed, and whether it can be reproduced, takes years. In 2011 I knew enough Linux to be dangerous: no longer afraid of the system, but not yet wise enough to avoid turning every problem into an investigation.

## When "interesting" takes over

A normal user sees a slow disk and says, "this is slow." An engineer says, "interesting," and that word has destroyed many evenings. It leads to logs, process lists, source packages and compiler output, until after midnight you no longer care about the files, only about why they were hard to copy. There is always a deeper layer, and at some point you need enough understanding to decide, not complete understanding.

## Capacity is a region

The 88 percent detail stayed with me. A disk with plenty of free space and a disk close to full are the same disk on paper, but they behave differently. Memory at 40 and at 98 percent, or a network at light load and near saturation, are similar cases. A system does not have to be completely full to become unhealthy, and margin looks wasteful right up to the moment you need it.

Linux was frustrating me and teaching me at the same time. It makes mechanisms visible, sometimes more visible than you wanted: you learn about filesystems because something will not mount, and about processes because one has taken over the machine. When computers are a hobby, that is wonderful. When you have a deadline and need the disk to work, it is an obstacle. Part of professional work is knowing which of the two you are facing. That evening I chose the hobby: download, compile, strip, fill the disk further, watch.

The [Operating Systems course](/teaching/operating-systems/?lang=en) on this site covers filesystems and the kernel work behind a simple file copy.
