---
title: Raspberry Pi 4 Is Released
excerpt: "Raspberry Pi 4 in 2019: the Cortex-A72 CPU, RAM options and prices, the separate USB 3.0 and Gigabit Ethernet design, and the VideoCore VI GPU."
date: 2019-06-24
permalink: /posts/2019/06/raspberry-pi-4-is-released/
tags:
  - technology
  - computing-history
  - history
---

The Raspberry Pi 4 Model B went on sale today, June 24, 2019, and it came earlier than anyone expected. The Foundation had earlier pointed to 2020 as a likely date for a new board, but the new chip was ready for production sooner. It replaces the Pi 3 B+ from March 2018 and, for the first time, comes in three memory sizes: 1 GB for $35, 2 GB for $45 and 4 GB for $55, all LPDDR4.

## A faster processor

The new BCM2711 chip has four ARM Cortex-A72 cores at 1.5 GHz. The Pi 3 B+ used Cortex-A53 cores at 1.4 GHz, so the clock speed hardly changed, but the cores are very different. The A53 is an in-order design: it executes instructions in the order the program gives them, and waits when one instruction needs a result that is not ready. The A72 is out-of-order: it can look ahead and run later instructions while an earlier one waits for memory. The Foundation says this gives about three times the CPU performance of the Pi 3 B+, with the exact gain depending on the benchmark.

## The bottleneck is gone

For me, the most important change is not the CPU but the way data moves on the board. On every earlier Raspberry Pi with Ethernet, the USB ports and the Ethernet port shared one USB 2.0 connection to the processor, through a LAN9512, LAN9514 or LAN7515 chip. That connection had a theoretical limit of 480 Mbit/s for everything together. If you copied files from a USB disk to the network, the disk and the network competed for the same small pipe. A "Gigabit" Ethernet port on the 3 B+ could never actually reach a gigabit.

The Pi 4 fixes this properly. Gigabit Ethernet now connects directly to the SoC. The USB ports go through a separate VL805 controller attached to a PCI Express lane, and two of the four ports are USB 3.0. A USB 3.0 SSD can now be much faster than the SD card, and the network can run at full speed at the same time. This is what turns the Pi from a hobby board into something you can use as a small file server or a light desktop.

## Other changes

- **Graphics and video:** a new VideoCore VI GPU replaces the VideoCore IV used since the first Pi. It supports OpenGL ES 3.x and hardware decoding of 4K HEVC video at 60 frames per second.
- **Two displays:** two micro-HDMI ports replace the single full-size HDMI port, and the board can drive two monitors at up to 4K.
- **Power:** the micro-USB power input is replaced by USB-C, rated at 5 V and 3 A. The extra current means USB devices get enough power even when the CPU is busy.
- **Software:** the board launches with Raspbian Buster, based on the upcoming Debian 10, with a redesigned desktop and Chromium 74.

## The trade-offs

The headline price is still $35, but a new Pi 4 owner will probably spend more than that. Old micro-USB power supplies do not fit, so the Foundation sells a new USB-C supply for $8 (or a $1 adapter for the old official supply). Normal HDMI cables do not fit either, so you need a micro-HDMI cable or adapter, which the Foundation lists at $5. There is also a new $5 case. The more powerful chip will produce more heat than the Pi 3, and I expect that boards running heavy loads for a long time will need a case with some airflow or a small heatsink.

## My view

With 4 GB of memory and a USB 3.0 SSD, the Pi 4 is the first Raspberry Pi I would actually consider as a basic desktop: a web browser, LibreOffice and a terminal should be comfortable, and small servers such as nginx, PostgreSQL or a Python API should run without constant swapping. The Foundation describes it as a "PC-like level of performance for most users", and on paper that looks fair. The micro-HDMI ports are a small annoyance, but the removal of the shared USB bottleneck is the kind of engineering fix I like most: not a bigger number on the box, but a design problem solved at its root.

## Afterwards

Early units shipped with a thermal throttling firmware issue where the BCM2711 ran hot under sustained load; Raspberry Pi Foundation released a firmware update in September 2019 that lowered temperatures. An 8GB variant launched in May 2020 ($75), and the Pi 400 (November 2020, $70) built the Pi 4 into a keyboard form factor for desktop computing use.

**Sources:** [Raspberry Pi 4 on sale now from $35 (Raspberry Pi)](https://www.raspberrypi.com/news/raspberry-pi-4-on-sale-now-from-35/)
