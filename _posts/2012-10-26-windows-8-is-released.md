---
title: Windows 8 Is Released
excerpt: "Windows 8 and its Start Screen, WinRT apps, fast startup and Secure Boot, why adoption lagged Windows 7, and how 8.1 and Windows 10 walked the design back."
date: 2012-10-26
permalink: /posts/2012/10/windows-8-is-released/
tags:
  - software
  - programming
  - computing-history
---

Microsoft releases Windows 8 today, October 26, 2012, three years after Windows 7. Owners of Windows XP, Vista or 7 can download an upgrade to Windows 8 Pro for $39.99 until January 31, 2013, and people who bought a Windows 7 PC since June can get it for $14.99. The same day, Windows RT and Microsoft's own Surface RT tablet go on sale.

## Two systems in one

This is the biggest change to the Windows interface since Windows 95. The Start menu and the Start button are gone. In their place is the Start Screen, a full-screen grid of live tiles that show new mail, headlines, weather or calendar entries. The new full-screen apps, which Microsoft called "Metro" until it dropped the name in August over a trademark problem and now calls Windows Store apps, live in this world. Settings, search, sharing and devices sit in the Charms bar, which slides in from the right edge with a swipe or when the mouse goes to a right-hand corner.

The old desktop is still there, but it is now one app among many. On a touch screen the design makes sense: tiles are large, and swipes from the edges are quick. With a mouse on an ordinary laptop it feels strange. You must find hot corners that nothing on screen points to, and every trip to the Start Screen takes you out of the desktop and back. To me it feels like two operating systems glued together.

## What changed under the surface

The deeper changes are good ones. WinRT, the Windows Runtime, is a new programming model for Store apps. Like iOS apps, they run in a sandbox and must declare in a manifest what they want to use, such as the camera, microphone or location. They can only be installed through the Windows Store, which gives Microsoft both a security check and a cut of sales.

Fast startup makes boot times much shorter. When you shut down, Windows logs off the user but saves the kernel session to the hibernation file, so the next start is closer to waking from hibernation than to a cold boot. Secure Boot, which uses UEFI firmware on new PCs, refuses to load bootloaders that are not signed, which blocks a class of rootkits. Linux users and the Free Software Foundation worried that it could lock out other systems. Microsoft's certification rules say that x86 PCs must let users switch it off, but ARM devices running Windows RT must not.

There are many smaller improvements too. The new Task Manager shows CPU, memory, disk and network use per app in clear graphs. Signing in with a Microsoft account (formerly Windows Live ID) syncs settings, browser favourites and the wallpaper across PCs. USB 3.0 support is built in, and File History and Storage Spaces bring simple backup and drive pooling to home users.

## My view

Microsoft has a clear reason for all this: tablets are selling and PCs are not, and it wants one Windows for both. The technology underneath is the best Windows has had. The question is whether hundreds of millions of keyboard-and-mouse users will accept an interface designed for fingers. I think many companies will stay on Windows 7 for a long time, and I expect the next update to give desktop users some of their old habits back.

## Afterwards

Windows 8 adoption was clearly slower than Windows 7: it reached about 2.8% of desktop operating systems by February 2013, about four months after launch, against roughly 8–9% for Windows 7 at the same point. After the promotion ended, Microsoft set retail prices at $119.99 for Windows 8 and $199.99 for Windows 8 Pro. Many enterprise IT departments stayed with Windows 7. Windows 8.1 (October 17, 2013) brought back a Start button, though clicking it opened the Start Screen rather than a menu, and added the option to boot straight to the desktop. Windows 10 (July 29, 2015) restored a Start menu that combined a program list with live tiles, let Store apps run in windows on the desktop, and was offered as a free upgrade to Windows 7 and 8.1 users. It was a quiet admission that the Windows 8 approach had not worked for the keyboard-and-mouse majority.

**Sources:** [Update on Windows 8 pricing (Windows Experience Blog)](https://blogs.windows.com/windowsexperience/2013/01/18/update-on-windows-8-pricing/), [Windows 8 market share up slightly in February to 2.79 percent (Neowin)](https://www.neowin.net/news/windows-8-market-share-up-slightly-in-february-to-279-percent)
