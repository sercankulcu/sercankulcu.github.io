---
title: 'The Web Is Moving Into Our Pockets'
excerpt: "In April 2009 the iPhone and Android make the real web usable on phones. What that means for web design, mobile-native features and always-on connectivity."
date: 2009-04-05
permalink: /posts/2009/04/the-web-is-moving-into-our-pockets/
tags:
  - mobile
  - web
  - technology
---

Browsing the web on a phone used to mean visiting a stripped-down WAP page: minimal text, no images, a navigation designed around a numeric keypad. Until recently that was the mobile web, a simplified shadow of the real internet, tolerated rather than enjoyed.

That picture is changing quickly.

## What changed

The iPhone launched in June 2007 with Mobile Safari, the first phone browser that could render ordinary web pages well instead of asking for WAP versions. Apple's pitch was that you would see the same pages as on a computer, not a cut-down copy, and pinch-to-zoom made a desktop-formatted page usable on a small screen for the first time.

The iPhone 3G (July 2008) added faster 3G data, and the App Store opened the same month. Android 1.0 arrived in October 2008 on the T-Mobile G1, bringing a second platform with a full WebKit browser. Palm has shown its webOS phone, the Pre, and says it will ship this year. Even ordinary feature phones are getting better: Opera Mini, which compresses pages on Opera's servers before sending them to the phone, makes real sites readable on cheap handsets. Competition is now pushing mobile browsers forward faster than they have ever moved.

The networks are catching up too. 3G in good coverage delivers roughly 1–2 Mbps. That is slow by desktop standards, but enough to load a news article or a map in a few seconds. For the first time, device and network together make a usable web experience normal rather than exceptional.

## What this forces web developers to rethink

A visitor to a website is no longer necessarily sitting at a desk with a large monitor, a mouse and broadband. They may be on a bus, glancing at a phone, looking for one piece of information, on a slow connection, trying to hit small links with a thumb.

A design that works well at 1280 × 1024 can be frustrating on a 320 × 480 screen at 3G speeds. Heavy background images, small tap targets, multi-column layouts that need horizontal scrolling, and Flash content that does not run at all on the iPhone were easy to ignore while mobile traffic was negligible. They are harder to ignore now.

One response is a separate mobile site, such as m.facebook.com or m.twitter.com, built for small screens and maintained independently. It works, but it doubles the maintenance. Apple's viewport meta tag helps a little by telling Mobile Safari how wide a page expects to be. The W3C published its Mobile Web Best Practices as a recommendation last July, which is a sign that the topic has moved from niche to mainstream.

I suspect the more durable solution will be one site whose layout adapts to the screen it finds itself on: flexible grids, images that scale, and CSS that changes the layout based on screen width. CSS media queries, still a draft standard, already work in Safari and point in that direction. The tooling is early, and most of us do not yet know how to design this way, but maintaining two copies of every site does not look like a long-term answer.

## What mobile-native means

Phones can do things desktops cannot. Location is the obvious one. A phone knows roughly where you are, so a restaurant search can show places nearby without asking for a city or postal code. A photo can be taken and uploaded at once, with no cable and no computer in between. These features do not replace the desktop web; they make some applications genuinely better on a phone than on a computer.

The social change is less comfortable to name but worth noticing. When the internet lives in your pocket and is always available, being offline becomes something you choose rather than something that simply happens. Email, news and messages can follow you everywhere. My own view is that this will be mostly good for access to information and mixed for attention. Whether constant availability will start to feel like a burden is a fair question, and in April 2009 none of us has enough experience to answer it.
