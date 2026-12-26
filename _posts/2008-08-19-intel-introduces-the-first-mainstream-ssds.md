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

Intel introduced the X25-M (M for Mainstream) solid-state drive at its Developer Forum in August 2008, with the first drives due in about a month. It will come in 80 GB and 160 GB sizes. Intel has not fixed the prices yet, but early estimates are about $8 per gigabyte, or $640 for the 80 GB model. That is still far above hard disks, but the performance numbers explain why people are excited.

## The numbers

The X25-M uses 50 nm multi-level cell (MLC) NAND flash made by IM Flash Technologies, Intel's joint venture with Micron, and a controller designed by Intel. Intel quotes 250 MB/s for sequential reads, 70 MB/s for sequential writes and, most importantly, 35,000 random 4 KB reads per second (IOPS).

A good 7,200 RPM hard disk today reads about 80–120 MB/s sequentially, so the sequential gap is real but not dramatic. The random figure is where the two technologies are in different worlds. A hard disk must move its head and wait for the platter to turn, which takes 8–12 milliseconds on average, so it manages roughly 80–100 random reads per second. Flash has no moving parts and answers in microseconds. That makes the X25-M's random read figure several hundred times higher. The figure is for many requests queued at once; one request at a time, the gap is nearer a hundred times. In daily use, random reads are what you wait for when an operating system boots, an application starts, or a virus scanner walks through thousands of small files.

## Why writing to flash is hard

Reading flash is simple; writing it is not. NAND flash is written in pages of about 4 KB, but it can only be erased in much larger blocks, around 512 KB, and a page cannot be overwritten until its whole block has been erased. A naive drive would have to read an entire block, change a few pages, erase the block and write it all back for every small write. That is slow and wears the flash out quickly, since each MLC cell survives only a limited number of erase cycles.

The controller exists to avoid this. Like other modern SSD controllers, Intel's writes new data to free pages elsewhere and keeps a map from logical addresses to physical locations, marking the old pages as stale. Garbage collection later gathers the valid pages out of mostly stale blocks and erases them. Wear leveling spreads writes across all blocks so that no part of the chip wears out early. Early SSDs with weaker controllers became painfully slow on small random writes, which is exactly the problem Intel says it has solved. How well the drive holds up after months of heavy use is something only time will show.

For servers, Intel has also announced the X25-E, which uses single-level cell (SLC) flash. Storing one bit per cell instead of two gives much higher write endurance, at a much higher price per gigabyte.

## Cost

The price gap is still huge. Hard disks of 500 GB to 1 TB cost about $75–$150, so at $8 per gigabyte the X25-M would be roughly 50 times more expensive for the same space. SSDs have so far appeared mainly as premium options: Apple's MacBook Air, introduced in January 2008, offered a 64 GB SSD for $999 extra, a price cut to $599 in July.

## My view

I think the X25-M matters more than its price suggests. A drive with this random read performance makes an ordinary laptop feel faster than a new processor would, because storage has been the slowest part of the PC for years. With Intel's name behind it, PC makers and buyers will take SSDs seriously. For most people, though, the right setup for now is a small SSD for the system and programs, with a hard disk for everything else. When prices fall far enough, I expect the hard disk to move to the role of bulk storage only.

## Afterwards

The 80 GB model began shipping on September 8, 2008, at $595 in 1,000-unit quantities. The 160 GB model began shipping in December 2008 at $945. The X25-M remained the benchmark for random read performance through mid-2009, when the second-generation X25-M, built on a 34 nm process and priced at $225 for 80 GB, made SSDs more affordable. By 2012, Samsung's 840, built on cheaper three-bit TLC flash, had pushed SSD prices to about $0.70 per gigabyte, and by 2015 the 850 EVO with 3D V-NAND reached about $0.35 per gigabyte. Laptops changed more slowly: only about a quarter of new ones had an SSD in 2015, and 45% in 2017.

**Sources:** [Intel announces its first SSDs, plans to ship in a month (Engadget, 19 August 2008)](https://www.engadget.com/2008-08-19-intel-announces-its-first-ssds-plans-to-ship-in-a-month.html), [MacBook Air SSD prices drop (Engadget, July 2008)](https://www.engadget.com/2008-07-03-macbook-air-ssd-prices-drop.html), [Intel Introduces Solid-State Drives for Notebook and Desktop Computers](https://www.intc.com/news-events/press-releases/detail/1338/intel-introduces-solid-state-drives-for-notebook-and-desktop-computers), [Intel press release on the 34nm X25-M, July 2009](https://www.intel.com/pressroom/archive/releases/2009/20090721comp.htm), [Intel Begins Shipping 160GB Solid-State SATA Drives for Laptops (eWeek)](https://www.eweek.com/storage/intel-begins-shipping-160gb-solid-state-sata-drives-for-laptops/), [Samsung SSD 840 Specs Revealed (The SSD Review, September 2012)](https://www.thessdreview.com/daily-news/latest-buzz/samsung-ssd-840-specs-revealed-tlc-memory-to-equal-competitors-mlc-ssd-lifespan/), [SSD adoption in notebooks, 2015 (TrendForce)](https://www.trendforce.com/presscenter/news/20151126-9104.html), [SSD adoption in notebooks, 2017 (I-Connect007)](https://iconnect007.com/article/109544/ssd-price-drop-will-drive-the-adoption-rate-of-ssd-in-notebooks-to-50/109547/ein)
