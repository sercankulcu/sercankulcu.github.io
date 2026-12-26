---
title: WhatsApp Privacy Changes Trigger a Messaging-App Migration
excerpt: "WhatsApp's January 2021 privacy-policy notice caused confusion and a rush to Signal and Telegram; the post sorts out what data was actually shared."
date: 2021-01-15
permalink: /posts/2021/01/whatsapp-privacy-changes-trigger-a-messaging-app-migration/
tags:
  - security
  - software
  - computing-history
---

On January 4, 2021, WhatsApp began showing its roughly two billion users a notice about an updated privacy policy. Users had to accept it by February 8 to keep using the app. The notice was badly worded, and within days many people believed WhatsApp was about to hand the content of their private messages to Facebook for advertising. Messages telling friends to move to Signal or Telegram spread quickly, often repeating this misunderstanding. Today, January 15, WhatsApp announced that it is moving the deadline to May 15 and will use the extra time to explain the change better.

The confusion is understandable, but the real story is more interesting than the rumour.

## What the update is actually about

WhatsApp's personal chats have been end-to-end encrypted with the Signal Protocol since April 2016. That has not changed. The messages are encrypted on the sender's phone and decrypted on the receiver's phone, and WhatsApp's servers only see ciphertext. The new policy does not give WhatsApp or Facebook access to message content.

The update is mainly about businesses. Companies increasingly use WhatsApp to send order confirmations and to answer customer questions. Under the new terms, a business can choose to store those conversations on Facebook's servers, and Facebook may use information from them, for example for advertising.

The other part is metadata. WhatsApp already collects a lot of it: phone number, profile name and photo, status, when you were last online, device identifiers, IP address, mobile network, operating system and app version, and diagnostic information. It also knows which groups you belong to (not what is said in them) and how often you interact with which contacts. The 2021 policy describes more clearly how this information can be shared with other Facebook companies.

None of this is entirely new. In August 2016, two years after Facebook bought WhatsApp for about $19 billion, WhatsApp started sharing phone numbers with Facebook and gave existing users a one-time chance to opt out. The difference now is that there is no opt-out: accept, or stop using the app. Users in Europe get a separate policy, because the GDPR and earlier rulings by European regulators already limit this kind of sharing there.

## Content privacy and metadata privacy

The episode shows a distinction that is hard to explain to a general audience. End-to-end encryption protects what you say. It does not hide who you talk to, when, how often, and from where. That pattern of contacts is a social graph, and it has real value for advertising and analysis, and potentially for surveillance, even without a single word of content.

Many people who switched apps this week did so for the wrong reason, believing their messages would be read. But their underlying unease was not wrong. They were reacting to the fact that a service owned by an advertising company knows a great deal about their relationships.

## The rush to other apps

The beneficiaries have been Signal and Telegram. On January 7, Elon Musk tweeted "Use Signal" to his followers, and the app soon reached the top of the download charts in countries including Germany, France and India. Signal is run by the non-profit Signal Foundation, set up in 2018 with $50 million in initial funding from Brian Acton, a WhatsApp co-founder who had left Facebook in 2017. It collects almost no metadata by design. The sudden demand has put real pressure on its servers and its account verification system.

Telegram's founder Pavel Durov said this week that the app had gained about 25 million new users in 72 hours. Telegram is a different kind of service, though. Ordinary chats and all group chats are encrypted only between the client and Telegram's servers. End-to-end encryption is available only in optional "secret chats" between two people.

## The Turkish angle

The reaction has been especially strong in Turkey. Several public institutions, including the Presidency's Communications Directorate, announced that they were leaving WhatsApp groups, and many users moved to Turkcell's BiP. On January 11, the Turkish Competition Authority opened an investigation into Facebook and WhatsApp and ordered, as an interim measure, that the requirement to share data with Facebook be suspended while the investigation continues.

## My view

I do not think most people need to panic about their messages. The encryption is real, and it is the same protocol Signal uses. But I do think this is a useful moment to ask what a messaging app knows about us beyond our messages. For a free service owned by an advertising company, the honest answer is: quite a lot. Moving to Signal is a reasonable choice for people who care about metadata. Moving to Telegram for privacy reasons, without turning on secret chats, may actually be a step backwards.

## Afterwards

In May 2021, the Hamburg data protection authority used the GDPR's emergency procedure to ban Facebook for three months from processing German WhatsApp users' data for its own purposes. In July the European Data Protection Board declined to make the ban permanent, but asked the Irish regulator to investigate the data sharing. The controversy also fed into wider European investigations of Facebook's data practices.

**Sources:** [Ireland must 'swiftly' investigate legality of Facebook-WhatsApp data sharing, says EDPB (TechCrunch, July 15, 2021)](https://techcrunch.com/2021/07/15/ireland-must-swiftly-investigate-legality-of-facebook-whatsapp-data-sharing-says-edpb), [WhatsApp Privacy Policy for the EEA (last modified January 4, 2021)](https://www.whatsapp.com/legal/updates/privacy-policy-eea), [Signal Foundation (Signal blog, February 21, 2018)](https://signal.org/blog/signal-foundation/), [Bianet, "Rekabet Kurulu'ndan Facebook ve WhatsApp'a soruşturma" (January 2021)](https://bianet.org/haber/rekabet-kurulu-ndan-facebook-ve-whatsapp-a-sorusturma-237370)
