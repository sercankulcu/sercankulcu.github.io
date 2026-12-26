---
title: 'When Solid State Drives Start To Feel Real'
excerpt: "Why SSDs felt transformative in December 2009: microsecond reads, X25-M pricing against hard drives, TRIM and wear-leveling, and the case for a system drive."
date: 2009-12-13
permalink: /posts/2009/12/when-solid-state-drives-start-to-feel-real/
tags:
  - hardware
  - computing
  - technology
---

Press the power button on an ordinary computer and listen. The disk spins up with a low whine, and then the clicking starts. Every click is a small arm moving a read/write head to another place on a plate that turns 5,400 or 7,200 times a minute. It sounds like a computer thinking, but the processor is mostly doing nothing at that moment. It is waiting for the arm.

On a machine with a solid-state drive the clicking is gone, and the desktop appears before you have settled in your chair. An SSD keeps its data in flash memory chips and has nothing that moves.

## A second and a minute and a half

One movement of the arm takes about 8 to 10 milliseconds on a 7,200 RPM drive. An SSD answers a small read in a fraction of a millisecond, roughly a hundred times faster. Let us stretch these numbers. If the SSD needed one second to hand you a page, the hard drive would need more than a minute and a half.

Starting a computer means asking for thousands of such pages: a small configuration file here, a piece of a library there, each at a different place on the disk. Take 5,000 of them. At 10 milliseconds each, the arm alone costs 50 seconds. At a tenth of a millisecond, the same work takes half a second. Real systems are cleverer than this and read ahead where they can, but the calculation shows where the time goes.

It also explains why an old computer can feel new after the change. If its processor has been spending its time waiting for storage, a faster processor would only have waited faster.

## Three dollars a gigabyte

The drive that made people take SSDs seriously was Intel's X25-M, released in 2008. The 80 GB model now costs around $250, and OCZ's Vertex, with its Indilinx Barefoot controller, is the main alternative. That is about $3 for each gigabyte. The cheapest 2 TB hard drives cost around $150, or roughly 8 cents a gigabyte, so the silence costs about forty times more.

If you have 500 GB of photographs and films, the numbers settle the question. On SSDs they would cost you about $1,500, and on a hard drive less than $40.

The operating system, the programs and the files you are working on fit into 80 GB, and they are precisely the things that are read in thousands of small pieces. So the sensible arrangement at the end of 2009 is one of each: a small SSD for the system, and a large, cheap disk that keeps the films.

## Not all of them are good

Before spending $250, it is worth asking which controller is inside. Flash has an awkward habit: it cannot simply write over old data but has to erase a whole block first. A drive with a poor controller is quick when it is new and becomes much slower when it has been filled once, because it has to clean up while you wait. The TRIM command helps by telling the drive which blocks are no longer needed. Windows 7 supports it, and support is on its way into the Linux kernel.

The other worry is wear. The usual kind of flash, MLC, survives around 10,000 writes per cell. But the controller spreads the writes over the whole drive, so 80 GB written 10,000 times makes 800,000 GB. If you write 20 GB every day, which is a lot, that is enough for more than a hundred years. In practice the drive writes more than you ask it to, but even if it wrote ten times as much, about eleven years would remain. For a busy database server the question is a serious one, but for most of us it is not.

## The laptop's case

The argument is strongest in a laptop. If it falls while the disk is spinning, the head can touch the plate, and the data may be gone. An SSD survives an ordinary fall without noticing, though the screen may not. It also uses less power, which the battery will appreciate.

The price will come down, as it does with other chips, and in a few years 80 GB will cost a fraction of what it costs now. But for most computers it is the most useful single upgrade available, and no chart argues for it as well as the first morning on which you press the button and do not have to wait for the arm.
