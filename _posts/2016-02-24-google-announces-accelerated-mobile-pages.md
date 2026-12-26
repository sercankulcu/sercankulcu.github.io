---
title: Google Announces Accelerated Mobile Pages
excerpt: "Google's AMP: the mobile speed problem it targeted, how the AMP Cache worked, the publisher controversy, and why AMP faded after Core Web Vitals."
date: 2016-02-24
permalink: /posts/2016/02/google-announces-accelerated-mobile-pages/
tags:
  - hardware
  - software
  - computing-history
---

Starting today, Google Search on phones shows Accelerated Mobile Pages (AMP) in its results. The AMP project itself was announced on October 7, 2015; today is the day it reaches ordinary users. Search for a news topic on a phone and the "Top Stories" section now shows a row of AMP articles that open almost instantly, and you can swipe from one story to the next.

## The problem

The mobile web is slow, and news sites are among the worst. A typical article page loads a large amount of JavaScript, several advertising networks, tracking scripts and web fonts before the text becomes readable. Google's own announcement says people tend to give up on a page after about three seconds of waiting. Meanwhile closed platforms offer a faster path: Facebook announced Instant Articles in May 2015, and Apple announced Apple News in June 2015. Both show publishers' articles inside an app, fast, but on the platform's terms. AMP is Google's answer, and its argument is that the open web can be just as fast.

## How AMP works

AMP is not a new technology so much as a set of strict rules. An AMP page is written in AMP HTML, a restricted subset of HTML:

- No custom JavaScript at all. Interactive features come from a library of AMP components such as `amp-img`, `amp-video`, `amp-ad` and `amp-analytics`.
- Every image, iframe and ad must declare its size in advance, so the layout does not jump around while things load.
- All external resources load asynchronously, so no script can block the text from appearing.

The AMP JS library manages loading and decides what to fetch first. A validator checks whether a page follows the rules. The specification and code are open source on GitHub, and the launch partners included publishers such as the BBC, The Guardian, The Washington Post and BuzzFeed, along with platforms like Twitter, Pinterest and WordPress.com.

## The cache

Much of the speed does not come from the format itself but from what Google can do with a page it knows is valid. Google stores AMP pages in its own cache and serves them from Google's servers. Because AMP pages cannot run arbitrary scripts, Google can safely start loading them in the background while the search results are still on screen. When the user taps, the page is often already there. AMP results carry a small lightning-bolt label so users learn to recognise them. According to Google, AMP pages load on average four times faster and use ten times less data than comparable non-AMP pages.

## The trade-offs

The technical idea is sound. Fixed sizes, no blocking scripts and a budget for resources are good practice for any page, AMP or not. What makes me uneasy is the arrangement around it.

First, the reader of an AMP article from search is reading it from a Google address, not the publisher's own site. That affects branding, analytics and simple things like sharing the link. Second, publishers now have a strong reason to maintain two versions of every article, the normal one and the AMP one, because the fast carousel at the top of search is where the traffic is. Third, Google writes most of the code, runs the main cache and controls the search page that rewards the format. An "open" project in which one company holds all three positions is open in a limited sense.

My view is that AMP will make many news pages faster in the short term, and that is a real improvement for people on slow phones and expensive data plans. But the better outcome would be ordinary pages that are fast without a special format, and I hope AMP pushes publishers towards that rather than replacing it.

## Afterwards

A Google study published in September 2016 found that mobile sites took about 19 seconds on average to load over 3G. As adoption grew, so did criticism of the google.com/amp/ addresses, of the effect on publishers' analytics and direct traffic, and of the link between AMP and Top Stories, which critics saw as Google using its search position to set web publishing standards. In October 2019, AMP moved under the governance of the OpenJS Foundation, though Google remained the main contributor. With Core Web Vitals (2020–2021), Google began measuring page experience directly, through Largest Contentful Paint, First Input Delay and Cumulative Layout Shift, and in June 2021 it opened Top Stories to any page that met its news content policies, AMP or not. Without the search advantage, many publishers stopped maintaining separate AMP versions, and AMP adoption declined. Its main lesson, that strict resource budgets can make pages much faster, stayed in later web performance work.

**Sources:** [AMPing up in mobile Search (Google)](https://blog.google/products-and-platforms/products/search/amping-up-in-mobile-search/), [The benefits of AMP (Google)](https://blog.google/products-and-platforms/products/news/benefits-amp/), [OpenJS Foundation welcomes AMP project](https://openjsf.org/blog/openjs-foundation-welcomes-amp-project-to-help-improve-user-experience-on-the-web), [Google top stories carousel now showing non-AMP listings (Search Engine Land)](https://searchengineland.com/google-top-stories-carousel-now-showing-non-amp-listings-349826)
