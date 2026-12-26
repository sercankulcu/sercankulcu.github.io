---
title: 'Why We Need Operating Systems?'
excerpt: "What an operating system does and why: CPU scheduling, virtual memory, file system abstractions, and the user/kernel boundary that protects programs."
date: 2023-02-02
permalink: /posts/2023/02/why-we-need-operating-systems/
tags:
  - computer-science
  - software
---

You finish a paragraph and press Ctrl+S. Music is playing, a file is downloading in the background, and the document is saved before you have lifted your fingers. It feels like nothing. To see why we need operating systems, it helps to ask what would have to happen if there were none.

Your editor would need to know what kind of disk you have and how to give it orders. It would have to find a free place on that disk without writing over the photographs of another program. While it waited, the music would stop, because the processor would be busy waiting too. And if the editor had a bug, it could destroy the music player's memory, or the whole disk.

Early computers were used more or less like that. One program had the whole machine, an operator loaded it by hand, and when it was finished the next one had its turn. That was acceptable as long as there was only one program at a time. The operating system grew out of the wish to share the machine.

## Sharing the processor

A processor core does one thing at a time. The music, the download and the editor seem to run together because the operating system gives each of them a few milliseconds and then moves on, far too quickly for us to notice.

The part that decides who is next is the scheduler. On Linux it is called the Completely Fair Scheduler: it keeps a record of how much time each program has had and prefers the one that has had the least. When a program has to wait for something, such as a disk or an answer from a distant server, it is put aside and costs nothing until the answer arrives. Most programs spend most of their lives like this. That is why a computer with hundreds of them can still feel idle.

## Sharing the memory

Memory is shared with a small and very successful deception. Each program believes that it has the memory to itself. When the editor and the music player both use the address 0x1000, they mean two different places, because the operating system keeps a table for each program, and the processor translates every address through it.

This brings two advantages. A program cannot read or damage the memory of another one, since it has no address for it. And the operating system can move parts that are not needed to the disk. When the program asks for such a part, the processor raises an alarm called a page fault, the system brings the part back, and the program never knows that it was away. If the address was never valid in the first place, the program is stopped, and a C programmer reads the words "segmentation fault" once again.

## Hiding the disk

On an SSD or a hard disk there are no files, only numbered blocks. Names, folders and dates are an invention of the file system: ext4 on most Linux machines, NTFS on Windows, APFS on a Mac. The editor asks for a file by its name with `open()`, and it does not need to know whether the blocks are on an SSD, on a USB stick or on a server in another building.

Unix carried the idea further. The same `read()` that takes bytes from a file also takes them from the keyboard or from a network connection. Your editor can therefore work with devices that had not been invented when it was written.

## Guarding the door

All this holds only if programs cannot go round it. The processor therefore has at least two modes. Ordinary programs run in user mode, where they may calculate as much as they like but may not touch the hardware. The operating system's core runs in kernel mode, where everything is allowed. When the editor wants to save, it makes a system call: it knocks at a fixed door, the kernel checks whether the request is permitted, does the work and returns.

The door is not perfect, and holes in kernels are found every year. But it is the reason why a crashed program is usually only a crashed program, and not a crashed computer.

## So, Ctrl+S

Put together, your keystroke is one system call after another: the file system chooses the blocks, the scheduler lets the music play on while the disk works, and the memory tables keep everybody apart.

I teach operating systems because all of this is invisible as long as it works (the [Operating Systems course](/teaching/operating-systems/?lang=en) covers these topics in more detail). Most programmers meet it only when something goes wrong, when a program is slow for no visible reason or dies with a strange message. Those moments are much less mysterious if you know who has been doing the work. Many of the ideas are from the 1960s and 1970s, and you use them every time you press save.
