---
title: Microsoft Introduces Mesh for Mixed Reality
excerpt: "Microsoft Mesh, announced in March 2021: shared holographic collaboration on HoloLens 2, enterprise focus, Azure Spatial Anchors and later Teams integration."
date: 2021-03-15
permalink: /posts/2021/03/microsoft-introduces-mesh-for-mixed-reality/
tags:
  - technology
  - computing-history
  - history
---

Two weeks ago, at its Ignite conference on March 2, Microsoft announced Mesh, a cloud platform for shared mixed-reality experiences. The idea is simple to describe: people in different places put on a headset, or open an app on a phone or PC, and meet in the same space with the same 3D content in front of them. Each person sees the same hologram from their own position and can point at it, move it and talk about it.

Ignite was online this year because of the pandemic, and Microsoft used the opening as a show for Mesh. Alex Kipman, the Technical Fellow behind HoloLens, appeared as a "holoportation" of himself, a live 3D capture rather than a video window. Cirque du Soleil co-founder Guy Laliberté appeared the same way, and James Cameron and Niantic CEO John Hanke joined remotely. Niantic showed a proof-of-concept Pokémon GO battle on HoloLens 2, clearly labelled as a demo rather than a product.

## What Is Actually Available

The keynote looked like the future, but the products available today are more modest. There are two:

- a preview of the Mesh app for HoloLens 2, aimed at remote teams that want to look at 3D content together;
- a Mesh-enabled version of AltspaceVR, the social VR service Microsoft bought in 2017, offered to companies on request for virtual meetings, with business sign-in and session management.

At first, people appear as avatars. The photorealistic holoportation seen in the keynote is something Microsoft says users will get over time, not on day one. The developer platform, with tools for avatars, session management, spatial rendering, synchronising many users and holoportation, is promised for the coming months. Integration with Microsoft Teams and Dynamics 365 is also planned, but without a date.

## The Engineering Under It

The hard part of shared mixed reality is not drawing the hologram. It is making sure everyone agrees on where it is and what state it is in. Mesh runs on Azure, which handles identity and access, keeps the shared state of a session in sync across devices, and ties virtual content to physical places through Azure Spatial Anchors. An anchor lets a hologram stay at a fixed spot in a real room, such as a factory floor or a ship's laboratory, and appear in the same place when someone returns with another device.

Microsoft also says Mesh will work across many kinds of device: HoloLens 2, VR headsets, phones, tablets and ordinary PCs. That matters because almost nobody owns a HoloLens. The HoloLens 2 costs $3,500 and is sold to businesses. If Mesh only worked well on that headset, it would stay a niche tool. On a phone or a laptop the experience will be flatter, but at least everyone can join.

## Enterprise First

The examples Microsoft chose are telling. OceanX plans a Mesh "holographic laboratory" on its research ship, where scientists on board and on land can study 3D models of the sea floor together. Engineering reviews, training and design work are the use cases Microsoft keeps returning to: cases where seeing the shape of something in 3D is worth more than a screen-share.

This is a different bet from Facebook's. Facebook is selling the $299 Oculus Quest 2 to consumers and testing Horizon, an invite-only social VR world. Its message is about games, friends and, more recently, a virtual office. Microsoft is starting from companies that already pay for Azure and Teams and that can justify expensive hardware if it saves travel or mistakes. Both companies talk about people "being together" in virtual space; they are approaching it from opposite ends of the market.

## My View

Mesh is the most convincing argument for HoloLens I have seen, because it gives the headset a reason to be used by more than one person. A year of video calls has also made the problem it addresses easy to understand. Still, most of what was shown is a demonstration or a promise. The questions that decide whether Mesh matters are practical: how good the avatars feel in a long meeting, how reliable the sync is on ordinary networks, and whether the Teams integration arrives soon. Until then, Mesh is a platform announcement more than a product.

## Afterwards

Facebook renamed itself Meta in October 2021, seven months after this announcement, and made the consumer metaverse its central bet. At Ignite in November 2021 Microsoft announced Mesh for Teams and said it would arrive in 2022, but the schedule slipped. Microsoft closed AltspaceVR in March 2023. Immersive spaces in Teams entered public preview in November 2023 and became generally available in January 2024, with custom spaces tied to a Teams Premium licence. On 1 December 2025 Microsoft retired Mesh as a standalone platform, together with the 3D immersive view in ordinary Teams meetings; what remained was a separate Teams feature called immersive events. The enterprise framing turned out to be the sensible one, but even the enterprise version took almost three years to ship and ended up much smaller than the platform shown at Ignite.

**Sources:** [Microsoft Mesh: Ignite 2021 (Microsoft Source)](https://news.microsoft.com/source/features/innovation/microsoft-mesh/), [Microsoft Mesh in Teams GA (Redmond Magazine)](https://redmondmag.com/articles/2024/01/24/microsoft-mesh-in-teams-ga.aspx)
