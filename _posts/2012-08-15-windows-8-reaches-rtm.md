---
title: Windows 8 Reaches RTM
excerpt: "Windows 8 reached RTM in August 2012: the Metro Start screen, WinRT apps beside the Win32 desktop, and why the dual design confused mouse users."
date: 2012-08-15
permalink: /posts/2012/08/windows-8-reaches-rtm/
tags:
  - software
  - programming
  - computing-history
---

Windows 8 reached RTM (release to manufacturing) on August 1, 2012, and today, August 15, Microsoft made the final build available to MSDN and TechNet subscribers. PC makers have had the RTM build, number 9200, since August 1 so that they can prepare factory images. Business customers with Software Assurance can download the Enterprise edition from tomorrow, volume licence customers without it can buy from September 1, and the public sale date is October 26, 2012, almost exactly three years after Windows 7 launched in October 2009.

The road here was public. Microsoft showed the Developer Preview at its BUILD conference last September, released the Consumer Preview on February 29 and the Release Preview at the end of May. Millions of people have tried the new interface already, which is part of why the reactions to the final build are so mixed.

## Editions and prices

For consumers there are only two x86 editions this time, Windows 8 and Windows 8 Pro, plus Windows RT, which comes preinstalled on ARM tablets and cannot be bought separately. Enterprise is for volume licensing. Microsoft has also announced that people running Windows XP, Vista or 7 will be able to upgrade to Windows 8 Pro by download for $39.99 until the end of January 2013, and buyers of a Windows 7 PC between June 2 and January 31 can get the upgrade for $14.99. The $39.99 price is lower even than the $49.99 pre-order offer for the cheapest Windows 7 upgrade in 2009, which suggests Microsoft knows it has to persuade people.

## Two systems in one

Windows 8 is built around a new full-screen Start screen: a grid of Live Tiles that replaces the Start menu. Live Tiles show updated content, such as news headlines, unread mail, weather or scores, without opening the app. Until a few days ago Microsoft called this design language "Metro"; reports say it has dropped the name over a trademark issue, and nobody yet knows what the official replacement will be.

The new-style apps use the Windows Runtime (WinRT) API, run full screen in a sandbox with limited permissions, and can be installed only from the Windows Store. Next to them, the traditional Win32 desktop is still there, and Internet Explorer 10 for the desktop, Office and all existing third-party software run there unchanged. The Start button has gone from the taskbar; the Start screen appears when you press the Windows key or move the mouse to the bottom-left corner.

Under the new surface there are real improvements that get less attention: faster startup, a new Task Manager, File History for backups, Refresh and Reset options that repair Windows without a full reinstall, Storage Spaces for pooling disks, and Hyper-V virtualization in the Pro edition.

## Why the dual design worries me

The result is two parallel ecosystems on one machine, with different programming models (WinRT and Win32), different ways of installing software (the Store and ordinary installers), different security models and very different interfaces (touch-first full screen and the windowed desktop).

On a tablet, the new side makes sense. But most people who move to Windows 8 in the next few years will do it on ordinary desktops and laptops with a mouse and keyboard. For them, gestures such as swiping from the right for the Charms bar or from the left to switch apps become hidden hot corners, and the jump between the full-screen Start screen and the desktop feels abrupt. The Store also needs time: at RTM it has only a small number of apps, far fewer than the iOS and Android stores, and the new interface is only as good as the apps written for it.

My guess is that Microsoft accepted this trade on purpose. It needs developers to write touch apps before tablets with Windows arrive, and putting the Start screen in front of every PC user is the fastest way to create that audience. Whether desktop users will accept being that audience is the open question for October.

**Sources:** [Windows 8 has reached the RTM milestone (Windows Experience Blog, August 1, 2012)](http://blogs.windows.com/windowsexperience/2012/08/01/windows-8-has-reached-the-rtm-milestone/), [Releasing Windows 8 (Building Windows 8 blog, August 1, 2012)](https://learn.microsoft.com/en-us/archive/blogs/b8/releasing-windows-8-august-1-2012), [Microsoft unveils $40 Windows 8 upgrade (Computerworld)](https://www.computerworld.com/article/1426825/microsoft-unveils-40-windows-8-upgrade.html), [Windows 7 pricing (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2009/06/25/announcing-the-windows-7-upgrade-option-program-windows-7-pricing/)
