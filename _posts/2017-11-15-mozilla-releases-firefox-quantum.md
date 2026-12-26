---
title: Mozilla Releases Firefox Quantum
excerpt: "Firefox 57 Quantum in November 2017: the Rust-based Stylo engine, lower memory use, the end of legacy extensions, and why Chrome kept its lead."
date: 2017-11-15
permalink: /posts/2017/11/mozilla-releases-firefox-quantum/
tags:
  - software
  - programming
  - computing-history
---

Mozilla released Firefox 57 yesterday, November 14, 2017, under the name Firefox Quantum, and called it by far the biggest update since Firefox 1.0 in 2004. For once the claim is not only marketing. Parts of the browser's engine have been replaced with new code, the interface has been redesigned, and a whole generation of add-ons has been switched off.

## A CSS engine in Rust

The headline change is Stylo, a new CSS engine. Every time a page loads or changes, the browser has to work out which style rules apply to every element. On a complex page that is a lot of work, and the old Gecko engine did it on one CPU core. Gecko was designed in the late 1990s, when desktop computers had one core.

Stylo spreads that work across all available cores. It comes from Servo, an experimental browser engine Mozilla has been building for several years, and it is written in Rust, the programming language developed at Mozilla. Rust's main promise is memory safety without a garbage collector: the compiler rejects many of the bugs, such as data races and use-after-free errors, that make parallel C++ code dangerous. Stylo is one of the largest pieces of Rust code shipped to ordinary users so far, and Mozilla presents it as proof that the language works in a real product.

Quantum also builds on earlier work. Since Firefox 54, the browser has used several content processes instead of one, so a heavy tab is less likely to freeze the whole browser. Version 57 also gives priority to the tab you are looking at, so background tabs do not slow it down.

Mozilla's numbers are strong. It says Firefox 57 is about twice as fast as Firefox was six months ago on the Speedometer benchmark and uses about 30% less memory than Chrome. Early reviews agree that it feels much faster than earlier versions; whether it beats Chrome depends on the test.

## A new look

The interface, called Photon, is cleaner and flatter, with square tabs and a new library menu. Pocket, the read-later service Mozilla bought this year, is built in. Mozilla also changed the default search engine in the United States and some other countries from Yahoo to Google, ending the Yahoo deal it signed in 2014.

## The price: old extensions

The most painful change is for add-ons. Firefox 57 no longer runs legacy XUL and XPCOM extensions. These had deep access to Firefox's internals, which made Firefox the browser for people who wanted to change everything, but it also meant Mozilla could not change the internals without breaking them. Extensions now have to use the WebExtensions API, which is close to the model Chrome uses.

Many popular add-ons, including Tab Groups and a long list of interface tweaks, have stopped working. Some long-time users are angry, and some will leave. Mozilla has promised to extend WebExtensions over the coming releases to cover more of what the old add-ons did.

## Can speed win users back?

The context is not encouraging. Firefox reached roughly 32% of the desktop market around 2010. Today Chrome has roughly 60%, Firefox roughly 12%, and Internet Explorer and Edge together roughly 14%. Chrome's growth came from speed, but also from distribution: Google promotes it on its search page and YouTube, and it is the default browser on Android.

Quantum is Mozilla's attempt to win on performance rather than features. I think it is the right technical decision, and dropping the old extensions was overdue, however painful. But I doubt that speed alone can move many Chrome users. Most people do not change browsers unless something pushes them, and "now as fast as Chrome" is a hard reason to switch.

## Afterwards

Mozilla reported a download surge after Quantum's release, but a lasting market-share recovery did not follow. Chrome's distribution advantages through Google's properties (default placement on Android and download prompts on Google.com) and an installed base of users who rarely switched limited how much the performance gains could change.

**Sources:** [Firefox 57.0 Release Notes (Mozilla)](https://www.firefox.com/en-US/firefox/57.0/releasenotes/), [Introducing the New Firefox: Firefox Quantum (Mozilla)](https://blog.mozilla.org/blog/2017/11/14/introducing-firefox-quantum/), [Mozilla's Firefox Quantum aims at Chrome (Fortune)](https://fortune.com/2017/11/14/mozilla-firefox-quantum-chrome/)
