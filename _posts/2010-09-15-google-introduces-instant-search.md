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

For a week now, the Google results page has been moving under my fingers. Google launched Instant Search on September 8, 2010, at a press event in San Francisco led by Marissa Mayer, Google's vice president of search products and user experience. Results now update as you type, without pressing Enter.

## What actually happens

As you type, Google guesses the rest of your query and shows the guess in light gray text in the search box. The results below are for that guess, not for the letters you have typed so far. Type "wea" and you may already be looking at a weather forecast for your city. Keep typing and the guess, and the page, change again.

The prediction itself is not new. Google Suggest, the drop-down list of completions, arrived on the google.com home page in August 2008. What is new is that Google fetches and draws a full results page for the top suggestion, again and again, while you type. In the browser this is the same AJAX technique that made Gmail feel fast in 2004: small background requests that replace parts of the page instead of loading a new one. According to Technology Review, Google had to write separate JavaScript for each of the four main browsers, Internet Explorer, Firefox, Safari and Chrome.

The launch is on desktop only, first for users in the US and a few other countries. Google says mobile will come later this year, which makes sense: on a phone, a new result page per letter would cost data and battery.

## The cost on the server side

A normal search is one query. An instant search can be five or ten, one for every pause in typing. Google says it handles this mostly with caching, since the most likely completions of the first few letters are very predictable. Its back end now also keeps track of what it has already sent to each user, so it does not send the same results twice. That is a move away from the simple stateless request-and-response design, and it costs memory in the data centres.

The timing also fits with Caffeine, the new indexing system Google finished in June, which refreshes the index much more often than before. Instant results are only impressive if they are also fresh.

## Speed, and other people's numbers

Google's headline claim is that Instant saves two to five seconds per search, because people type slowly and read quickly. Mayer put the total at 350 million hours of user time per year. I have no way to check that figure, and it assumes that seconds saved are seconds we care about.

There are side effects. Advertisers ask how an impression is counted when a page flashes past for half a second; Google's answer is that it counts when the user clicks, presses Enter or stops typing for about three seconds. People who work on search optimisation worry that results for the first guess, not the final query, will get more attention. And some users simply find the moving page distracting. A settings link lets you turn it off.

## My view

I like it more than I expected. Seeing results change helps me fix a vague query before I finish it, and that is genuinely useful. But the motivation is not only speed. Every keystroke is now a signal to Google about what people are looking for, and every result page is a place for ads. I suspect the feature will last only as long as typing on a desktop is how most people search.

## Afterwards

In the months after launch, Instant Search expanded to more languages and to signed-out users. Google removed it in July 2017, explaining that most searches now happened on mobile, where the feature had never worked the same way, and that it wanted the same search experience on all devices.

**Sources:** [Search: now faster than the speed of type](https://googleblog.blogspot.com/2010/09/search-now-faster-than-speed-of-type.html), [Why Google Went Instant (Technology Review, September 2010)](https://www.technologyreview.com/2010/09/20/200356/why-google-went-instant/), [Google drops Instant Search to unify mobile and desktop queries](https://www.engadget.com/2017-07-26-google-drops-instant-search-unify-mobile-and-desktop.html), [4 Years Later, Google Suggest Finally Goes Primetime](https://techcrunch.com/2008/08/25/4-years-later-google-suggest-graduates-to-googlecom/)
