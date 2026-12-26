---
title: Meltdown and Spectre Expose CPU Speculation Risks
excerpt: "How Meltdown and Spectre turned CPU speculation and caches into security holes, and why fixing them took changes across hardware, OS, browsers and cloud."
date: 2018-01-15
permalink: /posts/2018/01/meltdown-and-spectre-expose-cpu-speculation-risks/
tags:
  - hardware
  - computing
  - history
---

Meltdown and Spectre became public at the beginning of this month and have already changed how many engineers think about processor performance. The vulnerabilities were disturbing because they did not look like ordinary software bugs. They came from the techniques modern CPUs use to run programs faster, especially speculative execution and caching.

For years, processor designers had improved performance by guessing what a program would need next. If the guess was wrong, the CPU could discard the visible result. Meltdown and Spectre showed that invisible traces could still remain in microarchitectural state, especially caches, and attackers could use timing differences to infer protected data.

## Several teams, one discovery

One remarkable part of the story is that the same flaws were found by several groups at almost the same time. Jann Horn of Google Project Zero reported the problems to Intel, AMD and ARM on June 1, 2017. Meltdown was also found independently by Werner Haas and Thomas Prescher of Cyberus Technology, and by Daniel Gruss, Moritz Lipp, Stefan Mangard and Michael Schwarz at Graz University of Technology. Spectre was reported in parallel by Paul Kocher, working with Daniel Genkin, Mike Hamburg, Moritz Lipp and Yuval Yarom.

When unrelated researchers reach the same idea in the same months, it usually means the idea was "in the air". Side-channel attacks on caches had been studied for years, and researchers had already shown that caches could leak cryptographic keys. The new step was to combine cache timing with speculative execution. Once that question was asked, it was only a matter of time.

Project Zero groups the problems into three variants, each with its own CVE number:

- Variant 1, bounds check bypass (CVE-2017-5753), part of Spectre
- Variant 2, branch target injection (CVE-2017-5715), also Spectre
- Variant 3, rogue data cache load (CVE-2017-5754), known as Meltdown

The disclosure did not go as planned. Vendors had agreed to publish on January 9, 2018, but unusual Linux kernel patches and a January 2 report in The Register made people guess that something serious was happening. Google published its findings on January 3, almost a week early, and many companies had to release patches and statements in a hurry.

## Why This Was A Different Kind Of Security Problem

Most security bugs can be patched in a library, application, or operating system component. These vulnerabilities crossed boundaries between hardware design, operating systems, compilers, browsers, and cloud infrastructure. A complete response required coordination across many layers.

The cloud impact was especially serious. Shared hardware is normal in cloud computing, and isolation between tenants is one of its core promises. Anything that weakens the boundary between processes, virtual machines, or privilege levels becomes a platform-level concern.

## The Cost Of Mitigation

Fixes involved operating-system changes, browser adjustments, firmware updates, compiler techniques, and in some cases application-level changes. Some mitigations carried performance costs because they reduced or fenced off optimizations that processors had relied on for years.

The first two weeks also showed how risky rushed patches can be. On January 4, Mozilla released Firefox 57.0.4, which reduced the precision of the `performance.now()` timer from 5 to 20 microseconds and disabled `SharedArrayBuffer` by default, because both could help JavaScript on a web page measure cache timing. On January 9, Microsoft paused some of its security updates for computers with certain AMD processors after reports that the updates left them unable to boot. On January 11, Intel admitted that its firmware updates were causing more reboots than expected on systems with Broadwell and Haswell processors. For system administrators, this was a hard choice: install patches that might make machines unstable, or wait and stay exposed to a publicly known attack.

The incident reminded users that performance is never free. A design choice that is safe under one model of attack can become risky when researchers find a new observation channel.

## The Lasting Lesson

Meltdown and Spectre are making side-channel attacks part of mainstream engineering vocabulary. They push hardware vendors and software teams to think more carefully about isolation, speculation, and the gap between architectural behavior and physical implementation.

The most important lesson is that security is a property of the whole system. Code, compiler, operating system, browser, virtual machine, and processor all participate in the promise that data stays where it belongs.

**Sources:** [Meltdown and Spectre](https://meltdownattack.com/), [Project Zero: Reading privileged memory with a side-channel](https://projectzero.google/2018/01/reading-privileged-memory-with-side.html), [Mozilla: Mitigations landing for new class of timing attack](https://blog.mozilla.org/security/2018/01/03/mitigations-landing-new-class-timing-attack/), [Mozilla Foundation Security Advisory 2018-01](https://www.mozilla.org/en-US/security/advisories/mfsa2018-01/), [Fortune: Microsoft halts Meltdown and Spectre patches for AMD computers](https://fortune.com/2018/01/09/meltdown-spectre-microsoft-amd/), [Tom's Hardware: Intel's Spectre BIOS fix causes reboots on Broadwell, Haswell systems](https://www.tomshardware.com/news/intel-spectre-bios-crash-broadwell-haswell,36324.html)
