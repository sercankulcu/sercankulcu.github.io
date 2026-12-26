---
title: 'Apple Silicon And The Return Of Processor Diversity'
excerpt: "The Apple M1 in January 2021: why the MacBook Air needs no fan, how Rosetta 2 runs Intel programs, and what the change means for processor diversity."
date: 2021-01-31
permalink: /posts/2021/01/apple-silicon-and-the-return-of-processor-diversity/
tags:
  - hardware
  - technology
---

The new MacBook Air has no fan. You can start a long compilation or export a video, put your ear to the keyboard and hear nothing. For anyone who has used a thin laptop with an Intel processor, where the same work sounds like a small hair dryer, this is the first surprise. The second is that many of the programs on it were made for that Intel processor, and they run anyway.

Apple announced in June 2020 that the Mac would move to processors of its own design. The first three machines, the MacBook Air, the 13-inch MacBook Pro and the Mac mini, arrived in November with a chip called M1. After two months of reviews, both surprises seem to be real.

## Where the fan went

Older Macs were built from separate parts: a processor from Intel, in some models a graphics chip from AMD, and others around them. The M1 puts the processor, the graphics and special units for video, security and machine learning on one piece of silicon. The memory sits in the same package, and the processor and the graphics share it, so a picture does not have to be copied from one to the other.

The processor has eight cores of two kinds. Four are fast, and they come from the family of chips Apple has been developing for the iPhone, where every bit of battery counts. The other four are slower but use much less power, and they take care of the small jobs in the background.

In the Geekbench 5 test, a single fast core beats most Intel laptop chips and competes with many desktop ones. For work that can be divided among many cores, the big processors of Intel and AMD are still ahead. But speed alone is not what people are talking about. The M1 is fast while it stays cool, and tasks that used to empty the battery in four or five hours now run for eight to ten.

## What happens when you double-click

A program for an Intel Mac is a list of instructions in Intel's language, x86. The M1 speaks a different one, ARM. To the new processor, the old program is simply nonsense.

In the best case the developer has prepared for the day. A "universal binary" contains both versions of the program in one download, and macOS picks the right one without asking. Apple's own applications are ready for the M1. Microsoft Office and Chrome had ARM versions within weeks, and Slack has a beta. This is faster than I expected.

If there is only an Intel version, a translator called Rosetta 2 steps in. It turns the x86 instructions into ARM instructions, mostly once, when the program is installed, and not again and again while it runs. The translated program loses some speed, but usually not enough to disturb anybody. You double-click, and it opens.

The third case is less pleasant, and it is waiting mostly for programmers. Docker Desktop exists for the M1 only as a technical preview. Some command-line tools, and packages that contain ready-made x86 parts, do not work yet or need patience. If your daily work depends on them, this is the realistic argument for keeping the Intel machine for some months.

## The chip comes back into view

For most of the last two decades, a programmer could forget which processor was in the machine. You wrote for Windows or for the Mac, and the operating system took care of the rest. For most of that time the answer on the desk was x86 anyway, from Intel or from AMD.

The M1 brings the question back to the desk. How the memory is arranged, how many cores there are and of which kind, how much power each of them may use: these decisions were made in the chip, and the user feels them as a silent laptop and a longer day.

At the same time, Rosetta shows why so few companies have tried this. A better processor is useless if nobody's programs run on it. Apple designs the chip, the operating system and the development tools, so it could change all of them together and build the bridge as well. A maker of Windows laptops buys these pieces from different companies, and cannot simply decide one summer to change the language of the machine.

That is also why I would not yet call it the end of an era. The approach clearly works in a laptop, and in Apple's laptop. Whether Intel and AMD will now have to change their own priorities, or whether this will remain a pleasant island for Mac users, is still open. For the present, the industry has been reminded that there is more than one good way to build a processor, and the reminder makes no noise at all.
