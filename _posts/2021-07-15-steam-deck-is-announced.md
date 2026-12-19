---
title: Steam Deck Is Announced
excerpt: "Valve's Steam Deck: three models and prices, the custom AMD APU, and SteamOS 3 with Proton, which brought most Windows games to Linux without developer work."
date: 2021-07-15
permalink: /posts/2021/07/steam-deck-is-announced/
tags:
  - hardware
  - software
  - technology-history
---

Valve announced the Steam Deck today, July 15, 2021. It is a handheld gaming PC that looks a bit like a stretched Nintendo Switch, and it runs your existing Steam library. Reservations open tomorrow with a $5 deposit, and Valve says the first units will ship in December 2021. For the first 48 hours, only Steam accounts that made a purchase before June 2021 can reserve, which is meant to keep scalpers out.

## Prices and hardware

There are three models, which differ mainly in storage:

- $399 with 64 GB of eMMC storage
- $529 with a 256 GB NVMe SSD
- $649 with a 512 GB NVMe SSD and anti-glare etched glass

All three use the same custom AMD APU, codenamed Aerith: four Zen 2 CPU cores (eight threads) at 2.4–3.5 GHz and RDNA 2 graphics with 8 compute units, rated at up to 1.6 TFLOPS, sharing 16 GB of LPDDR5 memory. The chip runs at 4–15 watts. The 7-inch touchscreen is 1280×800 at 60 Hz. There are two thumbsticks, two square trackpads with haptic feedback, a gyroscope and a microSD slot. The battery is 40 Wh, and Valve estimates two to eight hours of play, depending on the game. The whole thing weighs about 669 grams. A USB-C port supports external displays, and Valve also showed an official dock, with the price to come later.

Those numbers make sense once you look at the screen. At 1280×800, the GPU does not have to push many pixels, so recent games should be playable at modest settings. The $399 starting price, only $50 more than the new Switch OLED model announced last week, is the bigger surprise. Valve seems willing to earn little on the hardware and make its money from Steam sales.

## The software is the real story

The Deck runs SteamOS 3, a new version of Valve's Linux distribution, now based on Arch Linux, with the KDE Plasma desktop available when you want a normal PC. Most Steam games are written for Windows, so the key part is Proton, the compatibility layer Valve introduced in 2018. Proton is built on Wine, which translates Windows system calls into Linux ones, and adds DXVK (translating DirectX 9/10/11 calls to Vulkan) and VKD3D-Proton (translating DirectX 12 to Vulkan). Most Windows games can run this way without any work from their developers. ProtonDB, a community site, already tracks reports for thousands of titles.

The open question is how many games will actually work on day one. Proton handles a large part of the catalogue well, but games protected by anti-cheat systems such as Easy Anti-Cheat and BattlEye often do not run at all under Linux, and that includes some of the most popular multiplayer titles. Valve says it is working with those vendors. If they do not come on board, the Deck will feel limited for a lot of players.

It is also a full PC. Valve says you can install other software, or even Windows, if you want to. That openness is unusual for a games handheld.

## Valve's hardware record

Valve has tried hardware before with mixed results. The Steam Machines of 2015, also built around Linux, sold badly, partly because too few games ran on them. The Steam Controller was discontinued. The Valve Index headset did better but is a niche product. The difference this time is Proton: in 2015, Linux gaming depended on developers making native ports, and now it largely does not.

My opinion: if Valve meets the December date and the anti-cheat problem is solved, this could be the first time Linux becomes a normal gaming platform for people who never chose Linux. A single, popular, predictable hardware target is exactly what Linux gaming has been missing.

## Afterwards

The first customer units shipped in late February 2022, later than the planned December 2021. Game developers and modders started optimizing for the Steam Deck specifically. The device validated years of open-source graphics driver work by AMD and the broader Linux gaming community and significantly expanded the set of Windows games playable without a Windows license.

**Sources:** [Steam Deck Tech Specs (Valve)](https://www.steamdeck.com/en/tech), [Engadget: Valve's Steam Deck handheld PC starts at $399 and lands in December](https://www.engadget.com/valve-steam-deck-handheld-gaming-pc-181222143-181222817.html)
