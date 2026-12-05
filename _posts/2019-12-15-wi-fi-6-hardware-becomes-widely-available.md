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

The Wi-Fi Alliance certified the 802.11ax standard as "Wi-Fi 6" in September 2019, after three years of IEEE standardization work beginning with the 802.11ax task group formation in 2014. The standard's peak theoretical throughput reached 9.6 Gbps (vs 3.5 Gbps for Wi-Fi 5/802.11ac) using a combination of 1024-QAM modulation (25% more data per symbol than Wi-Fi 5's 256-QAM) and wider 160 MHz channels, but the more consequential improvements were in multi-device efficiency. Intel shipped the Wi-Fi 6-certified AX200 M.2 adapter in July 2019 (the first mainstream PC Wi-Fi 6 card), Samsung's Galaxy S10 (March 2019) was the first Wi-Fi 6-certified smartphone, and Apple's iPhone 11 (September 2019) added Wi-Fi 6 — establishing it in flagship hardware before Christmas 2019. Router availability was wider: the Netgear Nighthawk AX12 (RAX200) launched at ~$500, Asus ROG Rapture GT-AX11000 at ~$450, and TP-Link Archer AX6000 at ~$300, all in 2019.

OFDMA (Orthogonal Frequency-Division Multiple Access) was the central architectural innovation distinguishing Wi-Fi 6 from previous generations. In Wi-Fi 5 and earlier, each transmission occupied the full channel width and served one device at a time (multiple clients shared the medium through CSMA/CA collision avoidance, taking turns). OFDMA subdivided a 20, 40, 80, or 160 MHz channel into Resource Units (RUs) as small as 2 MHz, allowing the access point to serve multiple clients in a single OFDM symbol — a client needing to acknowledge a ping could receive its 2 MHz RU while a streaming client received its 106-tone RU in the same transmission interval. This fundamentally reduced latency and air-time waste in dense environments (apartment buildings, offices, airports, stadiums) where dozens to hundreds of devices competed for channel access. BSS Coloring addressed adjacent-network interference: frames from neighboring networks were marked with a color identifier, allowing clients to distinguish interference from a distant network (to which they could transmit simultaneously) from a true collision.

Target Wake Time (TWT) allowed IoT and battery-powered devices to negotiate scheduled wake intervals with the access point — a smart home sensor checking in every 10 minutes could sleep between intervals rather than staying associated and retransmitting beacons, extending battery life by a factor of 3–5× in optimized implementations. Uplink MU-MIMO (UL MU-MIMO) extended the MU-MIMO concept (multiple clients simultaneously in space-division multiple access) to uploads, not just downloads — Wi-Fi 5 added 4×4 DL MU-MIMO, Wi-Fi 6 supported 8×8 UL and DL MU-MIMO. Wi-Fi 6 operated in both 2.4 GHz and 5 GHz bands (Wi-Fi 5 was 5 GHz only), improving coverage for IoT devices relying on 2.4 GHz's better range.

## Afterwards

Wi-Fi 6E extended the standard into the 6 GHz band (1.2 GHz of uncongested spectrum). It was approved by the FCC in April 2020 and certified by the Wi-Fi Alliance in January 2021, adding a congestion-free spectrum tier for the highest-performance applications.

**Sources:** [Wi-Fi Alliance delivers Wi-Fi 6E certification program (Wi-Fi Alliance, 7 January 2021)](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program), [Wi-Fi Alliance introduces Wi-Fi 6 (Wi-Fi Alliance, 3 October 2018)](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-6)
