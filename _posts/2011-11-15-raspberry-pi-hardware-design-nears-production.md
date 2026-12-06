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

By November 2011 the Raspberry Pi Foundation had a finished board design and was preparing to manufacture it. The project started at the University of Cambridge in 2006, when Eben Upton and colleagues in the Computer Laboratory, among them Rob Mullins, Jack Lang and Alan Mycroft, worried that fewer applicants arrived with any real programming experience. Their answer was a computer cheap enough that a child could own one and break it without anyone minding. Five years later that idea is close to being a product.

The final specification of the Model B is a Broadcom BCM2835 system-on-chip, with an ARM11 core at 700 MHz and a VideoCore IV graphics processor, 256 MB of RAM, HDMI and composite video, 3.5 mm audio, two USB 2.0 ports, 100 Mbps Ethernet, an SD card slot for storage and a 26-pin GPIO header. The target price is $35. A cheaper Model A at $25 drops the Ethernet port and one USB port, and in the current plan has 128 MB of RAM. Two models at two prices is a deliberate echo of the BBC Micro, which also came as a Model A and a Model B.

## Why this chip

The BCM2835 was chosen partly because Upton works at Broadcom and could negotiate a price far below normal distributor pricing. The Foundation says the chip costs about half as much as comparable parts from TI and Nvidia, and that Broadcom is simply a supplier willing to sell in small volumes. The chip was designed for mobile multimedia, and it shows: the VideoCore IV can decode 1080p H.264 video at 30 frames per second, which is the most impressive thing the board can do. The ARM11 core is much slower than the processors in this year's smartphones, but it is enough for Python, Scratch and a basic Linux desktop.

## From alpha board to final artwork

The design reached this point in two steps. In the summer of 2011 a small run of alpha boards was built. Electrically they were meant to be identical to the final device, so that the schematic could be checked and software developers had something real to work on. Physically they were different: about 20% larger, with six layers and expensive high-density features such as blind and buried vias and via-in-pad, plus extra test and debug parts. These boards have already been shown playing 1080p video and running Quake III.

The final board artwork, published in mid-November, is exactly the size of a credit card: 85.60 mm by 53.98 mm. The team had hoped for a four-layer board, which is cheaper, but judged it too risky, so the final design keeps six layers while dropping the costly via types. Almost all of the difficulty is in one place. The BCM2835 is a dense ball-grid package, and getting its signals out to the connectors is, in the words of Broadcom engineer Gert van Loo, most of the design effort. Van Loo, working as a volunteer, drew the alpha schematic; Pete Lomas, a trustee whose company Norcott Technologies is making the first boards, is responsible for the final layout. A very small test run is now being made, and full production will start only when the team is sure there are no early-life bugs. The Foundation is still promising $25 and $35.

## What was left off, and why

The more interesting part of the design, to me, is the list of things that are missing. There is no real-time clock and no battery, so the board will not know the time after power-up unless it gets it from the network or the user. There is no Wi-Fi, no case (cases will come after launch so they do not delay the board), and no onboard storage beyond the SD card slot. Not every GPIO pin of the chip reaches the header, because some sit in the middle of the ball grid and would need buried vias, which would make the board too expensive at batches of 10,000. The GPIO header itself will ship unpopulated. Even small parts were questioned: two 100 µF capacitors were replaced by 10 µF ones, because for very cheap components the cost of machine placement matters as much as the part.

Each of these decisions removes a little convenience and a little cost. Together they are what make a $25 computer possible. A board designed this way is not a finished product; it is a part that expects the user to add a screen, a keyboard, a power supply and a bit of patience. For a machine meant to teach how computers work, that is a reasonable trade. The open question is whether demand will stay at the scale of a school project. If interest grows much beyond that, batches of 10,000 will start to look small.

## Afterwards

The Model B went on sale on February 29, 2012 and sold out its first batch within minutes. About one million boards were sold in the first twelve months, and more than 45 million by 2022. The GPIO header, left so plain in this design, became the feature that the maker community built on.

**Sources:** [Two million (Raspberry Pi)](https://www.raspberrypi.com/news/two-million/), [Another RS update (Raspberry Pi)](https://www.raspberrypi.com/news/another-rs-update/), [Raspberry Pi celebrates 10 years (eeNews Europe)](https://www.eenewseurope.com/en/raspberry-pi-celebrates-10-years), [Alpha boards in manufacture (Raspberry Pi)](https://www.raspberrypi.com/news/alpha-boards-in-manufacture/), [Q&A with our hardware team (Raspberry Pi)](https://www.raspberrypi.com/news/qa-with-our-hardware-team/), [Final PCB artwork (Raspberry Pi)](https://www.raspberrypi.com/news/final-pcb-artwork/)
