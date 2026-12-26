---
title: 'Why Do Computers Use 1s And 0s?'
excerpt: "Why computers use binary, followed through a single byte: reliable two-state switches, the ways to read 97 as text, colour or sound, and how gates add."
date: 2023-02-03
permalink: /posts/2023/02/why-do-computers-use-1s-and-0s/
tags:
  - computer-science
  - hardware
  - computing
---

Here is one byte from somewhere in a computer's memory:

`01100001`

What is it? It may be the letter a. It may be a dark shade of grey, or a very short moment of music, or half of an instruction to the processor. The memory cannot tell you, because it holds only eight small switches, some on and some off. So why did we choose such a poor alphabet, and how can everything on the screen be written in it?

## Why not ten?

We count with ten digits, so a machine with ten states for each digit would seem more natural. Let us try to build one with a voltage between 0 and 1: the digit 7 will be 0.7 volts, and 8 will be 0.8. Now we measure a wire and find 0.76 volts. Is it a 7 that has risen a little, or an 8 that has dropped? A bit of heat, electrical noise or a small difference between two transistors is enough to turn one into the other.

With only two states, we can say that everything below the middle is 0 and everything above it is 1. The same disturbance does no harm now. A 1 that was sent as 0.9 volts and arrives as 0.84 is still clearly a 1, and the next circuit can send it on as a fresh one, so that small errors do not add up.

A transistor suits this well, because it works as a tiny switch: with enough voltage it conducts, with less it does not. Using it only as "on" or "off" wastes much of what it can do. In return, billions of them can sit on one chip and work reliably for years.

## Reading the byte as a number

Two digits are enough for any number, by the same rule that we use with ten. In binary, the places are worth 1, 2, 4, 8 and so on, doubling each time. For our byte:

| Place value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| Bit | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

64 + 32 + 1 = 97. With all eight bits at 1 we would have 255, so a byte has 256 different values.

## Four ways to read 97

Everything else is a matter of agreement about what the numbers mean.

**As text**, 97 is the letter a. A table called ASCII gives a number to each character: A is 65, B is 66, a space is 32. The word "Hello" is stored as 72, 101, 108, 108, 111. Unicode continues the same idea for nearly all the writing systems of the world.

**In a picture**, 97 can be the amount of red, green or blue in one dot, where 0 is none and 255 is full. If all three are 97, the dot is dark grey. A picture of 1920 × 1080 dots needs three such numbers for each of its two million dots, about six megabytes before any compression.

**In sound**, a number is the height of the wave at one instant. A CD keeps 44,100 of these for every second. Played in order through a loudspeaker, they become the music again.

**In a program**, the pair `10110000 01100001` tells an x86 processor to put the value 97 into one of its registers. The first byte is the order and the second, our byte, is the value. Compilers turn the code people write into long lists of such numbers.

So the byte itself has no meaning. If you open a photograph in a text editor, you see this directly: the editor reads the colours as letters and shows you a page of nonsense.

## How switches add

To calculate with these numbers, transistors are joined into small circuits called gates. An AND gate gives 1 only if both of its inputs are 1. An XOR gate gives 1 if exactly one of them is.

These two are already enough to add two bits. The four cases are 0 + 0 = 0, 0 + 1 = 1, 1 + 0 = 1, and 1 + 1 = 10, which is two in binary. Look at the last digit of each result: it is 1 when exactly one input is 1, which is XOR. The carry to the next place is 1 only when both are, which is AND. Put such circuits in a row, with a little extra for the carry that comes in, and you can add numbers of any length.

With adders, comparisons and some memory, engineers build a processor, and it repeats these small steps billions of times per second. (The [Microprocessors course](/teaching/microprocessors/?lang=en) shows how the parts are put together.) It never knows whether it is brightening a photograph or counting money: it adds 1 to `01100001` and gets `01100010`, and whether that is a slightly lighter grey or the letter b is for us to say.
