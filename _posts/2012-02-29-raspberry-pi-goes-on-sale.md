---
title: Raspberry Pi Goes on Sale
excerpt: "The $35 Raspberry Pi went on sale on 29 February 2012 and crashed its distributors' sites; the post covers hardware, mission and what makers built."
date: 2012-02-29
permalink: /posts/2012/02/raspberry-pi-goes-on-sale/
tags:
  - technology
  - computing-history
  - history
---

The Raspberry Pi went on sale this morning, February 29, 2012, a leap day chosen on purpose. Orders opened at 6 AM UK time through two electronics distributors, RS Components and Farnell/Element14, and within minutes both websites had collapsed under the traffic. The first production run, made in China, was only 10,000 boards.

What people were queuing for is the Model B: a credit-card-sized board at $35 (about £22) with a Broadcom BCM2835 chip, a 700 MHz ARM11 core and 256 MB of RAM stacked on top of it, a VideoCore IV GPU that decodes 1080p video in hardware, HDMI and composite video, audio, two USB ports, Ethernet, an SD card slot for the operating system and a 26-pin GPIO header. The cheaper Model A, at $25, will have one USB port and no Ethernet. The software is still rough; the first Debian "squeeze" image works, but no one would call it polished.

## Why a charity is selling computers

The Raspberry Pi Foundation, registered as a charity in 2009, came out of the Cambridge Computer Laboratory. Eben Upton, Rob Mullins, Jack Lang and Alan Mycroft noticed that students applying to study computer science arrived with much less programming experience than applicants in the 1990s, who had grown up with the BBC Micro and the ZX Spectrum. Modern PCs and game consoles are not built to be poked at, and parents do not like children experimenting on the family laptop.

The Broadcom chip made the price possible. It was designed for set-top boxes and phones, it has a capable GPU, and Broadcom agreed to sell it to a small charity in low volumes, which was easier because Upton works there. The GPIO header is the part that phones and tablets with similar ARM chips do not have: 17 usable pins at 3.3 V, with I2C, SPI and a serial port, so the board can drive LEDs and motors and read sensors directly.

## A change of plan on launch day

The biggest news this morning was not the price, which had been known for months. It was the way the board is now being made. Until today the Foundation planned to manufacture and sell the boards itself, in batches of 10,000 that it had to pay for in advance. With the launch it announced licensed manufacturing deals with Premier Farnell and RS Components: the two companies will build the boards under licence and sell them, and the Foundation takes a small amount from each unit for the charity. The Foundation's own explanation is simple. It is "no longer limited to batches of only 10k", the partners have local distribution in many countries, which should reduce shipping costs, and they can take preorders, something the charity could not handle on its own.

The launch also brought a quiet upgrade. The Model A, planned with 128 MB of RAM, will now have 256 MB at the same $25 price when it enters production later this year. Today's orders are limited to one Model B per customer, and batch orders for schools and companies are expected about a month later.

The morning itself went badly for the web servers. Orders opened at 06:00; by 06:02 both distributor sites had gone down. Farnell said within about an hour that it had sold its initial stock and moved to preorders, with a new batch promised within 16 days. RS decided to collect email addresses of interested buyers and delay its own ordering until it had strengthened its servers. For a charity that expected to sell a few thousand boards to schools, this is a strange problem to have, and it probably justifies the licensing decision on the first day.

The board's price makes it effectively a disposable experiment: breaking a $35 computer in an electronics project carries a different psychological cost than breaking a $500 laptop. If the Foundation can keep supply up with demand, that may be the most important feature of all.

## Afterwards

By the evening of the first day the two distributors had taken, by press reports, more than 100,000 orders and registrations between them. Production moved to the Sony UK Technology Centre in Pencoed, Wales in September 2012, and the Model B's RAM was doubled to 512 MB in October 2012. Raspbian, a Debian rebuild optimised for the Pi's floating-point hardware, appeared in July 2012 and became the recommended system. The Pi sold a million units in its first twelve months and was used for learning Python, for media centres running XBMC (later Kodi), for retro game emulators and for home automation. The Model B+ (July 2014, with a 40-pin GPIO header) and the Raspberry Pi 2 (February 2015, quad-core) kept the $35 price with faster hardware.

**Sources:** [Happy birthday to us (Raspberry Pi)](https://www.raspberrypi.com/news/happy-birthday-to-us-3/), [Made in the UK (Raspberry Pi)](https://www.raspberrypi.com/news/made-in-the-uk/), [Raspberry Pi goes on sale - briefly (bit-tech)](https://www.bit-tech.net/news/tech/pcs/raspberry-pi-goes-on-sale/1), [The Raspberry Pi launch (Raspberry Pi)](https://www.raspberrypi.com/news/the-raspberry-pi-launch/), [Raspberry Pi celebrates 10th anniversary (TechSpot)](https://www.techspot.com/news/93588-happy-birthday-raspberry-pi-celebrates-10th-anniversary.html)
