---
title: Apple and Google Announce Exposure Notification Technology
excerpt: "How the Apple-Google Exposure Notification API traced COVID-19 contacts with rotating Bluetooth IDs and on-device matching, and how countries adopted it."
date: 2020-04-15
permalink: /posts/2020/04/apple-and-google-announce-exposure-notification-technology/
tags:
  - technology
  - computing-history
  - history
---

Suppose you sit next to a stranger on a bus on Monday, and on Thursday that stranger tests positive for COVID-19. You should be told. But the stranger does not know your name, the health ministry does not know which bus you took, and you may not like the idea of a ministry that does.

On April 10, Apple and Google announced that they will solve this problem together. Their systems run on more than 99 percent of the world's smartphones, and the two companies are normally rivals in everything. What makes the plan worth reading is that it tries to warn you without anybody, including Apple and Google, learning whom you met.

## Numbers that mean nothing

The idea uses Bluetooth, the radio that connects headphones. Each phone sends out a number, again and again, and writes down the numbers it hears from phones nearby, together with how strong the signal was. The number contains no name and no location, and it changes about every 15 minutes, so a shop cannot recognize you when you come back.

These numbers are not quite random, and here is the trick. According to the draft that was published with the announcement, each phone makes a new secret key every day and calculates that day's numbers from it. To anybody else the numbers are noise. But whoever is given the daily key can calculate all of them again.

If you fall ill, and if you agree, your phone sends its daily keys of the last 14 days to a server. That is all it sends. Every other phone downloads these keys regularly, calculates the numbers that belong to them and compares them with its own diary. If enough of them match, for long enough and at a strong enough signal, the phone tells its owner. The server never learns that there was a match.

## The other way to do it

It could have been done differently. Singapore has had an app called TraceTogether since March 20. It also keeps the list of meetings on the phone, but when a user hands the list over, the health ministry can read from it who the other people were. Several European countries are planning systems in which a central server does the matching.

There are honest arguments for that. A health ministry that can see the contacts can call them, study how the disease moves and notice when the app is wrong. The Apple and Google design gives this up on purpose. If the list of who met whom does not exist, it cannot be stolen, and it cannot be used for something else in a year when the epidemic is over.

The companies plan two steps. In May they will offer the technique to apps made by public health authorities. Some months later they want to build it into Android and iOS themselves, still only for people who switch it on.

## What it cannot do

The design is very good, but two doubts have nothing to do with cryptography. The first is that Bluetooth measures radio, not breath. The signal goes through the wall between two flats, and the virus does not. The phone cannot tell a windy park from a small room with closed windows.

The second is people. The method helps only if many of them switch it on, if tests are available and quick, and if a person who is warned can afford to stay at home. A telephone cannot arrange any of that. What the two companies have shown is a smaller thing, but a useful one: when somebody says that we must choose between privacy and health, it is worth asking whether the system has simply been designed carelessly.

## Afterwards

On April 24, 2020, the companies renamed the system "exposure notification" and replaced the derived daily keys with random ones. It was released to health authorities on May 20, and from September 1 (iOS 13.7) US states could offer it without a separate app. Germany's Corona-Warn-App, built by SAP and Deutsche Telekom, appeared on June 16 and was downloaded more than six million times in its first day. Britain first tried a centralized design, abandoned it, and launched its NHS COVID-19 app with the Apple and Google system on September 24. In the United States each state decided for itself, and use stayed patchy. A study in Nature estimated that the British app prevented between 284,000 and 594,000 cases by the end of December 2020, depending on the method, with wide margins of uncertainty.

**Sources:** [Apple and Google partner on COVID-19 contact tracing technology](https://www.apple.com/newsroom/2020/04/apple-and-google-partner-on-covid-19-contact-tracing-technology/), [Apple and Google update joint coronavirus tracing tech (TechCrunch, 24 April 2020)](https://techcrunch.com/2020/04/24/apple-and-google-update-joint-coronavirus-tracing-tech-to-improve-user-privacy-and-developer-flexibility/), [The epidemiological impact of the NHS COVID-19 app (Nature, 2021)](https://www.nature.com/articles/s41586-021-03606-z)
