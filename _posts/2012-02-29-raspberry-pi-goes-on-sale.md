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

The Raspberry Pi went on sale on February 29, 2012 (deliberately chosen as a leap-day launch) through two licensed distributors, RS Components and Farnell/Element14 — both UK-based electronics distributors that had agreed to handle manufacturing orders. Within minutes of the 6 AM UK launch, traffic overwhelmed both distributor websites, knocking them offline as tens of thousands of people tried to place orders simultaneously. The initial production run was only 10,000 boards. The Model B priced at $35 (£22) includes a Broadcom BCM2835 SoC (700 MHz ARM1176JZF-S ARM11 core with 256 MB RAM stacked on top of the SoC in the same package), VideoCore IV GPU (capable of 1080p30 H.264 hardware decode and OpenGL ES 2.0), HDMI output, composite video jack, 3.5mm audio, two USB 2.0 ports, 100 Mbps Ethernet, an SD card slot for the boot OS, and a 26-pin GPIO header. The cheaper Model A ($25) has one USB port and no Ethernet. The launch boards were manufactured in China.

The Raspberry Pi Foundation had been incorporated in 2009 by Eben Upton, Rob Mullins, Jack Lang, and Alan Mycroft at the University of Cambridge, motivated by declining programming aptitude in students applying to Cambridge's computer science programs compared to the home computing era (BBC Micro, ZX Spectrum). The BCM2835 is a Broadcom multimedia processor originally designed for set-top boxes and mobile phones, chosen because it provided a capable GPU with hardware video decode at a price that fit the target bill of materials. Broadcom agreed to sell the chip to the small charity in low volumes, a customer relationship made easier by the fact that Upton worked there. The initial Debian-based OS ("Debian squeeze" port) is functional but rough. The GPIO header (3.3V logic, 17 usable GPIO pins, with I2C, SPI, and UART peripherals) was specifically included to allow interfacing with external hardware — LED strips, sensors, motors, custom circuits — a feature absent from typical mobile phones and tablets that use similar ARM SoCs.

## A change of plan on launch day

The biggest news this morning was not the price, which had been known for months. It was the way the board is now being made. Until today the Foundation planned to manufacture and sell the boards itself, in batches of 10,000 that it had to pay for in advance. With the launch it announced licensed manufacturing deals with Premier Farnell and RS Components: the two companies will build the boards under licence and sell them, and the Foundation takes a small amount from each unit for the charity. The Foundation's own explanation is simple. It is "no longer limited to batches of only 10k", the partners have local distribution in many countries, which should reduce shipping costs, and they can take preorders, something the charity could not handle on its own.

The launch also brought a quiet upgrade. The Model A, planned with 128 MB of RAM, will now have 256 MB at the same $25 price when it enters production later this year. Today's orders are limited to one Model B per customer, and batch orders for schools and companies are expected about a month later.

The morning itself went badly for the web servers. Orders opened at 06:00; by 06:02 both distributor sites had gone down. Farnell said within about an hour that it had sold its initial stock and moved to preorders, with a new batch promised within 16 days. RS decided to collect email addresses of interested buyers and delay its own ordering until it had strengthened its servers. For a charity that expected to sell a few thousand boards to schools, this is a strange problem to have, and it probably justifies the licensing decision on the first day.

The board's price makes it effectively a disposable experiment: breaking a $35 computer in an electronics project carries a different psychological cost than breaking a $500 laptop. If the Foundation can keep supply up with demand, that may be the most important feature of all.

## Afterwards

RS and Farnell had taken over 100,000 orders by the evening of the first day despite struggling to keep their websites online. Production moved to the Sony UK Technology Centre in Pencoed, Wales in September 2012, and the Model B's RAM was upgraded to 512 MB in October 2012. The Raspbian distribution (a Debian armhf rebuild optimized for the Pi's ARMv6 FPU) launched in July 2012 and became the primary recommended OS. Students used the Pi to learn Python (the Foundation's primary supported language) and shell scripting; hobbyists built media centers running XBMC (later Kodi), retro game emulators (RetroPie), and home automation servers; engineers embedded it in prototypes and small-run products. The Pi sold a million units in its first twelve months. The Raspberry Pi Model B+ (July 2014, 40-pin GPIO) and Raspberry Pi 2 (February 2015, quad-core Cortex-A7) continued the $35 form factor with progressively faster hardware. The Foundation became one of the most significant influences in reviving hands-on hardware education and the maker movement of the 2010s.

**Sources:** [Happy birthday to us (Raspberry Pi)](https://www.raspberrypi.com/news/happy-birthday-to-us-3/), [Made in the UK (Raspberry Pi)](https://www.raspberrypi.com/news/made-in-the-uk/), [Raspberry Pi goes on sale - briefly (bit-tech)](https://www.bit-tech.net/news/tech/pcs/raspberry-pi-goes-on-sale/1), [The Raspberry Pi launch (Raspberry Pi)](https://www.raspberrypi.com/news/the-raspberry-pi-launch/)
