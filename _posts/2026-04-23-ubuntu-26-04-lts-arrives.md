---
title: Ubuntu 26.04 LTS Arrives
excerpt: "Ubuntu 26.04 LTS Resolute Raccoon: the new kernel, desktop and toolchain, five years of support, and what upgraders from 22.04 and 24.04 should know."
date: 2026-04-23
permalink: /posts/2026/04/ubuntu-26-04-lts-arrives/
tags:
  - software
  - programming
  - computing-history
---

Canonical released Ubuntu 26.04 LTS "Resolute Raccoon" today, April 23, 2026. It is the eleventh long-term-support release, two years after 24.04 "Noble Numbat" and four years after 22.04 "Jammy Jellyfish". Standard support runs until April 2031, and Ubuntu Pro extends security maintenance to ten years, until April 2036.

Most people do not install interim releases, so for them this is the moment when two years of changes arrive at once. Anyone coming from 24.04 will find a different system under the familiar orange theme.

## Kernel and toolchain

The generic kernel jumps from 6.8 in 24.04 to **Linux 7.0**. The "7" is only a new number, not a revolution; Linus Torvalds moves to a new major number when the minor number gets large. Still, it means two years of hardware support, scheduler work and filesystem fixes in one step.

The developer toolchain moves just as far:

| | 24.04 LTS | 26.04 LTS |
|---|---|---|
| GCC (default) | 13.2 | 15.2 |
| glibc | 2.39 | 2.43 |
| Python | 3.12 | 3.14 |
| LLVM | 18 | 21 |
| Rust | 1.75 | 1.93 |
| Go | 1.22 | 1.25 |
| OpenJDK (default) | 21 | 25 |

Zig is now packaged in the archive too, and systemd moves from 255 to 259. For anyone who teaches or builds software, this table is the main reason to upgrade: modern C++ and Rust features, and a Python that is no longer two versions behind.

## The desktop

The desktop is **GNOME 50**, up from GNOME 46. The Ubuntu session is now Wayland only; X11 applications still work through XWayland, and other desktops such as KDE, Xfce or MATE can still use X.org. Several default applications changed: Ptyxis replaces GNOME Terminal, Loupe replaces Eye of GNOME, Papers replaces Evince, and Resources replaces System Monitor. Software & Updates is no longer installed by default.

NVIDIA users get better news than in recent releases. Canonical describes Wayland support for NVIDIA as complete, and suspend and resume now work with the proprietary driver.

## Under the hood

Many changes that first appeared in the interim releases, especially 25.10, are now part of an LTS:

- **sudo-rs** is the default `sudo`, and **Rust coreutils** provides most core commands (the GNU versions stay available).
- **Dracut** replaces initramfs-tools, and **Chrony** replaces systemd-timesyncd on new installs.
- **APT 3.1** adds a history command and removes the old `apt-key`.
- **TPM-backed full-disk encryption** is available on the desktop, with an optional PIN or passphrase.
- **Post-quantum cryptography** arrives in OpenSSL, and OpenSSH 10.2 uses a hybrid post-quantum key exchange by default.
- **cgroup v1** is gone, and System V init script compatibility is in its last release.

For AI work, AMD's ROCm 7.1 and NVIDIA's CUDA toolkit are both available from the Ubuntu archive, and Lemonade Server is available for running language models locally. Intel TDX host support and AMD SEV-SNP support are included for confidential computing, where virtual machines run in hardware-isolated memory.

## Notes for upgraders

- From **24.04 LTS** (or 25.10), the upgrade is direct.
- From **22.04 LTS**, you must first upgrade to 24.04, then to 26.04.
- The desktop now asks for at least 6 GB of RAM and 25 GB of disk. On older machines, Canonical recommends lighter flavours such as Xubuntu or Lubuntu.
- Removed pieces such as `apt-key`, cgroup v1 and DSA host keys can break old scripts and very old containers. Test before upgrading servers.

As usual, the safest plan for production systems is to wait for the first point release in the summer, when upgrades from 24.04 are switched on automatically.

## My view

This is the most adventurous Ubuntu LTS in years. Wayland-only sessions, Rust replacements for sudo and coreutils, Dracut, Chrony, post-quantum SSH: each change is reasonable on its own, but together they are a lot for a release that people install for stability. I think Canonical made the right call by testing them in the interim releases first. My advice is simple: upgrade a development laptop soon, mainly for the toolchain, and leave servers on 24.04 until the summer.

**Sources:** [Ubuntu 26.04 LTS release notes (Ubuntu documentation)](https://documentation.ubuntu.com/release-notes/26.04/), [Summary for LTS users (Ubuntu documentation)](https://documentation.ubuntu.com/release-notes/26.04/summary-for-lts-users/), [gcc package in Ubuntu 24.04 (Ubuntu packages)](https://packages.ubuntu.com/noble/gcc)
