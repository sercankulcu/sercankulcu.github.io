---
title: Google Introduces Instant Search
excerpt: "Google Instant Search updated results as you typed. See the AJAX and Caffeine index behind it, why it multiplied queries, and why Google removed it in 2017."
date: 2010-09-15
permalink: /posts/2010/09/google-introduces-instant-search/
tags:
  - technology
  - computing-history
  - history
---

Google launched Instant Search on September 8, 2010, announced by Marissa Mayer (VP of Search Products and User Experience) at a San Francisco press event. The feature updated search results dynamically as users typed each character, with results appearing typically after 2–3 characters without requiring the user to press Enter or click Search. The visual effect was a continuously changing results page driven by AJAX (XMLHttpRequest calls returning JSON/HTML partial updates) — the same technique that had enabled Gmail's interface in 2004, but applied to search at much greater scale.

The infrastructure challenge was significant: Instant Search multiplied the number of queries Google's servers received per search session (each keystroke generated a query instead of only the submitted search). Google had launched the Caffeine search index in June 2010, a complete rewrite of its indexing infrastructure for lower latency and faster freshness that was a prerequisite for Instant Search's speed requirements. Query completion (predicting that “wea” in Seattle should resolve to “weather Seattle” results) combined Google Suggest's statistical completion model (launched on google.com in August 2008) with geographic location signals, session context, and abuse filtering to prevent offensive or sensitive completions from appearing during typing. Google estimated Instant Search saved users 2–5 seconds per search, and that the average session ended sooner because users found results while refining their query rather than submitting and reading a full results page.

Instant Search launched in English on google.com initially. Google did not enable Instant Search on mobile at launch (where each character generating a full query would consume data and battery) and for users on slow connections. The feature was available for signed-in users.

## Afterwards

In the months after launch, Instant Search expanded to more languages and was extended to signed-out users. Google quietly removed Instant Search in 2017, with product management noting that most searches happened on mobile (where it was already disabled) and that the feature's value had diminished as mobile became dominant. The Caffeine indexing infrastructure built to support Instant Search continued as Google's production index, enabling near-real-time indexing of new web content that Instant Search had required.

**Sources:** [Search: now faster than the speed of type](https://googleblog.blogspot.com/2010/09/search-now-faster-than-speed-of-type.html), [Google drops Instant Search to unify mobile and desktop queries](https://www.engadget.com/2017/07/26/google-drops-instant-search-unify-mobile-and-desktop/), [4 Years Later, Google Suggest Finally Goes Primetime](https://techcrunch.com/2008/08/25/4-years-later-google-suggest-graduates-to-googlecom/)
