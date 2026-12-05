---
title: NVIDIA GTC Focuses on Blackwell Ultra and Rubin
excerpt: "NVIDIA GTC 2025: Blackwell Ultra with 288 GB HBM3e, the Rubin and Vera roadmap, liquid cooling, annual release cadence and soaring data-center revenue."
date: 2025-03-15
permalink: /posts/2025/03/nvidia-gtc-focuses-on-blackwell-ultra-and-rubin/
tags:
  - hardware
  - computing
  - history
---

NVIDIA's GTC conference opens in San Jose next week, from March 17 to 21, and the main topics are already known. Jensen Huang's keynote is expected to cover two things: Blackwell Ultra, the upgraded version of the current Blackwell GPUs, due in the second half of this year, and Rubin, the generation after it, planned for 2026.

None of this is a surprise. NVIDIA put both names on its public roadmap at Computex in June 2024, and Huang mentioned them again on the earnings call at the end of February. That itself is the most interesting part of the story.

## A chip every year

For most of its history NVIDIA released a new data-centre GPU architecture about every two years: Volta in 2017, Ampere in 2020, Hopper in 2022, Blackwell in 2024. Last June Huang said the company would now move to a one-year rhythm. The plan, as announced then, is Blackwell Ultra in 2025, Rubin with HBM4 memory in 2026, and Rubin Ultra in 2027. Rubin will be paired with a new Arm-based server CPU called Vera, the successor to the current Grace CPU.

Why speed up? Because the customers are spending money as fast as NVIDIA can ship. The AI labs and cloud providers are in a race to train larger models and to serve more users, and each new generation gives more work per watt and per dollar. A yearly cycle lets NVIDIA sell into that race more often, and it makes life harder for competitors, who are aiming at a target that moves every twelve months.

There is a cost for the customers, though. A data centre built around this year's hardware is already one generation old when next year's is announced. Buyers must decide whether to deploy now or wait, and they know that waiting is also a choice that costs them. Many have chosen to keep buying, and NVIDIA's revenue shows it.

## The money

On February 26, NVIDIA reported results for its fiscal quarter that ended in late January 2025. Data-centre revenue was $35.6 billion for the quarter, up 93% from a year earlier. Two years earlier the same business made under $4 billion a quarter. According to NVIDIA, Blackwell had already reached billions of dollars in sales in its first quarter on the market.

## What to watch next week

The headline numbers for Blackwell Ultra will probably be more memory and more low-precision throughput. Both matter for the new "reasoning" models, which produce long chains of intermediate text before giving an answer. That makes inference much more expensive than before, and memory size and bandwidth decide how much of a large model and its context can stay close to the GPU.

I will also be watching the physical side. The current GB200 NVL72 rack, with 72 GPUs connected into one NVLink domain, already needs liquid cooling and draws far more power than a traditional server rack. Each new generation pushes this further. At this point, the hard engineering problems in AI data centres are as much about power delivery, cooling and building construction as about chip design.

My view: GTC has become less a technology conference and more a planning meeting for NVIDIA's customers. The details matter, but the main message is the calendar. A company that can promise, and deliver, a new platform every year is very hard to compete with, as long as demand keeps growing. The question nobody on stage will ask is what happens to that calendar if it stops.

## Afterwards

At the keynote, NVIDIA confirmed Blackwell Ultra as the B300, sold in rack form as the GB300. It raised HBM3e memory to 288 GB per GPU, up from 192 GB on the B200, with NVLink 5 connecting up to 72 of these GPUs in a single domain. NVIDIA also gave more details of Rubin and the Vera CPU for 2026.

**Sources:** [NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025 (NVIDIA)](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2025)
