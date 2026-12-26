---
title: Valve Releases the Steam Deck
excerpt: "The Steam Deck shipped in February 2022: its AMD APU, SteamOS and Proton compatibility layer, shader pre-caching, and how it mainstreamed handheld PC gaming."
date: 2022-02-25
permalink: /posts/2022/02/valve-releases-the-steam-deck/
tags:
  - hardware
  - software
  - computing-history
---

Today Valve sends the first order emails for the Steam Deck. People who paid a $5 reservation fee, starting in July 2021, are invited in the order they reserved, have three days to complete the purchase, and the first units ship on February 28. The device was originally planned for December 2021 and was delayed by the same component shortages that hit the rest of the industry. Reviews also appeared today, so we can now see in detail how it works outside Valve's own demonstrations.

## A PC shaped like a Switch

The Steam Deck looks like a large Nintendo Switch, but inside it is a small PC. Its custom AMD chip combines a four-core, eight-thread Zen 2 processor with an RDNA 2 graphics unit, the same generation of technology used in the PlayStation 5 and Xbox Series consoles, at a much lower power level. CPU and GPU share 16 GB of LPDDR5 memory. The 7-inch screen has a resolution of 1280×800, low by phone standards but sensible for this GPU: rendering fewer pixels lets recent games run at playable frame rates and saves battery. Valve quotes two to eight hours of battery life, which in practice means about two hours for a demanding 3D game and much longer for small indie titles.

There are three models: 64 GB of eMMC storage for $399, a 256 GB NVMe SSD for $529, and 512 GB with an anti-glare screen for $649. The processor and memory are the same in all of them. That pricing matters. A $399 device that can play a large part of a Steam library puts it close to console prices, not gaming laptop prices.

## Linux, without asking the user to care

The software is the more interesting part. The Deck runs SteamOS 3, a new version of Valve's operating system based on Arch Linux. By default you see a game-console interface. Behind it is a full KDE Plasma desktop, and you can switch to it to install other software, use a browser, or treat the Deck as a small Linux computer.

Almost all PC games are written for Windows, so the Deck depends on Proton, the compatibility layer Valve has developed since 2018. Proton is based on Wine, which reimplements the Windows API on Linux, and it translates Direct3D graphics calls to Vulkan through DXVK (for Direct3D 9 to 11) and VKD3D-Proton (for Direct3D 12). When this works, a Windows game runs without the developer doing anything.

Not every game works, so Valve has started reviewing titles and labeling them "Verified", "Playable", "Unsupported" or "Unknown". A Verified game must work with the built-in controls, show readable text on the small screen, and run well by default. A Playable game works but may need the touchscreen or a keyboard for some menus. This is a practical answer to a question Linux gaming has had for decades: users do not want to read a compatibility forum before buying a game.

Anti-cheat software was the biggest obstacle. Many popular multiplayer games use Easy Anti-Cheat or BattlEye, which refused to run under Proton. In the second half of 2021 both added Proton support, but each game's developer still has to enable it, so some well-known multiplayer games remain unavailable on the Deck at launch.

Valve also uses its fixed hardware to reduce stutter. A PC game often compiles shaders the first time it needs them, which causes short freezes. Because every Deck has the same GPU and drivers, Steam can download shaders already compiled for that exact configuration before the game starts.

## Not the first handheld PC

Handheld gaming PCs are not new. GPD has sold Windows handhelds since 2016, and Aya and OneXPlayer joined it more recently, but these devices were expensive, Windows was awkward to use with a gamepad on a small screen, and they never left the enthusiast niche. Valve has two advantages those companies did not: it owns the store where most PC games are bought, and it can afford to sell hardware at a price that makes the platform attractive.

The Deck also has rough edges at launch. The official dock, which would add display output, Ethernet and USB ports for desk use, has been delayed, and the verified list is still short compared with the full Steam catalog.

## My view

I see the Steam Deck as an operating-systems story more than a hardware story. For years, desktop Linux was told it could not succeed in gaming because the games were written for Windows. Valve's answer is not to convince every developer to port their game. It is to make the compatibility layer good enough that the question disappears for the player. If it works at this scale, the Deck may do more for Linux on personal devices than many years of desktop releases. If many popular games stay broken or anti-cheat support stays thin, it will be remembered as an impressive niche device. The next few months of compatibility updates will decide which.

## Afterwards

The official dock went on sale on October 6, 2022. By the end of 2022, Valve reported thousands of Deck Verified and Playable titles, and the product's success demonstrated that Steam's 50,000-title Windows game library could serve as a Linux gaming catalog with compatibility software. An OLED model launched in November 2023 with a 90Hz OLED display and improved battery life.

**Sources:** [Steam Deck tech specs (Valve)](https://www.steamdeck.com/en/tech/deck), [Steam Deck will begin shipping on February 28 (PC Gamer)](https://www.pcgamer.com/steam-deck-will-begin-shipping-on-february-28), [Steam Deck Docking Station Now Available at $89 (The FPS Review)](https://www.thefpsreview.com/2022/10/06/steam-deck-docking-station-now-available-for-pre-order-at-89)
