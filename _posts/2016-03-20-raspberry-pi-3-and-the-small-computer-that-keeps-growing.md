---
title: 'Raspberry Pi 3 And The Small Computer That Keeps Growing'
excerpt: "What the Raspberry Pi 3 adds with built-in Wi-Fi and Bluetooth, how fast it really is, and why the GPIO pins still make it valuable for education."
date: 2016-03-20
permalink: /posts/2016/03/raspberry-pi-3-and-the-small-computer-that-keeps-growing/
tags:
  - embedded-systems
  - hardware
  - education
---

The Raspberry Pi 3 went on sale on February 29, on the Pi's fourth birthday, at the same $35 price as the Pi 2. The specifications are a clear step up, but the change I find most interesting is not the processor.

## What is new in the Pi 3

The Pi 3 uses a Broadcom BCM2837, a 64-bit quad-core ARM Cortex-A53 running at 1.2 GHz. The Pi 2 had a 900 MHz Cortex-A7. The Foundation says the new board is 50–60% faster in 32-bit mode, thanks to the higher clock and the newer core. In theory the Pi 3 can run a 64-bit operating system, but the official Raspbian image stays 32-bit, the same for every Pi model, and the Foundation says it will study over the coming months whether a 64-bit version is worth it.

RAM stays at 1 GB. The board has the same size, the same four USB ports, HDMI and Ethernet, and the same 40-pin GPIO header, so most cases and add-on boards made for the Pi 2 still fit. One practical note: the Foundation now recommends a 2.5 A power supply, especially if you connect power-hungry USB devices, so an old phone charger may not be enough.

The additions that change how the board is used are **802.11n Wi-Fi** and **Bluetooth 4.1**, both on a single Broadcom BCM43438 chip on the board. On a Pi 2, Wi-Fi meant a USB dongle. That worked, but it took one of the four USB ports, and finding a dongle with good Linux drivers was its own small project.

## Why built-in Wi-Fi changes the use cases

A Pi 3 can join a wireless network during setup, before any extra hardware is attached. It can sit on a shelf, inside a project box or behind a screen, without being near an Ethernet cable. Headless setups, where the Pi runs without a monitor and you log in over SSH, become much simpler.

This helps most in the jobs the Pi already does well: home automation sensors, a small always-on server, a media player behind a television, a print server. These benefit from being placed where they make sense physically, not where a network socket happens to be. Bluetooth adds wireless keyboards, game controllers and sensors that use Bluetooth Low Energy.

## Performance for real workloads

The Pi 3 runs a desktop Linux environment comfortably for light work: a browser with a few tabs, a text editor, a terminal. For a student without a better computer, it is usable for learning to program every day, not just as a toy.

For a small web server, a database with modest data or a home automation system, it is adequate. The limits there are usually memory and I/O, and the Pi 3 still shares a single USB 2.0 bus between its USB ports and Ethernet. Booting and storing everything on a microSD card is also slow compared with a real disk.

For heavy tasks such as video encoding or compiling large projects, the Pi 3 is slow, and the 64-bit core does not change that much in practice. Some early users also report that the chip gets hot under sustained load, so a long compile may run slower than the benchmarks suggest.

## The GPIO still matters

Built-in Wi-Fi makes it easy to forget the row of 40 pins along the edge of the board. GPIO is what separates the Pi from a cheap Android TV box or an old thin client. With it the Pi can drive a servo, read a humidity sensor, control a relay or talk to a small I2C display.

That link to the physical world is why the Pi works so well in education. When a few lines of Python turn on a fan because a temperature sensor passed a threshold, the code stops being abstract. The Pi 3 keeps this, and the wireless connection makes it easier to build the board into something rather than leaving it on a desk with cables.

The Foundation has now sold more than eight million Raspberry Pis since 2012, three million of them Pi 2 boards. My view is that the Pi 3 is the first model that I would give to someone as a general small computer without a list of extra parts to buy. It is not a revolution. It is the same idea, with the most common annoyance removed.

**Sources:** [Raspberry Pi 3 on sale now at $35 (Raspberry Pi Foundation, February 29, 2016)](https://www.raspberrypi.com/news/raspberry-pi-3-on-sale/)
