---
title: Raspberry Pi Hardware Design Nears Production
excerpt: "The final Raspberry Pi design in late 2011: the BCM2835 chip, the $35 price target, manufacturing choices, and the launch that overwhelmed the website."
date: 2011-11-15
permalink: /posts/2011/11/raspberry-pi-hardware-design-nears-production/
tags:
  - technology
  - computing-history
  - history
---

By November 2011, the Raspberry Pi Foundation — founded by Eben Upton, Rob Mullins, Jack Lang, and Alan Mycroft at the University of Cambridge — had finalized the hardware design of the Raspberry Pi Model B and contracted manufacturing. The project had grown from a 2006 idea about a cheap programmable computer to teach Python to children. The final spec: Broadcom BCM2835 SoC (ARM11 core at 700 MHz plus VideoCore IV GPU capable of 1080p H.264 decode), 256MB of LPDDR2 RAM, HDMI output, composite video, 3.5mm audio, two USB 2.0 ports, 100Mbps Ethernet, SD card for storage, and a 26-pin GPIO header — all for a target retail price of $35 (Model B) or $25 (Model A, without Ethernet, one USB port, and with 128MB of RAM in the current plan). The idea of two models at two prices follows the BBC Micro, which also came as a Model A and a Model B.

The Broadcom BCM2835 was specifically chosen because Upton had connections at Broadcom (he was already a Broadcom employee) and could negotiate a price well below standard chip distributor pricing. The Foundation says the chip costs about half as much as comparable parts from TI and Nvidia, and that Broadcom's role is simply that of a supplier selling chips in small volumes. The chip's VideoCore IV GPU was Broadcom's mobile multimedia processor, capable of playing 1080p H.264 video at 30fps — the most impressive capability of the hardware, since the ARM11 CPU is far slower than contemporary smartphones but sufficient for Python, Scratch, and Linux desktop use.

## From alpha board to final artwork

The design reached this point in two steps. In the summer of 2011 a small run of alpha boards was built. Electrically they were meant to be identical to the final device, so that the schematic could be checked and software developers had something real to work on. Physically they were different: about 20% larger, with six layers and expensive high-density features such as blind and buried vias and via-in-pad, plus extra test and debug parts. These boards have already been shown playing 1080p video and running Quake III.

The final board artwork, published in mid-November, is exactly the size of a credit card: 85.60 mm by 53.98 mm. The team had hoped for a four-layer board, which is cheaper, but judged it too risky, so the final design keeps six layers while dropping the costly via types. Almost all of the difficulty is in one place. The BCM2835 is a dense ball-grid package, and getting its signals out to the connectors is, in the words of Broadcom engineer Gert van Loo, most of the design effort. Van Loo, working as a volunteer, drew the alpha schematic; Pete Lomas, a trustee whose company Norcott Technologies is making the first boards, is responsible for the final layout. A very small test run is now being made, and full production will start only when the team is sure there are no early-life bugs. The Foundation is still promising $25 and $35.

## What was left off, and why

The more interesting part of the design, to me, is the list of things that are missing. There is no real-time clock and no battery, so the board will not know the time after power-up unless it gets it from the network or the user. There is no Wi-Fi, no case (cases will come after launch so they do not delay the board), and no onboard storage beyond the SD card slot. Not every GPIO pin of the chip reaches the header, because some sit in the middle of the ball grid and would need buried vias, which would make the board too expensive at batches of 10,000. The GPIO header itself will ship unpopulated. Even small parts were questioned: two 100 µF capacitors were replaced by 10 µF ones, because for very cheap components the cost of machine placement matters as much as the part.

Each of these decisions removes a little convenience and a little cost. Together they are what make a $25 computer possible. A board designed this way is not a finished product; it is a part that expects the user to add a screen, a keyboard, a power supply and a bit of patience. For a machine meant to teach how computers work, that is a reasonable trade.

## Afterwards

The first production boards were made in China, and UK production at a Welsh electronics factory (Sony's Pencoed plant) followed later. The Raspberry Pi Model B launched on February 29, 2012 — demand crashed the distributors' websites, element14/Newark sold out its initial batch within minutes, and RS Components took around 75,000 registrations by that evening. One million units were sold in the first twelve months. The 26-pin GPIO header became the defining feature for the maker and IoT communities: Python libraries like RPi.GPIO and later GPIO Zero allowed a 10-year-old to blink an LED with five lines of code, while professional engineers used the same interface to prototype industrial sensors, robotics, and home automation. Over 45 million Raspberry Pi boards had been sold by 2022.

**Sources:** [Two million (Raspberry Pi)](https://www.raspberrypi.com/news/two-million/), [Another RS update (Raspberry Pi)](https://www.raspberrypi.com/news/another-rs-update/), [Raspberry Pi celebrates 10 years (eeNews Europe)](https://www.eenewseurope.com/en/raspberry-pi-celebrates-10-years), [Alpha boards in manufacture (Raspberry Pi)](https://www.raspberrypi.com/news/alpha-boards-in-manufacture/), [Q&A with our hardware team (Raspberry Pi)](https://www.raspberrypi.com/news/qa-with-our-hardware-team/), [Final PCB artwork (Raspberry Pi)](https://www.raspberrypi.com/news/final-pcb-artwork/)
