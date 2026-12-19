---
title: Google Introduces Stadia
excerpt: "Google's Stadia cloud gaming service, announced in 2019, ran into latency limits and missing features and shut down in January 2023; the post explains why."
date: 2019-03-19
permalink: /posts/2019/03/google-introduces-stadia/
tags:
  - technology
  - computing-history
  - history
---

Google announced Stadia today at the Game Developers Conference in San Francisco. Phil Harrison, the former PlayStation and Xbox executive who now leads the project, described a game platform with no console at all: the game runs in a Google data center, and the player receives a video stream on a TV with a Chromecast, in the Chrome browser, or on a Pixel phone or tablet. Launch is planned for later in 2019 in the US, Canada, the UK and much of Europe. Prices and the game list were not announced.

## What Google showed

The idea was tested last October as Project Stream, when people could play Assassin's Creed Odyssey in Chrome. Stadia builds on that test. Each player gets a server instance with a custom AMD GPU rated at 10.7 teraflops, a 2.7 GHz x86 CPU and 16 GB of memory. For comparison, the Xbox One X is rated at 6 teraflops and the PS4 Pro at 4.2. The servers run Linux, and games are written for the Vulkan graphics API. Google promises up to 4K at 60 frames per second, with HDR.

Two parts of the announcement are clever. The first is YouTube: a "play now" button under a game trailer or a streamer's video could start the same game within seconds, with no download or install. The second is the Stadia controller, which connects over Wi-Fi directly to Google's servers rather than to the screen in front of you. This removes one wireless hop and lets you move between a TV and a laptop without pairing again. Google also announced its own game studio, Stadia Games and Entertainment, led by Jade Raymond, who previously worked on Assassin's Creed at Ubisoft.

## The hard part: latency

The weak point is the network. In a living room, pressing a button and seeing the result on screen already takes some time: the controller sends the input, the game updates, the GPU draws the frame and the TV displays it. With local consoles this input lag is often somewhere between 50 and 100 milliseconds. Streaming adds new steps to the same chain: the input travels to the data center, the finished frame is compressed into video, sent back over the internet and decoded at home.

At 60 frames per second a new frame appears every 16.7 milliseconds. That number is the frame time, not the whole latency budget, but it gives a sense of scale: every few milliseconds of network delay or video encoding is a large share of a frame. For a turn-based game or a slow adventure this hardly matters. For a fighting game or a competitive shooter, players will notice. Google says it will reduce the problem by placing servers close to users at the edge of its network, but a player far from a data center, or on a busy home Wi-Fi network, cannot be helped by GPU power.

Bandwidth is the other limit. Harrison told reporters that the Project Stream test needed about 25 megabits per second for 1080p at 60 frames per second. Many homes have that, but many do not, and data caps on some connections will make long sessions expensive. 4K will need more.

## My view

The engineering is impressive, and Google is one of the few companies with the data centers and network to try this at scale. Still, I see more open questions than answers today. How much will it cost? Will players buy each game again, or pay a subscription? Which publishers will commit, and what happens to my purchased games if Google loses interest, as it has with other products? For now, Stadia looks like a good way to try a game instantly from a YouTube video. Whether it can replace a console depends on prices and on the distance between the player and the nearest data center, and Google has not said much about either yet.

## Afterwards

The platform launched on November 19, 2019 in 14 countries with a Founder's Edition bundle ($129) containing a Stadia Controller, a Chromecast Ultra, and three months of Stadia Pro ($9.99/month), which offered 4K/60fps streaming and a rotating selection of free games. A free tier at 1080p/60fps was announced but not released until April 2020. Google shut Stadia down on January 18, 2023, refunding hardware purchases and game library credits. The failure was not purely technical: the service launched without YouTube integration that had been part of its reveal, lacked exclusive titles, and offered no offline play. Microsoft xCloud (now Xbox Cloud Gaming), NVIDIA GeForce Now, and Amazon Luna continued operating cloud streaming as supplementary services for players with existing game libraries, rather than as primary gaming platforms, which proved the more viable model.

**Sources:** [Stadia: a new way to play (Google blog)](https://blog.google/products-and-platforms/products/stadia/stadia-a-new-way-to-play/), [Become a Stadia founder (Google blog)](https://blog.google/products-and-platforms/products/stadia/summer-announcement/), [Google scores a custom AMD GPU to power its Stadia cloud gaming hardware (TechCrunch)](https://techcrunch.com/2019/03/19/google-scores-a-custom-amd-gpu-to-power-its-stadia-cloud-gaming-hardware/)
