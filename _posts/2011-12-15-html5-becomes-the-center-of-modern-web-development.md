---
title: HTML5 Becomes the Center of Modern Web Development
excerpt: "How HTML5 became the web's center by late 2011: the Flash and codec debates, canvas, Web Workers, WebSockets, Web Storage and semantic markup."
date: 2011-12-15
permalink: /posts/2011/12/html5-becomes-the-center-of-modern-web-development/
tags:
  - software
  - programming
  - computing-history
---

By December 2011, "HTML5" has become two things at once: a technical specification and a marketing word for anything modern on the web. The W3C published the first public working draft in January 2008 and has set 2014 as the target for the final Recommendation. Browser makers are not waiting. They ship features one at a time, and developers use them as soon as enough visitors have a browser that supports them.

## Flash, video and codecs

The push came from outside the standards bodies. In April 2010 Steve Jobs published his open letter "Thoughts on Flash", explaining why the iPhone and iPad would not run Adobe Flash and pointing to HTML5 as the open alternative for video and interactive content. Flash had dominated rich web content since the late 1990s, and most video sites, YouTube and Vimeo included, still play video through a Flash player.

HTML5 offers the `<video>` and `<audio>` elements, so the browser itself can play media without a plugin. The problem is the codec. Apple and Microsoft back H.264, which is widely supported in hardware but needs patent licences through MPEG LA. Mozilla and Opera refuse to ship it and support royalty-free formats, first Ogg Theora and now WebM, the format Google built from the VP8 codec it got when it bought On2 Technologies and open-sourced in May 2010. In January 2011 Google even said Chrome would drop H.264 support. YouTube started an HTML5 video experiment in January 2010, but because no single format plays everywhere, most sites still keep a Flash fallback.

## What the new APIs give developers

The `<canvas>` element, introduced by Apple in 2004 for Dashboard widgets and the Safari browser, lets JavaScript draw pixels directly, which opens the door to games, charts and image editors without a plugin. Web Workers run JavaScript in background threads so that heavy calculations do not freeze the page. WebSockets keep a two-way connection open between browser and server, which suits chat, live dashboards and multiplayer games far better than repeated polling. The Geolocation API gives a page the device's position if the user allows it.

For storage, localStorage and sessionStorage hold key-value data on the client, well beyond the 4 KB of a cookie, and together with the Application Cache they make offline web applications possible. The new semantic elements, such as `<article>`, `<section>`, `<nav>`, `<header>`, `<footer>` and `<aside>`, describe the structure of a page in a way that a pile of `<div>` elements cannot, which helps screen readers and search engines.

## A standard without an end date

One confusing fact for anyone following HTML5 in 2011 is that two organisations now describe the same language in different ways. The WHATWG, the group of browser makers that started the work in 2004, decided in January 2011 to stop using a version number. Its editor, Ian Hickson, announced that the specification would simply be called "HTML" and treated as a living standard: a document that is updated whenever browsers agree on a change, with no final snapshot. The W3C took the opposite approach. In February 2011 it extended the charter of its HTML Working Group with fixed milestones: a Last Call for comments in May 2011 and a final Recommendation in 2014. The Last Call duly opened on May 25, 2011.

For working developers, this split matters less than it sounds. Nobody waits until 2014 to use `<canvas>` or localStorage. The question that decides whether a feature can be used is not its status in a document but whether the browsers that visitors actually run support it. In that sense the living standard describes the real process more honestly: HTML5 is arriving feature by feature, browser release by browser release, and the formal stamp will come years after the code is in production.

## Adobe's retreat from mobile Flash

The most important event for HTML5 this year came from Adobe itself. On November 9, 2011, Adobe announced that it would stop developing Flash Player for mobile browsers after version 11.1 for Android and the BlackBerry PlayBook, keeping only critical bug and security fixes. The company said that HTML5 was now the best solution for content in mobile browsers, and that it would help Flash developers package their work as native apps with Adobe AIR instead. Flash for desktop browsers continues.

This decision ends the argument that Jobs's letter started. Without a mobile Flash plugin, anyone who wants video or interactive content to work on phones and tablets has two choices: build it in HTML5 or build a native app. Desktop Flash will survive for some time, but the platform that is growing fastest no longer has a place for it.

## Fragmentation and fallbacks

The hard part is the installed base. Internet Explorer 9, released in March 2011, is Microsoft's first browser with serious HTML5 support: video, canvas, inline SVG and much better standards compliance. But IE9 does not run on Windows XP, which is still on a very large share of the world's PCs, and IE8 supports almost none of the new APIs. Current versions of Chrome and Firefox are far ahead, yet each has its own gaps.

Developers deal with this through feature detection rather than browser detection. Modernizr, first released in 2009, tests whether a particular API exists in the visitor's browser, and the page then loads a polyfill if it does not: HTML5Shiv so that old Internet Explorer recognises the new elements, ExplorerCanvas for canvas, Respond.js for CSS3 media queries. jQuery, whose version 1.7 came out in November 2011, smooths over many smaller differences. The result is progressive enhancement: use the new feature where it exists and fall back politely where it does not.

My own reading is that HTML5 has already won the argument but not yet the installed base. As long as IE8 stays on office desktops, production sites will need fallbacks for another two or three years. The direction, though, is no longer in doubt.

## Afterwards

HTML5 became a W3C Recommendation on October 28, 2014. Internet Explorer 10 (2012) added Web Workers, the `<main>` element joined the other semantic elements in the specification, and the Application Cache API was later deprecated and replaced by Service Workers.

**Sources:** [HTML5: A vocabulary and associated APIs for HTML and XHTML (W3C Recommendation)](https://www.w3.org/TR/2014/REC-html5-20141028/), [W3C Confirms May 2011 for HTML5 Last Call, Targets 2014 for HTML5 Standard](https://www.w3.org/press-releases/2011/htmlwg/), [HTML is the new HTML5 (WHATWG Blog)](https://blog.whatwg.org/html-is-the-new-html5), [Adobe Discontinues Development of Flash Player on Mobile Devices (MacRumors)](https://www.macrumors.com/2011/11/09/adobe-discontinues-development-on-mobile-flash/)
