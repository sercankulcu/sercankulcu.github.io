---
title: Microsoft Releases Ubuntu on Windows Preview
excerpt: "The Windows Subsystem for Linux, from the 2016 'Bash on Ubuntu on Windows' preview to WSL 2 with a real Linux kernel, Docker support and GPU compute."
date: 2016-04-15
permalink: /posts/2016/04/microsoft-releases-ubuntu-on-windows-preview/
tags:
  - software
  - programming
  - computing-history
---

Microsoft announced the Windows Subsystem for Linux (WSL) at its BUILD conference in San Francisco on March 30, 2016, and released the first public preview on April 6 in Windows 10 Insider Preview Build 14316. It was developed together with Canonical, the company behind Ubuntu, and it appears under the name "Bash on Ubuntu on Windows", because the Linux environment it provides is Ubuntu 14.04 LTS.

## Why it is surprising

In 2001 Microsoft's then-CEO Steve Ballmer called Linux "a cancer", and for most of the 2000s the company treated open source as a threat. Under Satya Nadella, CEO since February 2014, that position has turned around. Microsoft open-sourced .NET Core in late 2014, released the free Visual Studio Code editor in 2015, supports Linux virtual machines widely on Azure and, only weeks ago, agreed to buy Xamarin. Running real Linux tools on the Windows desktop is the clearest sign of that change so far, and it is aimed at a specific audience: developers who use Windows machines but deploy to Linux servers.

## How it works

WSL is not a virtual machine and not a recompiled set of tools like Cygwin. It runs unmodified 64-bit Linux ELF binaries, the same files you would install on an Ubuntu server.

The trick is in the Windows kernel. Windows 10 has a lightweight process type called a "pico process". WSL runs Linux programs as pico processes, and kernel drivers (`lxss.sys` and `lxcore.sys`) catch the Linux system calls these programs make and translate them into Windows NT kernel operations. So `bash`, `ssh`, `git`, `python`, `gcc`, `grep`, `awk`, `sed` and even `apt-get` run as ordinary processes in Windows, with no Linux kernel anywhere.

To try it, you need a 64-bit Windows 10 machine on the Insider fast ring. You turn on Developer Mode, enable "Windows Subsystem for Linux (Beta)" in Windows Features, restart, and type `bash` at a command prompt. The Ubuntu files are then downloaded from the Windows Store.

## The limits

Translating system calls has natural limits. Some Linux features have no NT equivalent, such as certain `ioctl` codes, some `/proc` entries and Linux-specific socket options. Programs that depend on them fail or behave differently. File operations are slower than on real Linux, because every access goes through the translation layer to NTFS. Graphical Linux programs are not supported. And containers, which depend on Linux kernel namespaces and cgroups, cannot run at all, so Docker is out for now. Microsoft is open about this: it calls the feature a beta for developers, not a server platform.

## My view

Developers have long used Cygwin, MinGW or full virtual machines to get a Unix shell on Windows, and each has its cost: missing tools, odd paths or a whole second operating system eating memory. If WSL becomes reliable, it removes a real daily friction for people who write code for Linux on Windows laptops. The system call translation is a clever piece of engineering, but I suspect its compatibility gaps will matter more than Microsoft expects, because real build scripts touch strange corners of the kernel. Still, the direction is the news. A few years ago, a Microsoft keynote with an Ubuntu terminal on stage was hard to imagine.

## Afterwards

WSL shipped in the Windows 10 Anniversary Update (version 1607) on August 2, 2016 as a beta feature and left beta in the Fall Creators Update in 2017. In May 2019 Microsoft announced WSL 2, which replaced system call translation with a real Linux kernel running in a lightweight Hyper-V virtual machine; it reached general availability in Windows 10 version 2004 in May 2020. With a real kernel, containers and complex Linux software ran without changes, and systemd support followed in September 2022. Docker Desktop for Windows adopted WSL 2 as its backend. GPU compute arrived in Insider builds in June 2020, making WSL 2 usable for machine learning work without dual-booting. Together with Windows Terminal (version 1.0 in May 2020) and VS Code's Remote - WSL extension, WSL 2 became the standard way for Windows-based developers to work with Linux tools.

**Sources:** [Bash on Ubuntu on Windows - Download Now! (Windows Command Line blog)](https://devblogs.microsoft.com/commandline/bash-on-ubuntu-on-windows-download-now-3/), [Windows Subsystem for Linux is Out of Beta (Windows Command Line blog)](https://devblogs.microsoft.com/commandline/windows-subsystem-for-linux-out-of-beta/), [Announcing WSL 2 (Windows Command Line blog)](https://devblogs.microsoft.com/commandline/announcing-wsl-2/)
