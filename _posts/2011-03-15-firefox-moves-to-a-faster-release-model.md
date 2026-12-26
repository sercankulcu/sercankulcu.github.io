---
title: Firefox Moves to a Faster Release Model
excerpt: "Why Mozilla moved Firefox to rapid releases in 2011, what it meant for security, standards, add-ons and enterprises, and how extended support helped."
date: 2011-03-15
permalink: /posts/2011/03/firefox-moves-to-a-faster-release-model/
tags:
  - software
  - programming
  - computing-history
---

The browser calendar for March is crowded. Google released Chrome 10 last week. Microsoft released Internet Explorer 9 yesterday. Mozilla published the first release candidate of Firefox 4 on March 9, and the final version should follow within days.

Firefox 4 is a big release: a new interface, tabs on top, a much faster JavaScript engine, hardware acceleration and support for more of HTML5. But I find Mozilla's plan for after Firefox 4 more interesting than Firefox 4 itself.

## Four versions in one year

In February, Mozilla published its roadmap for 2011. The first product goal is to ship Firefox 4, 5, 6 and 7 in the same calendar year.

Compare that with the recent past. Firefox 3 came out in June 2008, Firefox 3.5 in June 2009, Firefox 3.6 in January 2010. Firefox 4 was first expected in 2010 and slipped into 2011. That is one significant release a year, sometimes less, and each one carried months of finished work that users could not use yet.

The new plan breaks this pattern. Instead of waiting until a large set of features is ready, Mozilla wants to ship in smaller bundles, more often and at a regular pace. A feature that is not ready can then wait for the next version, a few months later, instead of delaying the whole release.

## Why now: Chrome

The obvious reason is Chrome. Google's browser appeared in September 2008 and is already at version 10. Since last summer, Google has been releasing a new stable version roughly every six weeks, and Chrome updates itself silently in the background. Most Chrome users do not know which version they run and do not need to.

This has changed what people expect from a browser. When one browser adds a feature or a speed improvement every six weeks and another waits a year, the second one looks slow, even when its yearly release is excellent.

## Why it matters beyond competition

A browser is not a normal desktop application. It runs untrusted code from every site the user visits, it implements web standards that change every year, and it is the platform that web developers build on.

Each of these is a reason to ship often:

- **Security:** fixes can reach users in weeks, without waiting for a major version.
- **Standards:** web developers can use new CSS and HTML features sooner, and get feedback on them while the specifications are still being written.
- **Engineering:** small releases are easier to test and easier to roll back. A year of changes released at once is a year of changes that can break at once.

## The costs

Rapid releases are not free, and Firefox has two groups that will feel it most.

The first is add-on developers. Firefox's extension system is one of the main reasons people use it, and many extensions depend on internal browser code. Today an extension author has a year between major versions. With several releases a year, compatibility checks become a constant job, and users may see their favourite add-on disabled after an update.

The second group is companies. A large organisation tests every browser version against its internal web applications before installing it on thousands of machines. A schedule of four versions a year means four rounds of testing, or running an old, unsupported version. Mozilla has not yet said how it will serve these users.

## My view

I think the direction is right. Version numbers stopped meaning much the moment Chrome reached version 10 in two and a half years. What matters is whether the browser is current and secure. The test for Mozilla will be the add-on ecosystem: if updates keep breaking extensions, users may decide that a faster Firefox is not worth a less useful one.

## Afterwards

Mozilla later added Extended Support Releases for organisations that needed a slower, more predictable cadence. Over time, users stopped seeing browser upgrades as major manual events and started expecting the browser to keep itself current.

**Sources:** [Firefox 6 will be released in six seven weeks (Nicholas Nethercote, Mozilla blog)](https://blog.mozilla.org/nnethercote/?p=941), [Mozilla meeting notes, March 2011](https://blog.mozilla.org/meeting-notes/archives/515), [Mozilla Firefox 4 Release Candidate now available (Mozilla blog, March 9, 2011)](https://blog.mozilla.org/blogarchive/blog/2011/03/09/mozilla-firefox-4-release-candidate-for-windows-mac-and-linux-now-available/), [Mozilla to deliver Firefox 4, 5, 6 and 7 this year (The Next Web)](https://thenextweb.com/news/mozilla-to-deliver-firefox-4-5-6-and-7-this-year)
