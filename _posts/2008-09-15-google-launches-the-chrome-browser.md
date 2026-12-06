---
title: Google Launches the Chrome Browser
excerpt: "Chrome's 2008 launch treated the browser as an application runtime: V8 speed, per-tab process isolation, a sparse interface and the pressure on rivals."
date: 2008-09-15
permalink: /posts/2008/09/google-launches-the-chrome-browser/
tags:
  - software
  - programming
  - computing-history
---

Two weeks ago Google released a web browser of its own. The news came out a day early: Google had prepared a 38-page comic book by Scott McCloud to explain the project, copies were mailed out before the official date, and on September 1, 2008 Google confirmed the plan on its blog. The beta of Google Chrome appeared on September 2 for Windows XP and Vista, in more than 100 countries. Mac and Linux versions are promised but not ready.

The market Chrome enters looks crowded. Internet Explorer still has most users because it comes with Windows, Firefox 3 shipped in June and is the favourite of many power users, and Safari matters on the Mac. Chrome's argument is that the browser is no longer only a document viewer. It is becoming the place where applications run, and it should be built like one.

## Speed: V8

Chrome uses WebKit, the open-source engine behind Safari, for drawing pages. The JavaScript engine, called V8, is new and was written for Chrome by a team in Denmark led by Lars Bak, who previously worked on virtual machines for Smalltalk and Java. V8 compiles JavaScript directly to machine code instead of interpreting it, and it uses techniques from those earlier virtual machines to make property access and memory management fast.

This matters because the web has changed. Gmail, Google Maps and online office tools run large amounts of JavaScript, and when the engine is slow the application feels slow. On the benchmarks published so far, V8 is clearly faster than the engines in Internet Explorer 7, Firefox 3 and Safari 3. Mozilla and Apple are both working on faster engines of their own, so the gap may not last, but Chrome has turned JavaScript speed into a public competition.

## Stability and security: one process per tab

The biggest architectural change is less visible. Most browsers run every tab inside one process, so a single bad page or plug-in can freeze or crash everything. Chrome runs each tab in a separate process, and the processes that draw web pages run inside a sandbox with very limited rights, so even a successful attack on the rendering engine has a harder time reaching the rest of the system. Chrome even includes its own task manager that shows how much memory and CPU each tab and plug-in is using.

The cost is memory. Several processes use more RAM than one, and on a machine with many tabs open, Chrome can look heavy in the Windows Task Manager. Google's bet is that stability is worth it, and that memory is cheap enough now.

## A browser that gets out of the way

The interface is almost bare. Tabs sit at the very top of the window, above the address bar. The address bar and search box are merged into one field, which Google calls the omnibox. There is no menu bar and no status bar unless a page is loading. A new tab shows thumbnails of the sites you visit most. The Incognito mode opens a window that keeps no history or cookies after it is closed.

The launch was not without problems. The first version of the end-user licence agreement contained wording that seemed to give Google rights over content users submitted through the browser. After complaints, Google said the text had been copied from other Google services by mistake, and changed it within days. Security researchers also found early bugs, which is normal for a beta but a reminder that this is still a beta.

All of the source code is available under a BSD licence as the Chromium project, so other developers can study and reuse the multi-process design.

## My view

Chrome is fast, but speed alone would not be enough. The one-process-per-tab design is the part I find most important, because it applies an old operating systems idea, isolation between processes, to a program that has become as important as the operating system itself. For Google the motive is clear: a faster web means more use of Google's web services. For users, even those who never switch, the result should be better browsers, because Microsoft, Mozilla and Apple now have to compete on speed and stability again.

**Sources:** [A fresh take on the browser (Google Official Blog)](https://googleblog.blogspot.com/2008/09/fresh-take-on-browser.html), [Google Chrome, Chromium, and V8 launch today (Google Code Blog)](https://developers.googleblog.com/2008/09/google-chrome-chromium-and-v8-launch.html)
