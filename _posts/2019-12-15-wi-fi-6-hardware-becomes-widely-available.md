---
title: Wi-Fi 6 Hardware Becomes Widely Available
excerpt: "Wi-Fi 6 (802.11ax) in 2019: OFDMA, BSS Coloring, Target Wake Time and uplink MU-MIMO, early devices and routers, and the 6 GHz Wi-Fi 6E extension."
date: 2019-12-15
permalink: /posts/2019/12/wi-fi-6-hardware-becomes-widely-available/
tags:
  - hardware
  - internet
  - computing-history
---

This Christmas is the first one where a Wi-Fi 6 router is an ordinary thing to find on a shop shelf. The Wi-Fi Alliance started its Wi-Fi CERTIFIED 6 program on September 16, 2019, for devices based on IEEE 802.11ax, a standard that the IEEE task group had been working on since 2014. Phones and laptops followed quickly. Samsung's Galaxy S10, released in March, already supported 802.11ax, and the Galaxy Note10 was the first smartphone to receive the new certification. Apple's iPhone 11 added Wi-Fi 6 in September, and Intel's AX200 card brought it to many new laptops. Netgear, Asus and TP-Link all sell Wi-Fi 6 routers, although most of them still cost several hundred dollars.

## The headline number is not the point

The marketing figure is a peak of 9.6 Gbps, against 6.9 Gbps for Wi-Fi 5 (802.11ac). Part of this comes from 1024-QAM, which packs 10 bits into each symbol instead of 8, so about 25 percent more data. The rest comes from longer symbols that waste less time on gaps, and both figures assume a wide 160 MHz channel and eight antennas. Almost no home will see these speeds, because the internet connection behind the router is much slower.

The more useful changes are about sharing the air between many devices. A typical home now has phones, laptops, a TV, a speaker, a few smart plugs and maybe a camera, all on the same network. Wi-Fi 6 was designed for that situation.

## OFDMA: sharing one transmission

In Wi-Fi 5 and earlier, one transmission used the whole channel and went to one device. Devices took turns, using a "listen before you talk" rule called CSMA/CA. When a device had only a tiny packet to send, such as an acknowledgement, it still held the whole channel for its turn.

OFDMA (Orthogonal Frequency-Division Multiple Access) splits a channel into smaller pieces called Resource Units. The smallest one is about 2 MHz wide. The access point can now send to several devices in the same transmission: a phone receives a small acknowledgement in one piece while a laptop receives video data in a larger piece. Mobile networks have used the same idea since LTE. For Wi-Fi it means less waiting and less wasted airtime in busy places such as apartment buildings, offices and airports.

## Neighbours and batteries

**BSS Coloring** deals with neighbouring networks. Each network marks its frames with a small "colour" number. When a device hears a weak frame with a different colour, it knows the frame belongs to another network and can decide to transmit anyway instead of waiting. In a block of flats where every apartment has its own router, this matters a lot.

**Target Wake Time (TWT)** lets a device agree with the access point when it will wake up next. A sensor that reports once every few minutes can sleep in between, instead of waking regularly to check for traffic. Battery life should improve, but the real gain depends on how well each device and router implement it, and there is little hard data yet.

**Uplink MU-MIMO** extends multi-user MIMO, where the access point uses its antennas to talk to several devices at the same moment, to the upload direction. Wi-Fi 5 Wave 2 could do this only for downloads and for up to four users. Wi-Fi 6 allows up to eight users in both directions.

Finally, Wi-Fi 6 works in both the 2.4 GHz and 5 GHz bands, while Wi-Fi 5 was defined only for 5 GHz. Many small home devices still use 2.4 GHz because of its better range, so they can also benefit.

## Should you upgrade?

My own view: not yet, unless your router is old or your home is crowded with devices. Wi-Fi 6 helps only when both ends support it, and most of the devices in a typical home today are still Wi-Fi 5 or older. The benefits grow slowly, as each phone and laptop is replaced. In a year or two it will simply be the default, which is how most Wi-Fi generations have arrived.

## Afterwards

Wi-Fi 6E extended the standard into the 6 GHz band, adding up to 1.2 GHz of new spectrum. The FCC opened the band in the United States in April 2020, and the Wi-Fi Alliance started certifying Wi-Fi 6E devices in January 2021.

**Sources:** [Wi-Fi CERTIFIED 6 delivers new Wi-Fi era (Wi-Fi Alliance, 16 September 2019)](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era), [Wi-Fi 6 Is Officially Here: Certification Program Begins (AnandTech)](https://www.anandtech.com/show/14875), [Wi-Fi Alliance delivers Wi-Fi 6E certification program (Wi-Fi Alliance, 7 January 2021)](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program), [Wi-Fi Alliance introduces Wi-Fi 6 (Wi-Fi Alliance, 3 October 2018)](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-6), [Wi-Fi 6 vs. Wi-Fi 5 (TechTarget)](https://www.techtarget.com/it-infrastructure/feature/Wi-Fi-6-vs-Wi-Fi-5-Whats-the-difference)
