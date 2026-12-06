---
title: Intel Introduces the First Mainstream SSDs
excerpt: "Intel's X25-M SSD in 2008: 35,000 random read IOPS against about 100 for hard drives, how NAND flash writes work, and how SSD prices fell."
date: 2008-08-19
permalink: /posts/2008/08/intel-introduces-the-first-mainstream-ssds/
tags:
  - hardware
  - computing
  - history
---

Intel introduced the X25-M (M for Mainstream) solid-state drive at its Developer Forum in August 2008, with shipments to system builders starting in September. The 80 GB model is priced at $595 in 1,000-unit quantities, and a 160 GB model is due to start sampling in the fourth quarter. Those prices are still far above hard disks, but the performance numbers explain why people are excited.

## The numbers

The X25-M uses 50 nm multi-level cell (MLC) NAND flash made by IM Flash Technologies, Intel's joint venture with Micron, and a controller designed by Intel. Intel quotes 250 MB/s for sequential reads, 70 MB/s for sequential writes and, most importantly, 35,000 random 4 KB reads per second (IOPS).

A good 7,200 RPM hard disk today reads about 80–120 MB/s sequentially, so the sequential gap is real but not dramatic. The random figure is where the two technologies are in different worlds. A hard disk must move its head and wait for the platter to turn, which takes 8–12 milliseconds on average, so it manages roughly 80–100 random reads per second. Flash has no moving parts and answers in microseconds. That makes the X25-M's random read figure several hundred times higher. In daily use, random reads are what you wait for when an operating system boots, an application starts, or a virus scanner walks through thousands of small files.

## Why writing to flash is hard

Reading flash is simple; writing it is not. NAND flash is written in pages of about 4 KB, but it can only be erased in much larger blocks, around 512 KB, and a page cannot be overwritten until its whole block has been erased. A naive drive would have to read an entire block, change a few pages, erase the block and write it all back for every small write. That is slow and wears the flash out quickly, since each MLC cell survives only a limited number of erase cycles.

The controller exists to avoid this. Like other modern SSD controllers, Intel's writes new data to free pages elsewhere and keeps a map from logical addresses to physical locations, marking the old pages as stale. Garbage collection later gathers the valid pages out of mostly stale blocks and erases them. Wear leveling spreads writes across all blocks so that no part of the chip wears out early. Early SSDs with weaker controllers became painfully slow on small random writes, which is exactly the problem Intel says it has solved. How well the drive holds up after months of heavy use is something only time will show.

For servers, Intel has also announced the X25-E, which uses single-level cell (SLC) flash. Storing one bit per cell instead of two gives much higher write endurance, at a much higher price per gigabyte.

## Cost

The price gap is still huge. Hard disks of 500 GB to 1 TB cost about $75–$150, so the X25-M is roughly 40–50 times more expensive per gigabyte. SSDs have so far appeared mainly as premium options: Apple's MacBook Air, introduced in January 2008, offers a 64 GB SSD for $999 extra.

## My view

I think the X25-M matters more than its price suggests. A drive with this random read performance makes an ordinary laptop feel faster than a new processor would, because storage has been the slowest part of the PC for years. With Intel's name behind it, PC makers and buyers will take SSDs seriously. For most people, though, the right setup for now is a small SSD for the system and programs, with a hard disk for everything else. When prices fall far enough, I expect the hard disk to move to the role of bulk storage only.

## Afterwards

The 160 GB model began shipping in December 2008 at $945. The X25-M remained the benchmark for random read performance through mid-2009, when the second-generation X25-M, built on a 34 nm process and priced at $225 for 80 GB, made SSDs more affordable. By 2012, Samsung's 840 Series had pushed MLC SSD prices to about $0.70 per gigabyte, and by 2015 the 850 EVO with 3D V-NAND reached about $0.35 per gigabyte, by which time SSDs had replaced hard disks as the default boot drive in new laptops.

**Sources:** [Intel Introduces Solid-State Drives for Notebook and Desktop Computers](https://www.intc.com/news-events/press-releases/detail/1338/intel-introduces-solid-state-drives-for-notebook-and-desktop-computers), [Intel press release on the 34nm X25-M, July 2009](https://www.intel.com/pressroom/archive/releases/2009/20090721comp.htm), [Intel Begins Shipping 160GB Solid-State SATA Drives for Laptops (eWeek)](https://www.eweek.com/storage/intel-begins-shipping-160gb-solid-state-sata-drives-for-laptops/)
