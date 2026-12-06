---
title: Raspberry Pi Production Begins
excerpt: "How the $35 Raspberry Pi Model B went into production in January 2012: the BCM2835 chip, cost-driven board design, limited first batch and distributor strategy."
date: 2012-01-15
permalink: /posts/2012/01/raspberry-pi-production-begins/
tags:
  - technology
  - computing-history
  - history
---

The Raspberry Pi is finally being built. The first production batch of Model B boards is going through surface-mount assembly and automated optical inspection at factories in the Far East, and the Foundation expects the first units at the end of January. After months of photos, prototypes and promises, the $35 computer now has a factory and a date.

The board itself has not changed much since the design was finished in November. At its centre is the Broadcom BCM2835, a multimedia chip designed for set-top boxes and phones, which the Foundation can buy in small volumes thanks to Eben Upton's job at Broadcom. (The earliest prototypes, years ago, used a simple Atmel microcontroller.) The chip combines a 700 MHz ARM11 core, a VideoCore IV GPU that decodes 1080p H.264 video in hardware, and 256 MB of RAM stacked on top of it in a package-on-package arrangement, so one component replaces a separate CPU, GPU and memory. The hardware video decoder matters more than it seems: it is why a media centre such as XBMC can run acceptably on a $35 board, and why the device feels useful rather than merely cheap.

## What you get and what you do not

The cost discipline shows in everything the board leaves out. There is no case, no onboard flash (only an SD card socket), no power supply (it takes 5 V through micro-USB, like an Android phone charger), and no keyboard or screen. Video goes out over HDMI or an RCA composite jack, sound over a 3.5 mm socket. The Model B adds two USB 2.0 ports and 100 Mbps Ethernet; the Model A, at $25, will have one USB port and no Ethernet. The one thing included on purpose for tinkering is the 26-pin GPIO header, which carries digital pins plus I2C, SPI and a UART for sensors, displays and serial devices. The first operating system will be a Debian 6 "squeeze" image that users write to an SD card themselves.

## Why the first batch is made in Asia

The Foundation announced around 10 January that manufacture had started a couple of days earlier; it waited until contracts were signed and payments had cleared before saying so. The first batch is 10,000 boards, all Model B. Model A will follow later.

The choice of Taiwan and China was not ideological. It was arithmetic. UK manufacturers quoted lead times of 12 to 14 weeks, against 3 to 4 weeks in the Far East, and their prices either removed the Foundation's small margin or were only workable at a few hundred units a month. Upton told the press that a UK build would have cost more, taken longer and left the charity struggling to break even, while building in China leaves a few pounds per board for development. There is also a tax oddity behind it: a company that imports electronic components into the UK pays duty on them, but a finished device made abroad and imported whole pays none. In other words, the tax system rewards building the board abroad and shipping it in. The Foundation has raised the issue with the Department for Business, Innovation and Skills, and says it is looking at building Model A boards in the UK, which seems possible but less efficient.

## The last checks before the factory

Production follows a short beta phase. In December a first run of beta boards went through electrical and software testing, and the Foundation said it would press the button on full-scale manufacture as soon as they passed. They nearly did: one fault needed a hand repair on every beta board, scraping away about a square millimetre of solder mask and bridging two nets with solder. The fix was moved into the schematic, so production boards do not need it.

Ten of the working beta boards were then auctioned on eBay for the charity, and within days bids for the first board listed passed £1,700, about fifty times the retail price. That number says more about demand than any survey could. With only 10,000 boards in the first batch, it is already clear that many people who want one will have to wait. I suspect the Foundation's real challenge this year will not be engineering but supply.

## Afterwards

The boards went on sale on February 29, 2012 through RS Components and Farnell/Element14, which took over the logistics that a small charity could not handle. Raspbian, a Debian rebuild that used the Pi's hardware floating-point unit, appeared in July 2012 and became the recommended system because it ran much faster than the first Debian image. Production moved to Sony's Pencoed plant in Wales around September 2012.

**Sources:** [The Raspberry Pi launch (Raspberry Pi Foundation)](https://www.raspberrypi.com/news/the-raspberry-pi-launch/), [Made in the UK (Raspberry Pi Foundation)](https://www.raspberrypi.com/news/made-in-the-uk/), [We've started manufacture (Raspberry Pi Foundation)](https://www.raspberrypi.com/news/weve-started-manufacture/), [UK computing charity opts to manufacture product abroad (Civil Society)](https://www.civilsociety.co.uk/news/uk-computing-charity-opts-to-manufacture-product-abroad.html), [Auction update, factory video (Raspberry Pi Foundation)](https://www.raspberrypi.com/news/auction-update-factory-video/), [Beta Raspberry Pi computers at auction (Engadget)](https://www.engadget.com/2012/01/05/raspberry-pi-computers-at-auction/)
