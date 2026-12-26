---
title: 'Learning Linux From A Live CD'
excerpt: "How a live CD such as Knoppix or Ubuntu 6.06 lets you try Linux without installing it, what an afternoon of exploring teaches, and where it falls short."
date: 2007-01-28
permalink: /posts/2007/01/learning-linux-from-a-live-cd/
tags:
  - open-source
  - software
  - education
---

On Tuesday Windows Vista goes on sale in the shops. Many people with a two-year-old PC are now reading the "Vista Capable" and "Premium Ready" stickers and wondering whether their machine is good enough, or whether they need a new one. This seems like a good week to mention a cheaper experiment: put a Linux CD in the drive and see what another operating system feels like, without installing anything.

Installing a second system used to mean repartitioning the disk, setting up a boot loader and hoping nothing went wrong. A live CD skips all of that.

## What a live CD is

Klaus Knopper released Knoppix in 2000. It is a Debian-based distribution that boots directly from a CD. The system runs from the disc and loads what it needs into RAM, and your files on the hard disk are not touched unless you ask. Take the CD out, restart, and the computer boots into Windows as before.

Ubuntu has made the idea mainstream. Its desktop CD is both a live system and an installer: you boot it, try everything, and only if you like it do you click the "Install" icon on the desktop. The current long-term support version is 6.06 LTS "Dapper Drake"; the newest release is 6.10 "Edgy Eft" from last October. Either one gives you a GNOME desktop, Firefox, OpenOffice.org, media players and a terminal.

## What an afternoon teaches

The first surprise is the file system. There are no drive letters, only one tree starting at `/`, with your files under `/home` and system settings under `/etc`. Programs are not downloaded as separate setup files; they come from a package manager such as `apt-get` or the Synaptic window on Ubuntu, which also updates them later. Most settings are plain text files you can open in an editor.

Each of these differences leads to a question with a long history behind it. Why does Unix keep configuration in text files instead of a registry? Why does a normal user not have the right to change system files? (Vista is trying to bring the second idea to Windows this week with User Account Control.) I find that seeing these choices in a working system is more convincing than reading about them.

There is also a simple lesson about hardware and software. The same keyboard, processor and disk give a completely different experience depending on which software starts first. It is good to feel that at least once.

## Where it falls short

A live CD is slow. The drive has to spin up and seek for almost every new file, so opening a program for the first time can take many seconds. Machines with 256 MB of RAM or less suffer most, because little can be kept in memory.

Nothing is kept, either. Files, settings and installed packages live in RAM and disappear at restart. Knoppix can store a persistent home directory on a USB stick or hard disk, but you have to set that up yourself.

Wireless networking causes the most trouble. Many cards, Broadcom ones especially, need firmware that Ubuntu cannot ship for licensing reasons. With the bcm43xx driver you first extract the firmware from the vendor's Windows driver with a tool called bcm43xx-fwcutter; others use ndiswrapper to load the Windows driver directly. Either way you are looking for the right file, typing in a terminal and reloading a kernel module, often on a machine that has no network yet. That is the kind of problem that sends new users to the forums, usually from another computer.

On a quiet afternoon, though, even this has some value. A missing firmware file is a good reason to find out what firmware, kernel modules and drivers actually are.

## My view

I would not tell anyone to give up Windows on the basis of one afternoon with a CD. But before spending money on a new PC for Vista, it costs nothing to see what the old one can do with a different system. If the CD does not work out, you take it out of the drive and nothing on the computer has changed.

The [Operating Systems course](/teaching/operating-systems/?lang=en) on this site goes deeper into how operating systems work.
