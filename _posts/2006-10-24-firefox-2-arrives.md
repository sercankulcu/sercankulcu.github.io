---
title: Firefox 2 Arrives
excerpt: "Firefox 2 launched on October 24, 2006 with session restore and spell checking, a week after IE7, and revived browser competition after years of IE6 stagnation."
date: 2006-10-24
permalink: /posts/2006/10/firefox-2-arrives/
tags:
  - software
  - programming
  - computing-history
---

Mozilla released Firefox 2 on October 24, 2006, about two years after Firefox 1.0 (November 9, 2004) and eleven months after Firefox 1.5. It arrives just six days after Microsoft's Internet Explorer 7, so for the first time in years two major browsers have shipped new versions in the same week.

## What is new

Firefox 2 still uses the Gecko rendering engine, in version 1.8.1, so web pages look much the same as in 1.5. The changes are mostly about daily use, and they are aimed at people who keep many tabs open all day:

- **Session restore.** If Firefox or the computer crashes, the browser offers to reopen every window and tab you had. There is also "Undo Close Tab" for the tab you closed by mistake.
- **Spell checking** in text boxes, with the familiar red underline from word processors. For anyone who writes in web forums, blogs or webmail, this is probably the most useful feature in the release.
- **Close buttons on each tab.** Earlier versions had one close button at the end of the tab bar, so you had to select a tab before closing it.
- **Phishing protection.** Firefox checks pages against a list of known fraudulent sites, downloaded regularly from Google by default, and shows a warning before loading one.
- **Search improvements**, including suggestions as you type and the ability to add new search engines that a website offers.
- **JavaScript 1.7**, with new language features such as generators and `let`, which matter to developers more than to ordinary users.

None of these is revolutionary, and some exist in other browsers already. Opera has had session saving for a long time. Together, though, they make Firefox feel more finished.

## Why the timing matters

The background is five years of stagnation. Internet Explorer 6 came out in August 2001, just before Windows XP, and because it was bundled with Windows, it reached most of the market. After that, Microsoft largely stopped improving it. Web developers have lived with its bugs ever since: broken float layouts, the old box model in quirks mode, no proper support for transparent PNG images, and many small differences in CSS and JavaScript. A whole collection of "IE hacks" exists only to work around them.

Firefox 1.0 showed that people would actually download a different browser if it was faster and safer. Firefox's share of the market is still modest, roughly 10 to 15 percent depending on who counts and where, and much higher in parts of Europe. But every one of those users chose to switch, which is not something you can say about IE's share.

Extensions are a big part of that story. Adblock removes ads, Greasemonkey lets users run their own scripts on any page, and Firebug lets developers inspect HTML, CSS and JavaScript inside the running page. For web development, Firefox with Firebug is simply the best environment available today.

## IE7 as an answer

IE7 is the first major Internet Explorer release in five years, and it is clearly a response to Firefox. It adds tabs, an RSS reader, its own phishing filter, a cleaner interface and many CSS fixes, including support for transparent PNGs. It only runs on Windows XP with Service Pack 2 or later, and it does not fix everything: developers will need to test against IE6, IE7 and Firefox for years.

The fact that both browsers added phishing protection in the same month says a lot about where the threats are now. Fake bank login pages have become a bigger everyday danger than many traditional viruses.

## My view

As a user, I welcome Firefox 2 because session restore and spell checking solve problems I actually have. As a developer, I welcome IE7 even more, because it means Microsoft is working on its browser again. Competition is what improved the web in the late 1990s, and after a long pause it seems to be back. I hope both teams keep their release cycles shorter than five years.

## Afterwards

In September 2008, Google launched Chrome with a multi-process architecture, the fast V8 JavaScript engine and silent automatic updates, which sped up the browser release cycle again. Firefox's XUL/XPCOM extension system was later replaced by WebExtensions, and the in-page debugging that Firebug made popular became a standard set of developer tools built into every major browser.

**Sources:** [Firefox 2.0 Release Notes (Mozilla)](http://website-archive.mozilla.org/www.mozilla.org/firefox_releasenotes/en-US/firefox/2.0/releasenotes/)
