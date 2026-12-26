---
title: AMD Launches Ryzen
excerpt: "AMD's March 2017 Ryzen launch: the Zen architecture replacing Bulldozer, the Ryzen 7 lineup and prices, and the competitive pressure it put on Intel."
date: 2017-03-15
permalink: /posts/2017/03/amd-launches-ryzen/
tags:
  - hardware
  - computing
  - history
---

AMD's Ryzen processors went on sale on March 2, 2017, and after two weeks of reviews and arguments it is clear that AMD is competitive in desktop CPUs again for the first time in about ten years.

## The lineup

The first three chips are all Ryzen 7 parts with 8 cores and 16 threads:

- Ryzen 7 1800X: 3.6 GHz base, 4.0 GHz boost, $499
- Ryzen 7 1700X: 3.4 GHz base, 3.8 GHz boost, $399
- Ryzen 7 1700: 3.0 GHz base, 3.7 GHz boost, 65 W, $329, with a cooler in the box

All use the new AM4 socket with X370 or B350 motherboards and DDR4 memory, and all have unlocked multipliers. AMD says cheaper Ryzen 5 and Ryzen 3 chips with fewer cores will follow later this year.

The comparison AMD chose for the 1800X is Intel's Core i7-6900K, also 8 cores and 16 threads, at $1,089. In multi-threaded work such as rendering, video encoding and compiling, the 1800X is close to the 6900K at less than half the price. For people who do that kind of work, the price of an 8-core desktop has just been cut in half.

## Zen replaces Bulldozer

Behind Ryzen is Zen, a new microarchitecture designed by a team that included Jim Keller, who returned to AMD in 2012. It replaces the Bulldozer family, which AMD shipped from 2011. Bulldozer paired two integer cores with one shared floating-point unit in a "module". The idea was more cores for the same area, but single-thread performance was poor and power use was high, and AMD has spent years selling cheap chips because of it.

Zen goes back to a more conventional, wider core. It adds simultaneous multithreading (two threads per core, like Intel's Hyper-Threading), a 192-entry reorder buffer, better branch prediction and a micro-op cache. Each core has 512KB of L2 cache. Cores are grouped in four-core complexes (CCX), each with 8MB of shared L3; a Ryzen 7 has two of them, linked by AMD's Infinity Fabric. AMD's target was 40% more instructions per clock than its previous core, Excavator. It says it reached about 52%.

Manufacturing helps too. Zen is made on GlobalFoundries' 14nm FinFET process, licensed from Samsung. AMD's FX desktop chips stayed on 32nm while Intel moved to 22nm and then 14nm. For the first time in years AMD is not a full process generation behind.

## The arguments of the first two weeks

The launch has not been free of controversy. In games at 1080p, where the CPU matters most, Ryzen often trails Intel's four-core Core i7-7700K, which has fewer cores but higher clocks and a single-thread advantage. Some reviewers suspected the Windows 10 scheduler of placing threads badly across the two CCXs; AMD said this week that it had investigated and that the scheduler is working correctly. The split L3 and the speed of the link between the CCXs, which depends on memory speed, seem to explain part of the gap. Early motherboards also had BIOS and memory compatibility problems, and fast DDR4 kits do not always run at their rated speed yet.

These are real issues, but they are the kind that firmware updates and game patches can partly fix. The basic result is not in doubt: AMD now has a core within reach of Intel's best, with more of them per dollar.

## What comes next

AMD has said Zen will also be used in server chips. In early March it previewed Naples, a 32-core, 64-thread server processor with eight DDR4 memory channels, due in the second quarter. If that chip performs like the desktop parts, Intel's very profitable server business will face real competition too.

My view: Ryzen is the most important CPU launch in years, not because it beats Intel everywhere, which it does not, but because it ends a period in which Intel had no reason to add cores or cut prices. Buyers of any brand will benefit from that.

## Afterwards

Ryzen 5 (six and four cores) launched in April 2017 and Ryzen 3 (4-core) in July 2017. EPYC for servers launched in June 2017 and Threadripper for HEDT in August 2017. Intel's Core i9 Skylake-X chips followed in the same year with up to 18 cores and lower prices per core (the ten-core Core i9-7900X cost $999, against $1,723 for the ten-core Core i7-6950X a year before), and then came Coffee Lake in October 2017 (raising Core i5 from 4 to 6 cores and Core i7 from 4 to 6 cores). AMD's Zen 2 (7nm, July 2019) and Zen 3 (7nm, November 2020) continued to close and then surpass Intel's IPC advantage, reversing a competitive dynamic that had lasted a decade.

**Sources:** [AMD Ryzen 7 1800X CPU Review (KitGuru)](https://www.kitguru.net/components/cpu/luke-hill/amd-ryzen-7-1800x-cpu-review/all/1/), [Ryzen review: AMD is back (PCWorld)](https://www.pcworld.com/article/412262/ryzen-review-amd-is-back.html), [Intel Core X-series specifications (Tom's Hardware)](https://www.tomshardware.com/news/intel-core-skylake-x-specifications,35176.html)
