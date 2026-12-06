---
title: Apple Introduces Siri on the iPhone 4S
excerpt: "How Siri reached the iPhone 4S in 2011: the Siri Inc. acquisition, the speech and language-understanding architecture, its cultural impact and its competitors."
date: 2011-10-15
permalink: /posts/2011/10/apple-introduces-siri-on-the-iphone-4s/
tags:
  - hardware
  - software
  - technology-history
---

The iPhone 4S went on sale yesterday, October 14, and the feature everyone is trying first is Siri. Apple introduced the phone on October 4, at the first product event led by Tim Cook as CEO. Steve Jobs died the next day, which gave the launch a sad weight it would not otherwise have had.

## Where Siri came from

Siri was not born at Apple. Siri Inc., a spin-off from the SRI International research institute, released a free iPhone app in February 2010. You could ask it in plain language to book a table or find a film, and it passed the request to web services such as OpenTable and Fandango. Apple bought the company in April 2010, reportedly for around $200 million, and spent the next year and a half rebuilding it.

The new Siri is built into iOS 5 and works only on the iPhone 4S. It is labelled "beta", which is unusual for Apple and an honest signal that it is still learning. At launch it understands English (with US, UK and Australian versions), French and German. Maps and local search through Yelp work only in the United States; Apple says other countries will get them in 2012.

## What it can do

You hold the home button and speak. Siri can set alarms, timers and reminders, send messages and email, make calls, add calendar events, check the weather and stocks, find restaurants and businesses, and answer factual questions through Wolfram Alpha. It answers in a synthesized voice and shows the result on screen. It also has a sense of humour that Apple clearly scripted, and half the internet seems to be asking it silly questions this weekend.

The useful part is not the voice. It is that Siri remembers the conversation. You can set a reminder and then say "change that to 3 PM", and it knows what "that" means. It also knows who "my wife" is if you have told it, and where "home" is from your contact card.

## How it works

Very little happens on the phone. The A5 chip records and compresses your voice and sends it to Apple's servers. There, speech recognition turns the audio into text; Nuance is widely reported to supply this part, although Apple has not confirmed it. Then a language-understanding layer works out what you want (the intent) and picks out the pieces it needs: a time, a person from your contacts, a place. A dialogue manager keeps track of the conversation and asks a question when something is missing. Finally the request is turned into an action on the phone or a query to a partner service.

This design has clear consequences. Siri needs a data connection for almost everything. It depends on Apple's servers coping with millions of new users at once. And its quality is only as good as the speech recognition, so names, strong accents and specialist words are where it will fail most. Early reviews are impressed but also report requests that it misheard or misunderstood.

## How it compares

Google has offered voice search since 2008, and Android 2.2 added Voice Actions in 2010, which let you send a text or start navigation by speaking. Google's recognition is good. But Voice Actions is a set of fixed commands that mostly lead to a web search. Siri tries to hold a conversation and to do the task itself, which is a more ambitious and more fragile goal.

For developers there is a disappointment: there is no Siri API. Third-party apps cannot receive requests from Siri, so for now it works only with Apple's own apps and the partners Apple has chosen.

## My view

I think Siri matters more as an idea than as a product. Speech recognition is not new and is not perfect here. What is new is a mainstream phone that treats spoken language as a normal way to use it, with a design that can grow on the server side without changing the phone. Whether people keep talking to their phones after the novelty wears off is another question. I suspect they will use it for timers, reminders and messages while driving, and stop asking it the meaning of life within a month.

## Afterwards

Siri's cultural impact exceeded its technical abilities at launch. Television advertising, including a widely aired commercial with John Malkovich, made voice interaction look aspirational and pushed competitors to respond. Google announced Google Now in June 2012, Microsoft introduced Cortana on Windows Phone 8.1 in April 2014 and on the Windows 10 desktop in July 2015, and Amazon launched the Echo speaker with Alexa in November 2014. Apple opened Siri to third-party apps only with SiriKit in iOS 10, in September 2016, five years after launch.

**Sources:** [Apple launches iPhone 4S, iOS 5 and iCloud](https://www.apple.com/newsroom/2011/10/04Apple-Launches-iPhone-4S-iOS-5-iCloud/), [Siri limited outside the US; international improvements coming in 2012 (Engadget)](https://www.engadget.com/2011/10/14/siri-limited-outside-the-us-international-improvements-coming-i/)
