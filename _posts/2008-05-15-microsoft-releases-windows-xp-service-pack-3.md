---
title: Microsoft Releases Windows XP Service Pack 3
excerpt: "Windows XP SP3 in 2008: what it bundled, why Vista's weak reception made it necessary, and how XP lived on until the WannaCry patch of 2017."
date: 2008-05-15
permalink: /posts/2008/05/microsoft-releases-windows-xp-service-pack-3/
tags:
  - hardware
  - software
  - computing-history
---

Windows XP Service Pack 3 is finally out. Microsoft finished it on April 21, 2008, and planned to put it on the web on April 29, but held it back at the last minute because of a compatibility problem with Microsoft Dynamics Retail Management System. The download appeared on May 6 through the Download Center and Windows Update. Microsoft says automatic delivery to home users through Automatic Updates will start in the early summer.

The timing says a lot. XP was released to manufacturing in August 2001, Service Pack 2 arrived in August 2004, and Windows Vista has been on sale since January 2007. Yet here is Microsoft, more than six and a half years after XP first shipped, still investing in it.

## What is inside

SP3 is mostly a roll-up. It collects about 1,174 hotfixes and security updates released since SP2, so a fresh XP installation no longer needs hours of patching before it is safe to connect to the internet. The standalone network package is about 316 MB, one of the largest service packs Microsoft has shipped. It can only be installed on top of SP1 or SP2.

There are a few new pieces, taken from Vista and Windows Server 2008:

- **Network Access Protection (NAP) client.** An enterprise network can check whether a connecting PC is patched and has its security software running, and refuse access if not.
- **Black Hole Router Detection.** Better TCP behaviour on networks where routers silently drop packets, a common cause of connections that hang.
- **Updated cryptographic components.**

Just as interesting is what is not included. Internet Explorer 7 and Windows Media Player 11 have been available separately since late 2006, and SP3 does not force either on users. There is no Aero Glass, no Sidebar and no User Account Control. SP3 is a maintenance release for the existing XP base, not a bridge to Vista.

Early reports also show that a large update to an old system brings its own surprises. Some HP machines with AMD processors, built from a disk image prepared for Intel systems, have been stuck in a reboot loop after installing SP3. It is a reminder to test before rolling it out across an office.

## Why XP still matters

The real reason for SP3 is Vista's weak reception. Vista needs about 1 GB of RAM for a comfortable experience with Aero, while XP runs well on 512 MB, and a large part of the installed PC base, especially in companies, does not meet that bar. Driver support was poor at Vista's launch: many printers, scanners and specialist devices had no working drivers for months. For businesses, moving off XP means testing every application again, retraining users and often buying new hardware, and for most office work Vista offers little in return.

So customers are staying. PC makers such as Dell still offer XP on some systems, and Microsoft has extended XP Home for the new class of small, cheap laptops such as the Asus Eee PC, where Vista simply does not fit. Microsoft's general sale of XP to PC makers is still due to end on June 30, 2008, and SP3 does not change XP's support dates. Extended support ends on April 8, 2014.

## My view

I think SP3 is the right move, and also an admission. Millions of PCs will run XP for years, and those machines need a clean, current, patched starting point. At the same time, releasing a large service pack for a nearly seven-year-old system, more than a year after its successor launched, shows how hard it is to replace an operating system that already works well enough. The next version of Windows will have to be lighter and more compatible than Vista if Microsoft wants people to leave XP.

## Afterwards

During 2008, XP fell from about 76 to about 65 percent of the computers seen on the web by Net Applications. When extended support ended on April 8, 2014, an estimated 25–30 percent of Windows PCs were still running XP; Microsoft offered paid Custom Support only to enterprise customers. In 2017 the EternalBlue exploit for Windows SMBv1, developed by the NSA and leaked by the Shadow Brokers group, was patched in MS17-010 on March 14. The WannaCry ransomware then spread through unpatched systems on May 12, 2017, infecting more than 300,000 machines in about 150 countries, including NHS hospital systems in the United Kingdom, and Microsoft released an emergency patch even for the unsupported XP, although nearly all the infected machines turned out to run Windows 7. The long life that SP3 helped give XP made it very hard to retire.

**Sources:** [Windows XP lifecycle (Microsoft Learn)](https://learn.microsoft.com/en-us/lifecycle/products/windows-xp), [Windows XP Service Pack 3 RTM / RTW (Microsoft Ask Performance blog)](https://techcommunity.microsoft.com/blog/askperf/windows-xp-service-pack-3-rtm--rtw/373027), [FAQ: What you should know before installing Windows XP SP3 (Computerworld)](https://www.computerworld.com/article/1397251/faq-what-you-should-know-before-installing-windows-xp-sp3.html), [Windows XP share at the end of 2007 (Computerworld)](https://www.computerworld.com/article/1572639/mac-market-share-breaks-8-mark-in-2007-s-final-days.html), [Windows XP share at the start of 2009 (Softpedia)](https://news.softpedia.com/news/Vista-and-XP-Leave-Windows-7-to-Deal-with-Mac-OS-X-and-Linux-101192.shtml), [No, Windows XP didn't fuel WannaCry (Computerworld)](https://www.computerworld.com/article/1681335/no-windows-xp-didnt-fuel-wannacry.html)
