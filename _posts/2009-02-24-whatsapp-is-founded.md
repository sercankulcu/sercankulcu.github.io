---
title: WhatsApp Is Founded
excerpt: "How Jan Koum and Brian Acton founded WhatsApp in 2009, built it on phone numbers and Erlang, and reached 450 million users before Facebook's $19 billion deal."
date: 2009-02-24
permalink: /posts/2009/02/whatsapp-is-founded/
tags:
  - software
  - programming
  - computing-history
---

Jan Koum incorporated WhatsApp Inc. in California on February 24, 2009, his 33rd birthday; his friend and former colleague Brian Acton has not joined him. Both left Yahoo in September 2007 — Koum after about nine years as an infrastructure engineer, Acton after a long career there in various engineering and product roles — and took about a year off, travelling in South America. Koum's initial concept is for an app that shows a short status beside each contact in your address book — not messaging, but presence: "at the gym," "on a call," "battery low."

## An idea from the App Store

The idea is only a few weeks old. In January 2009 Koum bought an iPhone and saw that Apple's App Store, opened in July 2008 and only seven months old, was creating a new market for small software companies. He talked the idea over for hours with his friend Alex Fishman, who hosts weekly evenings for the Russian-speaking community in West San Jose, and chose the name almost at once because it sounds like "what's up". Koum does not write iPhone software himself. Through Fishman he found Igor Solomennikov, a Russian iPhone developer who had advertised his services on the freelance site RentACoder, to build the app, while Koum works on the server side, the kind of systems work he did for years at Yahoo.

Koum's background explains part of the focus. He came to California from Ukraine at sixteen with his mother, living for a time on food stamps, and taught himself networking from manuals before working on security testing and then on Yahoo's infrastructure. He is a server engineer, not a consumer product designer, and his first product reflects that: small, quiet and close to the phone's own address book.

## What the idea depends on

As a business, a status app in February 2009 is a bet on two things. The first is the address book. A phone number is already the identity everyone has, and every phone already contains a list of the people its owner cares about. A service built on that list does not need its users to invent screen names or add friends one by one, the step that slows down most social and messaging services.

The second bet is on Apple. iPhone OS does not allow third-party apps to run in the background, so an app that is closed cannot tell you that a friend's status has changed. Apple announced a push notification service at its developer conference in June 2008 to solve exactly this problem, promised it for September, and has still not delivered it. Until it arrives, any app that wants to keep people informed in real time is working with one hand tied. If Apple ships push notifications, a status app could become something more interesting: a way for people to send short updates to each other.

## Afterwards

Apple's push notification system arrived in June 2009 with iPhone OS 3.0 and changed the trajectory. WhatsApp could send a notification when a contact updated a status, and users began responding to status updates as if they were messages. Koum rebuilt the app around direct messaging in version 2.0 in August 2009, and the number of active users soon reached 250,000. The key structural decision was using phone numbers as identity — verification happened via SMS, and the contact list was already populated with everyone the user knew, eliminating the discovery problem that had slowed adoption of earlier mobile messaging apps like BlackBerry Messenger (which required a PIN exchange) and AIM (which required a screen name). Koum and Acton had both applied to Facebook and been rejected, Acton as late as 2009; he joined WhatsApp later that year.

WhatsApp reached 200 million active users by April 2013 and 450 million by February 2014, when Facebook announced its $19 billion acquisition. The company had grown to only about 55 employees, 32 of them engineers — an unusually small number attributed to their Erlang backend, which handled fault-tolerant concurrent connections efficiently, and a deliberate policy of no advertisements, no games, and no gimmicks that kept the product surface narrow. Acton co-founded Signal Foundation in 2018 after leaving Facebook the year before over disagreements about monetization and data privacy; Koum resigned in 2018 for similar reasons.

**Sources:** [Facebook to Acquire WhatsApp](https://about.fb.com/news/2014/02/facebook-to-acquire-whatsapp/), [From Facebook reject to purchased by Facebook for $19 billion (Longreads, excerpting Forbes)](https://longreads.com/2014/02/20/from-facebook-reject-to-purchased-by-facebook-for-19-billion/), [Facebook's WhatsApp Buy: 10 Staggering Stats (InformationWeek)](https://www.informationweek.com/it-leadership/facebook-s-whatsapp-buy-10-staggering-stats), [Jan Koum (Wikipedia)](https://en.wikipedia.org/wiki/Jan_Koum), [Apple misses September deadline for push notifications (MacRumors)](https://www.macrumors.com/2008/10/02/apple-misses-september-deadline-for-push-notifications/)
