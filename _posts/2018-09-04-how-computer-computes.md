---
title: 'How a Computer Computes'
excerpt: "How a CPU runs code: the fetch-decode-execute cycle, registers, the cache hierarchy, speculative execution behind Spectre, and why all data is binary."
date: 2018-09-04
permalink: /posts/2018/09/how-computer-computes/
tags:
  - hardware
  - computer-science
  - education
---

A computer looks complicated from the outside, but its basic operation can be described with a simple cycle repeated billions of times per second. Understanding that cycle helps explain why software behaves the way it does — why some operations are fast, others slow, and what actually happens when code runs.

This year gave a good reason to look at that cycle again. The Spectre and Meltdown attacks published in January did not exploit a bug in any program. They exploited the way processors themselves run programs, so making sense of them starts with the basics.

## The fetch-decode-execute cycle

At the center of computation is the CPU. A program is stored as a sequence of instructions in memory. The CPU repeatedly does three things:

1. **Fetch** — read the next instruction from memory
2. **Decode** — determine what the instruction means
3. **Execute** — carry out the operation

This cycle runs continuously. A modern processor can complete several billion of these cycles per second, often executing multiple instructions in parallel through a technique called pipelining.

Inside the processor, **registers** are very small, very fast memory locations — a handful of slots that hold the values currently being worked on. The **arithmetic logic unit** (ALU) performs mathematical and logical operations. The **control unit** coordinates which instruction runs next and how data moves between registers, the ALU, and memory.

## Following one line of code through the machine

A programmer may write something as simple as:

```java
a = b + c;
```

This looks like one operation. But the CPU may need four or five separate steps to execute it:

```
LOAD  R1, [address of b]   // copy b from memory into register R1
LOAD  R2, [address of c]   // copy c from memory into register R2
ADD   R3, R1, R2           // add R1 and R2, store result in R3
STORE R3, [address of a]   // write R3 back to memory where a lives
```

The compiler or interpreter translates the high-level line into these lower-level instructions automatically. The programmer does not need to think in registers, but knowing this layer exists helps explain things that would otherwise seem mysterious — like why accessing a value repeatedly in a tight loop is faster than reading it from disk each time, or why a function call has overhead.

## Memory is a hierarchy

RAM holds programs and data that are currently active. It is fast compared to disk storage, but slow compared to registers. Modern processors bridge this gap with **cache memory** — small, fast memory layers (L1, L2, L3) that sit between the registers and main RAM.

When the CPU needs a value, it first checks the cache. If the value is there (a cache hit), it is retrieved quickly — typically 4 cycles for L1, 12 cycles for L2, 30–40 cycles for L3. If not (a cache miss), the processor must fetch it from RAM, which takes 100–300 cycles depending on the hardware. This is why the order in which a program accesses memory can matter more than the number of operations it performs.

## Guessing ahead: speculative execution

Waiting 200 cycles for memory is a long time for a processor that could finish several instructions per cycle. So modern CPUs do not wait. When they reach a branch, such as an `if` whose condition depends on a value still coming from memory, a **branch predictor** guesses which way it will go, and the processor starts executing that path straight away. If the guess was right, the work is already done. If it was wrong, the results are thrown away and the processor continues on the correct path, as if nothing had happened. Branch predictors are right well over 90% of the time on typical code, which is why this trick, common in desktop processors since the mid-1990s, gives such a large speed-up.

The phrase "as if nothing had happened" is where Spectre and Meltdown come in. The discarded instructions leave no trace in registers, but they can leave a trace in the cache: a value they loaded is now cached, and loading it again is measurably faster. An attacker can arrange for the wrongly executed instructions to touch memory at an address that depends on a secret, and then time memory accesses to find out which address it was. Meltdown used this to read kernel memory from an ordinary program on many Intel processors. Spectre tricks the branch predictor into making a victim program speculatively read its own secrets.

The fixes show how deep the problem goes. Operating systems now separate kernel and user memory more strictly (the Linux change is known as KPTI), which makes every system call a little more expensive. Browsers reduced the precision of their timers. Processor makers released microcode updates and promised hardware changes in future designs. None of these remove speculation, because without it processors would lose a large part of their performance. The abstract model that programmers learn, with instructions running one after another and each process seeing only its own memory, is still what the processor promises. Spectre showed that the promise holds for results but not for timing.

## Everything is binary

At the lowest level, all data is represented as patterns of bits — 0s and 1s. Numbers, letters, images, audio, program instructions — all of it ultimately becomes binary data that the hardware processes.

The letter A might be stored as `01000001` in ASCII. The integer 42 becomes `00101010`. A floating-point number like 3.14 follows a different encoding. A program instruction that says "add these two values" has its own binary representation that the CPU recognizes during the decode step.

Programming languages exist precisely to hide this level from developers. But the binary layer is always there, executing beneath every abstraction.

## Why this matters

A screen can show a photograph, a game, or a complex document. Underneath, the machine is still performing very small operations — loads, additions, comparisons, stores — at enormous speed. The complexity we see in software is not a property of the hardware. It grows from simple steps repeated many times, structured carefully by compilers and operating systems and runtime environments that most programs never need to think about.

That is one of the things I find genuinely interesting about computing. The gap between what a programmer writes and what the machine executes is enormous. But each layer of that gap exists for a clear reason, and following one line of code all the way down is a useful exercise at least once. The [Microprocessors course](/teaching/microprocessors/?lang=en) goes deeper into registers, instruction execution and memory.
