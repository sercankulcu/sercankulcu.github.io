---
title: Google Chromecast Is Released
excerpt: "How the $35 Chromecast of July 2013 worked, from DIAL discovery to the Cast protocol, and how it shaped streaming sticks and smart TVs."
date: 2013-07-24
permalink: /posts/2013/07/google-chromecast-is-released/
tags:
  - software
  - programming
  - computing-history
---

Google announced the Chromecast today, July 24, 2013, and put it on sale at once for $35. Buyers also get three months of Netflix free, which covers about two thirds of the price for anyone who would pay for Netflix anyway. For a Google hardware launch, the price is the real surprise.

## A small stick with no remote

The Chromecast is a 72 mm dongle that plugs into a TV's HDMI port. It takes power over USB, either from a port on the TV or from the wall adapter in the box. There is no remote control and no menu of apps on the screen. Google says it runs a simplified version of Chrome OS. Your phone, tablet or laptop is the remote, and the TV is just a screen.

At launch it works with Netflix and YouTube on Android and iOS, and with Google Play Movies and Google Play Music on Android. A Chrome extension for Windows, Mac and Chrome OS can also send a browser tab to the TV. Google released a preview of its Cast SDK today, so other developers can start adding the button to their apps.

## How it works

The clever part is that the phone does not stream the video. When you press the Cast button in an app, the phone finds the Chromecast on the home Wi-Fi network. At launch this uses DIAL, a discovery-and-launch protocol developed by Netflix and YouTube. The phone then tells the Chromecast which receiver app to open and which video to play. From that point the Chromecast downloads the stream straight from the internet, and the phone only sends small commands such as play, pause and seek.

This design has real advantages. The phone's battery is not drained by sending video, you can leave the room or take a call without stopping playback, and the quality does not depend on the phone's Wi-Fi link. Tab casting from Chrome is the exception: there the laptop encodes the page and sends it to the TV, so quality depends on the laptop and the network.

## Compared with what came before

Google has tried the living room twice before. Google TV, launched in 2010, put a full interface and a keyboard remote on the TV and never became popular. The Nexus Q, a $299 sphere shown at I/O 2012, was shelved before it went on sale. The Chromecast does the opposite of both: almost no interface and a very low price.

Its competitors are different too. Roku's boxes and its streaming stick have their own remotes and app menus. Apple TV at $99 is the closest idea, because AirPlay also lets a phone send video to the TV, but it only works with Apple devices. The Chromecast works with both Android and iOS.

My view: the Chromecast is limited today, with only a handful of apps. But the idea is right. People already have a powerful computer with a good screen in their hand, and they search and choose much more easily on it than with a remote. If developers adopt the SDK, $35 is cheap enough that many people will buy one without thinking much about it.

## Afterwards

The first stock sold out within hours. Google published the full Cast SDK in February 2014, and within a year hundreds of apps supported Cast. Device discovery later moved from DIAL to mDNS. Amazon's Fire TV launched in April 2014, and the Fire TV Stick followed in November. In September 2015 Google said it had sold 20 million Chromecasts. The Cast model also spread into TVs: by 2016, Android TV sets and Vizio's SmartCast TVs had Chromecast built in, so a TV could receive Cast commands without a dongle.

**Sources:** [From TVs to tablets: Everything you love, across all your screens (Google)](https://blog.google/products-and-platforms/products/chromecast/from-tvs-to-tablets-everything-you-love/), [How Successful Is The Chromecast? Google Has Sold 20 Million (TechCrunch)](https://techcrunch.com/2015/09/29/how-successful-is-the-chromecast-google-has-sold-20-million-chromecasts/), [Amazon Starts Shipping The Fire TV Stick (TechCrunch)](https://techcrunch.com/2014/11/19/amazon-starts-shipping-the-fire-tv-stick-its-fastest-selling-hardware-yet)
