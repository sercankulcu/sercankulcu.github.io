---
title: Raspberry Pi 2 Is Released
excerpt: "Raspberry Pi 2 brought a quad-core Cortex-A7 and 1 GB RAM at $35; the ARMv7 shift opened the Pi to standard Linux distributions and Windows 10 IoT Core."
date: 2015-02-15
permalink: /posts/2015/02/raspberry-pi-2-is-released/
tags:
  - technology
  - computing-history
  - history
---

The Raspberry Pi 2 Model B went on sale on February 2, 2015, with almost no warning. The price is the same $35 as the Model B+, and the board looks almost the same. The change is in the chip in the middle, and it matters more than the small "2" in the name suggests.

### What changed

The original Pi used the Broadcom BCM2835: a single ARM11 core at 700 MHz with 512 MB of RAM. The Pi 2 uses the BCM2836, with four ARM Cortex-A7 cores at 900 MHz and 1 GB of LPDDR2 memory. The Raspberry Pi Foundation says the new board is about six times faster in a typical multithreaded benchmark such as SysBench. It is also honest that single-threaded code may see as little as 1.5 times the speed. So the gain depends on whether your program can use four cores.

Everything else stays where it was. The Pi 2 has the same form factor as the B+, with the same four USB ports, Ethernet, HDMI, microSD slot and micro-USB power. The 40-pin GPIO header is physically and electrically the same, so existing cases, HATs, sensors and add-on boards still fit. For schools and hobbyists with a box of Pi accessories, this is a quiet but important decision.

### Why ARMv7 is the real news

The ARM11 core in the first Pi implements an older instruction set, ARMv6. Most ARM Linux distributions, including Debian's and Ubuntu's "armhf" ports, are compiled for ARMv7 and do not run on ARMv6. That is why Pi users have relied on Raspbian, a community rebuild of Debian compiled specially for the Pi's older core.

The Cortex-A7 implements ARMv7. That opens the door to standard ARM distributions. Canonical announced Snappy Ubuntu Core for the Pi 2 on launch day, and other ARMv7 distributions can now be ported without rebuilding every package. Raspbian still runs, and it remains the recommended system, so nothing breaks for current users.

The same change made the biggest headline. Microsoft announced on launch day that it will offer a version of Windows 10 for the Pi 2, free for makers through its IoT developer program. The earlier Pi could never run Windows, because Microsoft's ARM versions need ARMv7. What exactly this Windows will look like is still unclear. It will not be a normal desktop Windows, and Microsoft has given few details so far.

### What it is good for

The Raspberry Pi Foundation has sold more than four million boards since 2012, mostly the single-core models. Anyone who used one as a desktop knows the limits: a web browser was slow, compiling code took a long time, and the system swapped as soon as several programs were open.

Four cores and twice the memory change this. The Pi 2 can work as a light desktop, a small web server running Python or Node.js, or a platform for simple computer vision with OpenCV, where the first Pi was really too slow. It is still a $35 board with a microSD card for storage, so nobody should expect a laptop. But it moves the Pi from "interesting toy that teaches you Linux" towards "small computer you can actually use".

### My view

I like how the Foundation handled this upgrade. It kept the price, the size and the connectors, and changed only what was holding the platform back. Many companies would have added features and raised the price. The ARMv7 move is the part I care about most: one standard instruction set means less special work for every software project that wants to support the Pi. The only thing I miss is built-in Wi-Fi, which still needs a USB dongle.

## Afterwards

The Raspberry Pi 3 launched in February 2016. A later Pi 2 v1.2 revision (October 2016) swapped the BCM2836 for the BCM2837 (ARM Cortex-A53, the same chip used in the Pi 3), unifying the silicon platform with the Pi 3.

**Sources:** [Raspberry Pi 2 on sale now at $35](https://www.raspberrypi.com/news/raspberry-pi-2-on-sale/)
