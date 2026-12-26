---
title: 'Smart Antennas'
excerpt: "How beamforming, switched-beam and adaptive arrays, and massive MIMO steer signals electronically in 5G, Wi-Fi 6, radar and satellite links."
date: 2020-10-03
permalink: /posts/2020/10/smart-antennas/
tags:
  - hardware
  - engineering
  - technology
  - mobile
---

A traditional antenna has a radiation pattern that is mostly fixed by its shape and orientation. If you want the signal to go somewhere, you point the antenna there. A rooftop TV antenna aimed at a hill, or a satellite dish bolted to a balcony, works this way. Smart antennas change the rule. By combining several antenna elements with signal processing, a system can steer its beam electronically, with no moving parts.

This used to be mostly a topic for radar engineers and research papers. In 2020 it is in ordinary equipment. Operators in South Korea, the United States, China and Europe are building 5G networks, and the Wi-Fi Alliance began certifying Wi-Fi 6 devices in September 2019, so new phones and routers now ship with it. Turkey has not launched commercial 5G yet, but the newer 4G base stations and home routers already use some of the same ideas.

## How beamforming works

An antenna array is a group of elements placed at a careful distance from each other, usually about half a wavelength. Each element sends or receives the same signal with a small time delay or phase shift. If the shifts are chosen well, the waves from all elements add up in one direction and cancel in others. The result is a strong beam toward the user and less energy wasted, or less interference caused, everywhere else.

The geometry is simple to write down. For elements spaced a distance *d* apart, steering the beam to an angle θ from the array's broadside needs a phase step of 2π·*d*·sin θ / λ between neighbouring elements, where λ is the wavelength. Change the phase step and the beam moves. Nothing has to turn.

The wavelength explains why arrays suddenly became practical in small devices. At 3.5 GHz, a common 5G band, the wavelength is about 8.6 cm, so half-wave spacing is a little over 4 cm and a panel with 64 elements is the size of a suitcase lid. At 28 GHz, a millimetre-wave band, the wavelength is about 1.1 cm, and a small array fits on a module inside a phone.

## Switched-beam versus adaptive arrays

**Switched-beam systems** keep a fixed set of beam patterns. When a device connects, the system picks the stored beam that gives the best signal. This is simple and fast, but it cannot handle a user or an interferer that sits between two of the predefined beams.

**Adaptive arrays** recalculate the element weights continuously from measurements of the real channel. They estimate where the wanted signal comes from and where interference comes from, then follow a moving user and place nulls on the interferers. This costs much more computation, and in exchange the system is far more capable.

Massive MIMO, now appearing in 5G base stations, pushes the adaptive idea further. Panels with 64 transmit and 64 receive chains are common in current deployments. With that many elements, a base station can serve several users at the same time on the same frequency, each with its own beam.

## The signal processing side

The metal elements are only half the system. The algorithms behind them do the real work:

- **Direction-of-arrival estimation** finds where a signal is coming from.
- **Channel estimation** describes how the path between transmitter and receiver changes the signal.
- **Weight calculation** chooses the phase and amplitude for each element.
- **Interference suppression** reduces the contribution of unwanted signals.

In a massive MIMO base station these steps run all the time, for many users, with channel conditions that change within milliseconds as people walk or drive. This is one reason 5G radio units draw more power and need more computing hardware than the 4G equipment they sit next to.

## Where smart antennas appear

- **Cellular networks.** 4G LTE made MIMO with a few antennas normal. 5G NR uses large arrays and beamforming, and at millimetre-wave frequencies precise beam steering is essential because the signal is easily blocked by walls, trees and even a hand.
- **Wi-Fi 6 (802.11ax).** It extends multi-user MIMO and uses standardised beamforming, so a router can aim at several devices instead of broadcasting in all directions.
- **Radar.** Phased-array radar scans the sky electronically, much faster than a rotating dish.
- **Satellite links.** Flat electronically steered terminals can track satellites that move across the sky, which matters for the low-orbit constellations now being launched.

## Trade-offs

Smart antennas are not free. More elements mean more radio chains, more power and more heat. Adaptive algorithms need accurate channel measurements, and those measurements use airtime that could have carried data. At millimetre-wave frequencies, a beam that is too narrow can be lost when the user turns around, so the system must search for a new one quickly. Designers spend much of their effort deciding how many elements are worth the cost, and how much processing can be done in analogue hardware rather than digitally.

## A view on the hardware-software boundary

What I find most interesting is how clearly smart antennas show the boundary between hardware and software moving. The elements do not rotate toward a user. A direction is chosen by computation: phase values calculated in software, applied to signals, and the result is a beam pointed at a particular place in three-dimensional space.

As DSPs and FPGAs have grown powerful enough to run these algorithms in real time, more of what was once fixed by antenna geometry has moved into code. I expect this to continue. In a few years, I suspect we will talk about the antenna, the radio and the signal processing less as separate parts and more as one software-defined system.

**Sources:** [Wi-Fi Alliance, Wi-Fi CERTIFIED 6 launch (September 2019)](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era); [Ericsson, "Advanced antenna systems for 5G networks" (white paper)](https://www.ericsson.com/en/reports-and-papers/white-papers/advanced-antenna-systems-for-5g-networks)
