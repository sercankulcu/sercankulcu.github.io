---
title: Mozilla Releases Firefox 3
excerpt: "Firefox 3 in June 2008: the Gecko 1.9 engine, the Awesome Bar, memory-leak fixes and the Download Day record, plus the Chrome and V8 race that followed."
date: 2008-06-17
permalink: /posts/2008/06/mozilla-releases-firefox-3/
tags:
  - software
  - programming
  - computing-history
---

Mozilla released Firefox 3 today, June 17, 2008, for Windows, Mac OS X and Linux. The release comes with a community campaign called Download Day: Mozilla wants to set a Guinness World Record for the most software downloads in 24 hours, and the servers have been busy since the files went live. Firefox 2 shipped in October 2006, and Mozilla describes the new version as the result of about three years of work and more than 15,000 changes.

## A new engine underneath

Firefox 3 is built on Gecko 1.9, a major rework of the rendering engine. The graphics layer now uses the Cairo library, text and page layout were rebuilt, and Firefox 3 passes the Acid2 standards test, which Firefox 2 did not. On the Mac and Linux the browser now uses native widgets, so it looks less like a Windows program on every platform. Mozilla claims Firefox 3 is two to three times faster than Firefox 2 overall.

Memory use was the main complaint about Firefox 2. Many users kept the browser open all day with dozens of tabs, and its memory use kept growing until a restart. A large part of the Gecko 1.9 work went into this problem: Mozilla added a cycle collector to reclaim groups of objects that refer to each other, fixed hundreds of leaks, and changed how memory is allocated so that it fragments less. Mozilla's own tests show Firefox 3 using less memory than Firefox 2 and Internet Explorer 7 in long sessions. I will believe it after a few weeks of daily use, but early reports are positive.

## The features people will notice

The most visible change is the address bar, which Mozilla calls the smart location bar and almost everyone already calls the Awesome Bar. When you type, it searches page titles, addresses, bookmarks and tags at the same time, and ranks the results by "frecency", a mix of how often and how recently you visited a page. After a few days it starts to feel as if the browser knows where you want to go.

Behind it is Places, a new system that stores history and bookmarks in an SQLite database instead of an HTML file for bookmarks and the old Mork format for history. This is what makes fast searching of the titles and addresses in your history possible, and it gives add-on developers a real database to work with. Bookmarking a page now takes one click on a star, and you can add tags.

Other changes are smaller but useful:

- **Security:** warnings about known malware sites as well as phishing sites, and one-click site identity information, with a clearer display for sites using Extended Validation certificates.
- **Full-page zoom:** the whole layout scales, not only the text.
- **Downloads:** a reworked download manager that can resume interrupted downloads.
- **Add-ons:** an Add-ons Manager that can search and install extensions from inside the browser, with more than 5,000 add-ons available.

## My view

Firefox 3 feels like the release where Mozilla stopped catching up and started setting the pace. The Awesome Bar is a genuinely new idea in a part of the browser that had not changed in years, and the memory work fixes the most common reason people gave for leaving. Internet Explorer 7 is still the browser most people use because it comes with Windows, but for anyone who chooses a browser, Firefox 3 is now an easy recommendation. The one area to watch is JavaScript speed, as web applications like Gmail and Google Maps keep getting heavier.

## Afterwards

Download Day was certified as a Guinness World Record with 8,002,530 downloads in 24 hours. Google announced Chrome on September 1, 2008, and released it on September 2; its V8 JavaScript engine was much faster than Firefox's SpiderMonkey on benchmarks such as SunSpider. Firefox 3.5, released in June 2009, added the TraceMonkey just-in-time compiler and closed much of the gap, but the JavaScript engine race between V8 and SpiderMonkey and its successors such as JägerMonkey became a defining feature of browser competition through 2012.

**Sources:** [Mozilla Releases Firefox 3 and Redefines the Web Experience](https://blog.mozilla.org/press/2008/06/mozilla-releases-firefox-3-and-redefines-the-web-experience/)
