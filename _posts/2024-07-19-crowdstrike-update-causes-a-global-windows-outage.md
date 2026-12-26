---
title: CrowdStrike Update Causes a Global Windows Outage
excerpt: "How a faulty CrowdStrike Falcon content update crashed millions of Windows PCs on July 19, 2024, why recovery was manual, and what the outage cost."
date: 2024-07-19
permalink: /posts/2024/07/crowdstrike-update-causes-a-global-windows-outage/
tags:
  - security
  - software
  - computing-history
---

This morning, check-in desks, hospital reception computers and the screens above airport gates around the world showed the same thing: a blue page saying that Windows had run into a problem. It looked like the largest cyberattack in history. It was a security company's own update.

The company is CrowdStrike, and its product, Falcon, watches computers for signs of an attack. At 04:09 UTC it sent its customers a small file, one of the routine updates that tell the program what to look for. The file was faulty. Falcon crashed while reading it, Windows crashed with Falcon, and at the next start the same file was read again. Many machines have been going round in that circle all day.

CrowdStrike noticed quickly and withdrew the file at 05:27. Those 78 minutes explain why some offices had a normal Friday and others did not: a computer that was switched off during that time never received the file.

## Why one program could do this

If a word processor crashes, you lose a document. Falcon runs inside the kernel, the part of the system where the processor trusts the code completely. There is a good reason for that. An attacker who controls a computer can hide from ordinary programs, so a program that wants to see everything has to sit below them. The price is that there is nobody underneath to catch its mistakes. When code in the kernel reads memory it should not read, the only safe thing Windows can do is stop.

There was another surprise. Companies usually test a new version of a program on a few machines before giving it to everybody. This file did not count as a new version, only as new content, so it went everywhere at once.

## Who was hit

Nobody has a reliable number of machines yet. Home users hardly noticed, because Falcon is sold to organizations, and that is exactly why the effect was so visible. United, Delta, American and dozens of other airlines lost check-in desks and crew planning, and thousands of flights have been cancelled. Hospitals in Britain, Germany and the United States postponed operations because they could not open patient records. Banks and payment systems had trouble, Sky News in Britain went off the air for part of the morning, and in some American states, among them Alaska and Ohio, even the 911 emergency lines were partly out.

## Fifteen minutes, times thousands

The repair is simple. Start the computer in safe mode, open `C:\Windows\System32\drivers\CrowdStrike\`, delete the file whose name begins with `C-00000291`, and restart. Anybody can do it in a quarter of an hour.

But somebody has to do it, at the keyboard, on every machine. The tools that let one administrator repair a thousand computers from a desk need those computers to start first. If the disk is encrypted with BitLocker, which a careful company will have done, safe mode also asks for a recovery key of 48 digits. In some places the keys could not be reached, because the systems that held them were down as well. For machines in the cloud there are separate instructions, but for the ones in offices, shops and airports people are walking from desk to desk tonight.

CrowdStrike says that this was a defect and not an attack, and there is no reason to doubt it. That is only partly comforting. The companies that suffered most today were the ones that had done what they were told: they bought good protection, installed it everywhere and let it update itself. Those are still the right things to do. But an update that can stop a whole airline should perhaps visit a few hundred machines first, and wait an hour, before it visits the rest.

The [Operating Systems course](/teaching/operating-systems/?lang=en) explains kernel mode and why a faulty driver can take down the whole system.

## Afterwards

On July 20 Microsoft estimated that about 8.5 million Windows devices had been affected, less than 1 percent of all Windows machines, and released a USB recovery tool. CrowdStrike's reviews explained that a bug in the program that checks such files before release had let the faulty one through, and that it made the sensor read memory out of bounds. Delta was hit hardest among the airlines: it cancelled about 7,000 flights over five days, put its loss at about $500 million and faced an investigation by the US Department of Transportation. Asked why security companies are allowed into the kernel at all, Microsoft pointed to an agreement it had made with the European Commission in 2009.

**Sources:** [Technical Details on Today's Outage (CrowdStrike)](https://www.crowdstrike.com/en-us/blog/falcon-update-for-windows-hosts-technical-details/), [Helping our customers through the CrowdStrike outage (Microsoft)](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/), [Preliminary Post Incident Review (CrowdStrike)](https://www.crowdstrike.com/blog/falcon-content-update-preliminary-post-incident-report/), [Delta's CEO on the cost of the outage (NPR)](https://www.npr.org/2024/07/31/nx-s1-5058652/delta-crowdstrike-outage-500-million-dollars), [Microsoft and the 2009 EU agreement (Computerworld)](https://www.computerworld.com/article/3475903/microsoft-pins-windows-outage-on-eu-enforced-interoperability-deal.html), [BitLocker workaround may offer aid for CrowdStrike customers (TechTarget)](https://www.techtarget.com/searchsecurity/news/366599172/BitLocker-workaround-may-offer-aid-for-CrowdStrike-customers)
