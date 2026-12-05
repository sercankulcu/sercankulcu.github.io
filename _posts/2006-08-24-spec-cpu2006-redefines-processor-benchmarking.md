---
title: SPEC CPU2006 Redefines Processor Benchmarking
excerpt: "SPEC CPU2006 replaced CPU2000 with 29 real workloads, normalized scores and base/peak runs; see how it became the standard for comparing processors."
date: 2006-08-24
permalink: /posts/2006/08/spec-cpu2006-redefines-processor-benchmarking/
tags:
  - hardware
  - computing
  - history
---

The Standard Performance Evaluation Corporation (SPEC) released SPEC CPU2006 on August 24, replacing SPEC CPU2000, which came out in December 1999. Six years is a long time in processor design. CPU2000 was sized for the machines of 2000, and on a modern chip many of its programs sit comfortably in cache. A benchmark that no longer stresses the memory system starts to measure cache size and compiler tricks more than the behaviour of real applications. SPEC has said CPU2000 will be phased out over about six months.

## What is in the suite

CPU2006 has two parts. CINT2006 holds 12 integer programs written in C and C++. CFP2006 holds 17 floating-point programs written in C, C++, Fortran, or a mix of C and Fortran. That makes 29 programs in total, and the important word is "programs". These are not small synthetic loops. They are real applications, compiled from source and run to completion:

- gcc, the compiler itself
- bzip2 for compression
- h264ref, an H.264 video encoder
- perlbench, the Perl interpreter
- astar, a path-finding algorithm
- namd, a molecular dynamics simulation
- milc, a lattice simulation from quantum chromodynamics

These programs have very different memory access patterns and instruction mixes. A pointer-chasing interpreter and a dense floating-point kernel stress a processor in completely different ways, and a good suite needs both. The workloads are also larger and run longer than in CPU2000, so they should stay meaningful for a few hardware generations.

## How a score is made

Every result is a ratio against a reference machine: a Sun Ultra Enterprise 2 workstation with one 296 MHz UltraSPARC II processor. If a benchmark runs ten times faster than on that Sun, it scores 10. The ratios of all programs in a suite are combined with a geometric mean, so a single benchmark cannot dominate the final number.

There are two kinds of measurement. The speed metrics (SPECint2006 and SPECfp2006) ask how fast one copy of each program finishes. The rate metrics (SPECint_rate2006 and SPECfp_rate2006) run many copies at once and measure throughput, which matters more for servers with several cores.

Each metric also comes in two flavours. A **base** result uses one conservative set of compiler options for every program in the suite. A **peak** result allows different options for each benchmark, including feedback-directed optimization, where the compiler first runs the program to learn its behaviour and then recompiles it. In neither case may the vendor change the source code. Peak numbers are usually higher but harder to reproduce in ordinary software, so base is the fairer figure when you compare machines.

One welcome change is in the tools: the harness now records the compiler flags used in each run. That matters, because compiler vendors put a lot of effort into SPEC scores, and people have long asked whether a high score shows a good compiler or a compiler tuned for these exact programs. Clear flag reporting does not end that debate, but it makes results easier to check.

The suite costs $800, $400 as an upgrade from CPU2000, and $200 for qualified educational institutions.

## Why it matters now

The timing is good. Intel's Core 2 Duo appeared only weeks ago, AMD's Athlon 64 X2 is in many desktops, and both companies talk about dual-core and soon quad-core chips. Clock speed alone no longer tells you much. A shared, public, source-based benchmark with strict reporting rules is exactly what buyers and researchers need while the architectures change this fast.

My own view: no benchmark tells you how your program will run, and CPU2006 scores will be misused in marketing like every score before them. Still, I would much rather argue about results from 29 real programs with published flags than about a vendor's favourite demo.

## Afterwards

SPEC CPU2006 results became standard in processor press releases, architecture papers and purchasing decisions for about a decade. When AMD's Bulldozer architecture underperformed in 2011, journalists used SPEC CPU2006 integer scores to measure the gap against Intel's Sandy Bridge. When ARM servers appeared in the early 2010s, their CPU2006 scores against Intel Xeon gave one of the first standard comparisons across architectures. SPEC CPU2017, released in June 2017, finally replaced CPU2006.

**Sources:** [SPEC CPU2006 press release (SPEC, 24 August 2006)](https://ftp.spec.org/cpu2006/press/release.html), [SPEC CPU2006: Read Me First](https://spec.org/cpu2006/Docs/readme1st.html)
