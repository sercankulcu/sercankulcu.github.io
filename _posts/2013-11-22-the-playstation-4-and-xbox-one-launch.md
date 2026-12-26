---
title: The PlayStation 4 and Xbox One Launch
excerpt: "Comparing the 2013 PS4 and Xbox One launches: shared AMD x86-64 hardware, GDDR5 vs. DDR3 plus ESRAM, the Xbox DRM reversal, and how the generation played out."
date: 2013-11-22
permalink: /posts/2013/11/the-playstation-4-and-xbox-one-launch/
tags:
  - technology
  - computing-history
  - history
---

Today Microsoft's Xbox One goes on sale at $499, a week after Sony's PlayStation 4 launched in North America at $399 on November 15. Sony said it sold more than a million PS4s in the first 24 hours. For the first time in a while, the two machines are close enough in design that they can be compared almost part by part, and the differences that remain say a lot about what each company was trying to build.

## Same family, different choices

Both consoles use an AMD chip that combines eight low-power "Jaguar" x86-64 CPU cores with a GCN (Graphics Core Next) GPU on one die. The PS4's cores run at 1.6 GHz and the Xbox One's at 1.75 GHz. This is a sharp break from the last generation. The PS3 used IBM's Cell, with one PowerPC core and seven usable Synergistic Processing Elements that had to be fed work explicitly by the programmer. The Xbox 360 used a three-core PowerPC chip, also from IBM.

Cell was powerful on paper and painful in practice. Studios spent years learning to split their engines into small jobs for the SPEs, and many multi-platform games looked worse on PS3 than on Xbox 360 because of it. With x86-64 on both new consoles, a developer with PC experience can start working immediately, and code moves between PC, PS4 and Xbox One with far less rewriting. The trade-off is that Jaguar cores are designed for tablets and cheap laptops, so neither console has a strong CPU. Games that depend on heavy simulation will have to spread work across all eight cores.

## Memory is where they split

The bigger difference is memory. The PS4 uses a single 8 GB pool of GDDR5 with 176 GB/s of bandwidth, shared by the CPU and GPU. Developers can decide how much goes to game logic and how much to textures and frame buffers, without managing separate budgets.

Microsoft chose 8 GB of DDR3 with 68.3 GB/s, plus 32 MB of fast ESRAM on the chip itself, rated at up to 204 GB/s. DDR3 was cheaper and more certain to be available in large amounts when the design was fixed; the ESRAM was there to make up the bandwidth for the most demanding GPU work. But 32 MB is small. A full set of 1080p render targets barely fits, and engines must decide what to keep in ESRAM and move data in and out. Microsoft also gave more of the chip area to ESRAM, which left room for fewer GPU compute units: the PS4's GPU is rated at 1.84 TFLOPS against the Xbox One's 1.31, about 40% more.

The gap is already visible. Call of Duty: Ghosts runs at native 1080p on PS4 and at 720p upscaled on Xbox One, and Battlefield 4 runs at 900p on PS4 against 720p on Xbox One.

## A launch shaped by the spring

Microsoft also had a harder year before launch. When the Xbox One was revealed, Microsoft said the console would need to check in online once every 24 hours and that used-game sales would be restricted. The backlash was immediate, and Sony used it openly in its own presentation. In June Microsoft reversed both policies. It also kept Kinect in every box, which explains much of the $100 price difference: the Xbox One is designed as a living-room device for TV, voice and apps as well as games.

## My view

On hardware alone, Sony made the cleaner set of decisions: simpler memory, a stronger GPU and a lower price. Microsoft's design makes sense if you believe Kinect and TV integration will matter as much as raw graphics, and I am not convinced most buyers in 2013 believe that. The bigger change, though, is shared by both. With PC-like hardware in all three places, the console generation looks less like a set of separate worlds and more like one platform with three storefronts.

## Afterwards

In June 2014, Microsoft introduced a Kinect-free Xbox One bundle at $399. The GPU gap showed in cross-platform comparisons throughout the generation: games running at native 1080p on PS4 often ran at 900p or upscaled on Xbox One. PS4 outsold Xbox One substantially throughout the generation, reaching 100 million units by July 2019, while Xbox One sales, which Microsoft stopped reporting, were estimated at 51 million by mid-2020. The way games were sold changed too: both consoles had Blu-ray drives, but in the year to March 2020 downloads made up 51% of full-game sales on PS4.

**Sources:** [Sony Has Sold 100 Million PS4 Consoles - CBS News](https://www.cbsnews.com/detroit/news/sony-has-sold-100-million-ps4-consoles/), [Microsoft Confirms Xbox One Sales Were Less Than Half Of The PS4 (GameSpot)](https://www.gamespot.com/articles/microsoft-confirms-xbox-one-sales-were-less-than-half-of-the-ps4/1100-6506476/), [Sony's full year results (MCV)](https://mcvuk.com/business-news/analysis-sonys-full-year-results-see-dip-for-end-of-ps4-era-but-reassure-with-a-strong-digital-performance)
