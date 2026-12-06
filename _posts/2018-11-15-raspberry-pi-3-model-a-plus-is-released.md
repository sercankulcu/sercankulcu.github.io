---
title: Raspberry Pi 3 Model A+ Is Released
excerpt: "The $25 Raspberry Pi 3 Model A+ (2018): Pi 3B+ processor and dual-band Wi-Fi in a smaller board, what it omitted, and why that suits embedded projects."
date: 2018-11-15
permalink: /posts/2018/11/raspberry-pi-3-model-a-plus-is-released/
tags:
  - technology
  - computing-history
  - history
---

The Raspberry Pi Foundation released the Raspberry Pi 3 Model A+ today, November 15, 2018, at $25, ten dollars less than the Model B+. It puts the processor and wireless chips of the Pi 3 B+, the fastest board in the third generation, onto the smaller "A" board.

## Why there is an "A" at all

Since the beginning, Raspberry Pi models have come in two shapes. The "B" boards are the full version, with Ethernet and several USB ports. The "A" boards remove parts to save money, size and power. The last small one was the original Model A+ in 2014: a Raspberry Pi 1 with half the memory (256 MB), no Ethernet and no USB hub, priced at $20 and small enough to match the size of a HAT add-on board.

Then the line stopped. The Pi 2 and the Pi 3 never had an A+ version, and the Foundation says it was one of the most requested "missing" products. The 3A+ fills that gap. Eben Upton also describes it as the board that closes out the "classic" Raspberry Pi line, and says the next product will need new silicon, a new process node and new memory, so it will be less of a small evolution.

## What it has and what it drops

The specification:

- 1.4 GHz 64-bit quad-core ARM Cortex-A53 (Broadcom BCM2837B0), the same chip as the 3B+
- 512 MB of LPDDR2 RAM, half of the B+'s 1 GB
- dual-band 802.11ac Wi-Fi and Bluetooth 4.2 with Bluetooth Low Energy
- one USB 2.0 port instead of four, and no Ethernet
- full-size HDMI, a CSI camera connector, a DSI display connector and the 40-pin GPIO header
- a 65×56 mm board, which is also the size of a standard HAT add-on board

Because the GPIO header and the camera and display connectors are the same, almost every HAT, camera module and add-on made for other Pi boards fits. The Foundation also mentions improved USB mass-storage booting and better thermal management, both inherited from the B+ work.

A detail that sounds boring but matters for small companies: the whole board is certified as a radio module under FCC rules. If you build a commercial product around it, that can reduce the cost of radio conformance testing.

## Where it fits

Today the Pi family has three clear points. The Pi Zero W, at $10, is tiny and cheap but has a single-core processor and only 2.4 GHz Wi-Fi. The Pi 3 B+, at $35, has 1 GB of RAM, four USB ports and Ethernet. The 3A+ sits between them: the full quad-core performance of the B+ without the connectors that many projects never use.

That combination makes sense for projects where the board is built into something and left alone. Three examples show the difference from the other two boards:

- **A small wheeled robot.** It needs Wi-Fi for remote control and enough CPU to read a camera and a few sensors at the same time. It does not need Ethernet, and one USB port is enough for a gamepad receiver. A Zero W would struggle with the camera; a B+ would waste space and battery on a USB hub and an Ethernet chip.
- **A wildlife camera or a doorbell camera.** The camera module connects to the CSI port, motion detection runs on the four cores, and pictures are uploaded over 5 GHz Wi-Fi, which is often less crowded than 2.4 GHz in a block of flats.
- **A weather station in the garden.** Sensors connect to the GPIO pins, the board sits in a small waterproof box, and a dashboard is served over Wi-Fi. Here the 3A+ is more than enough, and the Zero W would also do the job for less money.

In all three cases the smaller board is easier to fit into a case. The Zero W stays cheaper, but a single core becomes a limit quickly if you want to process images or run several services at once.

The 512 MB of memory is the clear limit. For a desktop with a web browser it is tight. For a headless device running one Python program or a small server, it is usually enough.

## My view

I like this board because it is honest about what it is for. It is not trying to be a cheap desktop computer, which is what the B models are often used as. It is a compact, wireless, reasonably fast controller at a price where you do not mind building it permanently into a project. If I were starting a small hardware project today that did not need a keyboard and mouse, this is probably the board I would pick first. The 3A+ is also a quiet ending: if Upton is right, the next Raspberry Pi will be a much larger step.

**Sources:** [New product: Raspberry Pi 3 Model A+ on sale now at $25](https://www.raspberrypi.com/news/new-product-raspberry-pi-3-model-a/), [Raspberry Pi 3 Model A+](https://www.raspberrypi.com/products/raspberry-pi-3-model-a-plus/)
