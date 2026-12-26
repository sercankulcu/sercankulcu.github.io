---
title: 'Meltdown Spectre And The Cost Of Going Fast'
excerpt: "How speculative execution and cache timing enable Meltdown and Spectre, how KPTI and retpoline mitigate them, and the lesson about hardware optimization."
date: 2018-01-21
permalink: /posts/2018/01/meltdown-spectre-and-the-cost-of-going-fast/
tags:
  - security
  - hardware
  - computer-science
---

On January 3, 2018, Google Project Zero published details of two classes of vulnerabilities affecting almost every modern processor: Meltdown and Spectre. The coordinated disclosure involved Intel, AMD, ARM, the major operating system vendors, and cloud providers — a coordination effort that had been running secretly since June 2017 while patches were developed.

The vulnerabilities affect hardware that ships in hundreds of millions of computers. Understanding why requires understanding a processor optimization that has been in use for decades.

## Speculative execution

Modern processors do not execute instructions in simple sequential order. They predict which instructions will be needed and execute them ahead of time — before the program has determined whether they should actually run. This is speculative execution.

The classic example: when a program reaches a conditional branch (`if x > 0 { ... }`), the processor predicts which branch will be taken and begins executing that branch before evaluating the condition. If the prediction is correct, the result is already computed when needed — a speedup. If the prediction is wrong, the speculatively executed results are discarded, the processor reverts to the correct state, and execution continues from the correct branch.

Architecturally, the discarded speculative results leave no trace. The processor's visible state — registers, memory — is as if the speculation never happened.

The key word is *architecturally*.

## The side channel

What the speculative execution does leave a trace in is the processor's microarchitectural state — specifically, the cache. If speculative execution loads data into the cache, that data remains cached even after the speculatively executed instructions are discarded. The cache is not part of the architectural state that gets rolled back.

An attacker can measure what is in the cache by timing how long memory accesses take. A cache hit (data present in cache) takes from about one to a few tens of nanoseconds, depending on the cache level. A cache miss (data must be fetched from RAM) takes approximately 100 nanoseconds. By timing a series of memory accesses, an attacker can infer which cache lines were populated by speculative execution — and thereby infer the data that was speculatively loaded.

This is the core of both attacks.

## Meltdown (CVE-2017-5754)

Meltdown exploits a race condition between speculative execution and access permission checks on Intel processors. The kernel maps its own memory into each process's virtual address space for efficiency (so that a system call can enter the kernel without switching page tables). These kernel pages are marked inaccessible to user-mode code, and an access to them should cause a fault.

On affected Intel processors, speculative execution proceeds into kernel memory before the access check completes. The check does catch the access and raises a fault — architecturally, the read fails. But during the speculative window, the kernel data was loaded into cache. An attacker can use a timing side channel to infer the kernel data that was speculatively read.

Meltdown allows any unprivileged process to read kernel memory, including other processes' data and cryptographic keys.

**Mitigation:** Kernel Page Table Isolation (KPTI), also called PTI — separating the kernel's page table from user-mode page tables so kernel memory is not mapped at all during user-mode execution. This eliminates the speculative access window. Performance cost: significant for workloads with many system calls (database servers, certain I/O-intensive applications). Early estimates in January 2018 put the slowdown at 5–30% on affected workloads.

## Spectre (CVE-2017-5753, CVE-2017-5715)

Spectre is harder to exploit and harder to mitigate. It exploits speculative execution across security boundaries by training the processor's branch predictor to make incorrect predictions.

A variant 1 attack trains the branch predictor on a bounds check and then exploits the wrong prediction. The attacker can craft an input that causes a program — a web browser's JavaScript engine, for example — to speculatively execute code that reads out-of-bounds data. The read fails architecturally, but leaves a cache trace an attacker can observe.

Variant 2 poisons the branch target buffer — the predictor the processor uses for indirect jumps — causing speculative execution to jump to attacker-controlled code locations in kernel or other privileged contexts.

**Mitigation:** Spectre mitigations are more varied and ongoing. Retpoline is a compiler-level technique that replaces indirect jumps with a construction that avoids the branch prediction mechanism. Microcode updates add new controls (IBPB, IBRS, STIBP) that flush or isolate predictor state at privilege transitions.

## What a Spectre gadget looks like

It helps to look at the actual shape of code that Spectre variant 1 abuses. The Spectre paper uses an example very close to this:

```c
if (x < array1_size)
    y = array2[array1[x] * 4096];
```

This is completely ordinary, correct code. The bounds check makes sure `x` is a valid index before `array1` is read. Architecturally, nothing can go wrong.

The attack has three steps. First, the attacker calls this code many times with valid values of `x`, so the branch predictor learns that the condition is usually true. Second, the attacker removes `array2` from the cache, for example with the `clflush` instruction on x86, and makes sure `array1_size` is also not in the cache. Third, the attacker calls the code with a malicious `x` that points far outside `array1`, at a secret byte somewhere else in the process's memory.

Because `array1_size` must come from slow memory, the processor does not wait. It follows the trained prediction and speculatively reads the secret byte `array1[x]`. It then uses that byte as an index and loads one line of `array2` into the cache. A few hundred cycles later the comparison finishes, the processor sees that the prediction was wrong, and it throws the results away. But one line of `array2` is now in the cache, and which line it is depends on the secret value.

The final step is measurement. The attacker reads `array2[0]`, `array2[4096]`, `array2[2 * 4096]` and so on for all 256 possible byte values, timing each read. One of them is much faster than the others, and its position is the secret byte. This flush-then-time technique is known as Flush+Reload. The multiplication by 4096 places each possible value on a different memory page, so that neighbouring values do not share a cache line and the hardware prefetcher does not blur the result.

Repeat this for the next address and the attacker can read memory byte by byte. The same pattern can appear in a browser's JavaScript engine, which is why browsers made their timers less precise: without a fine-grained clock, the difference between a cache hit and a miss is much harder to see. The software fix for this variant is also local: a fence instruction after the bounds check, or masking the index so that even a speculative access cannot go out of bounds. The difficulty is finding every such pattern in millions of lines of code.

## The architectural lesson

For thirty years, software developers have generally been able to treat the processor as a deterministic machine: given the same inputs and the same architecture, a program produces the same outputs. Security models assumed that two programs could not observe each other's behavior if they ran in separate processes or privilege levels.

Speculative execution violates this assumption in a precise way. The timing of memory operations is observable, and that timing depends on microarchitectural state that crosses security boundaries. An architectural guarantee (access control) was respected while a microarchitectural side effect (cache population) was not.

The mitigations — KPTI for Meltdown, retpoline and microcode patches for Spectre — are software and firmware corrections applied to hardware that was designed, manufactured, and shipped before the problem was identified. This is an unusual situation: a performance optimization built into hardware over decades turned out to contain security assumptions that do not hold. The correction will never be complete in existing hardware; only new processor designs can address the root cause architecturally.

The [Operating Systems course](/teaching/operating-systems/?lang=en) covers virtual memory and the kernel/user boundary that Meltdown attacks.
