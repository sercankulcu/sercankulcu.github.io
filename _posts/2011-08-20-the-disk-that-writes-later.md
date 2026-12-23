---
title: "The Disk That Writes Later"
excerpt: "When Linux says a file is written, it is often still in memory. What dirty_background_ratio does, when to lower it, and what it can never promise."
date: 2011-08-20
permalink: /posts/2011/08/the-disk-that-writes-later/
tags:
  - open-source
  - software
  - embedded-systems
  - engineering
---

Copy a large file on Linux, and the command finishes surprisingly fast. The light on the disk keeps blinking for another ten seconds. The program has said "done," and the disk does not agree.

Both of them are right. Linux does not send your data straight to the disk. It writes it into memory first, into the *page cache*, and marks those pages as **dirty**, which means that they are newer than the copy on the disk. A thread in the kernel writes them out later. This is a very good arrangement. Memory is much faster than a disk, several small writes can be joined into one large one, and a temporary file that is deleted quickly may never reach the disk at all.

The interesting question is what "later" means.

## Four numbers

The answer is in `/proc/sys/vm`, in four small files:

| File | Usual default | Meaning |
|---|---|---|
| `dirty_background_ratio` | 10 | When this percentage of available memory is dirty, the kernel starts writing in the background |
| `dirty_ratio` | 20 | At this percentage, a program that writes has to stop and write out data itself |
| `dirty_expire_centisecs` | 3000 | Data that has been dirty for 30 seconds is old enough to be written |
| `dirty_writeback_centisecs` | 500 | The kernel wakes up every 5 seconds to look for old data |

The first two are the ones you feel. Below the background limit nothing special happens. Above it, the kernel works quietly while your program continues. If the program is faster than the disk, the amount of dirty data keeps growing until it reaches the second limit, and then the program suddenly becomes as slow as the disk. This is the moment when a server that was fine a second ago stops answering.

## Starting earlier

Ten percent was chosen when memory was small. On a machine with 8 GB available, it means that about 800 MB can pile up before the background work even starts. An ordinary disk needs eight seconds or more to write that much. You can ask the kernel to begin earlier:

```
echo 1 > /proc/sys/vm/dirty_background_ratio
```

You have to be root, and the value is lost at the next restart unless you also put `vm.dirty_background_ratio = 1` into `/etc/sysctl.conf`. Now the disk works more often and in smaller pieces, and the distance to the painful second limit is longer. On machines with a lot of memory even one percent is too much, and for them there is `dirty_background_bytes`, which takes an exact number of bytes. You can use only one of the two at a time. When you set one, the other becomes zero.

There is a price. If you write more often, fewer writes can be joined together, and a file that lives for five seconds may now be written to the disk for nothing. On a small device with flash memory, that also means more wear. So measure before and after. You can watch the two interesting numbers while your program runs:

```
grep -E "Dirty|Writeback:" /proc/meminfo
```

One note for people who read older articles, including my own notes. They say that this work is done by a group of threads called `pdflush`. Since kernel 2.6.32, from December 2009, each disk has its own flusher thread, so that one slow disk does not hold up the others. The settings have kept their names.

## What it does not promise

It is easy to believe that a lower number makes your data safe. It makes the dangerous window smaller, but there is still a window. If the power goes out, whatever is dirty at that moment is lost, whether the limit was one percent or ten.

If a piece of data really must be on the disk, the program has to say so itself by calling `fsync()` and waiting for the answer. The four numbers in `/proc` decide how the kernel behaves when nobody has asked for anything in particular, and most programs never ask.
