---
title: Windows 8 Is Shown to Developers
excerpt: "At BUILD 2011 Microsoft showed Windows 8 with the tile-based Metro interface, the WinRT app platform and a Windows Store, and gave attendees a tablet."
date: 2011-09-15
permalink: /posts/2011/09/windows-8-is-shown-to-developers/
tags:
  - software
  - programming
  - computing-history
---

Microsoft is in the middle of its BUILD conference in Anaheim, California (September 13–16, 2011), and this week it finally explained Windows 8 to developers. Every one of the roughly 5,000 attendees received a Samsung tablet with a Windows 8 Developer Preview build installed, and the same preview was made available for anyone to download on the first evening. Steven Sinofsky, president of the Windows division, led the keynote.

## Three months of worry

The background matters. Microsoft first showed the new interface on June 1 at the D9 conference, and said that the new touch apps would be written with HTML5 and JavaScript. It said nothing about .NET, Silverlight or WPF. For thousands of Windows developers whose careers are built on C# and XAML, that silence was alarming, and Microsoft refused to say more until BUILD. So the main question this week was not "what does Windows 8 look like?" but "do my skills still count?"

The answer is mostly yes, and that is the most important news from the conference.

## Metro

The visible change is the Metro interface. The Start menu, which has been in Windows since Windows 95, is replaced by a full-screen Start screen made of tiles, designed for fingers first. The tiles are live: they show new mail, the weather, news headlines or photos without opening the app. Metro apps run full screen, with no window frames, and two can share the screen side by side.

The traditional desktop is still there, one tile away, and it runs ordinary Windows programs as before. Windows 8 is therefore two systems in one: a tablet interface on top and Windows 7 underneath.

## WinRT, the new platform

Under Metro is the Windows Runtime, WinRT. It is a new set of APIs, built on COM rather than on the old Win32 interface, and Microsoft has made it available from several languages: C++, C# and Visual Basic with XAML for the interface, or JavaScript with HTML and CSS. The same API appears natural in each language. This is how Microsoft answered the June panic: web developers get a way in, and .NET developers keep their language and most of their knowledge.

WinRT apps are sandboxed. Each app declares in a manifest what it needs, such as the camera, microphone, location or the user's documents, and Windows blocks everything else. When an app is off screen, Windows can suspend it to save battery and resume it instantly. Metro apps will be sold only through a new Windows Store. Anyone who has developed for iOS will recognise all of this. It is the phone model brought to the PC.

Microsoft also confirmed that Windows 8 will run on ARM processors, the chips used in phones and most tablets, as well as on Intel and AMD. Metro apps written for WinRT should run on both.

## My view

Technically, WinRT looks like the cleanest new Windows API in many years, and the sandbox and store should make Windows safer for ordinary users. Sinofsky's team has also been unusually open about the engineering on the "Building Windows 8" blog, with detailed posts on memory use, boot time and ARM support.

What worries me is the split personality. A tablet user may like the tiles, but someone at a desk with a mouse and two monitors now meets a full-screen Start screen built for touch, and a desktop whose Start button now leads back to those tiles. Microsoft is betting that tablets are the future and that desktop users will adapt. The first half of that bet is reasonable. I am much less sure about the second.

## Afterwards

In December 2011, Microsoft detailed the terms of the Windows Store revenue-share model. The Consumer Preview (Beta) followed in February 2012, about five and a half months after the developer preview build, a compressed schedule compared to the three-year Vista cycle. Windows 8 as shown in September 2011 was structurally close to what shipped at RTM on August 1, 2012.

**Sources:** [Microsoft Reimagines Windows, Presents Windows 8 Developer Preview (Microsoft News Center)](https://news.microsoft.com/source/2011/09/13/microsoft-reimagines-windows-presents-windows-8-developer-preview/), [5,000 Microsoft developers get Samsung preview tablets (Computerworld)](https://www.computerworld.com/article/1420084/5-000-microsoft-developers-get-samsung-preview-tablets.html), [Microsoft Windows 8 demos spur developer worry (CIO Australia)](https://web.archive.org/web/20191016042617/https://www.cio.com.au/article/print/389251/microsoft_windows_8_demos_spur_developer_worry/)
