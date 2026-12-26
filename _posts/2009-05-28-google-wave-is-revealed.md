---
title: Google Wave Is Revealed
excerpt: "Google Wave's 2009 debut: real-time shared waves built on Operational Transformation, why Google gave it up in 2010, and how its ideas live on in Google Docs."
date: 2009-05-28
permalink: /posts/2009/05/google-wave-is-revealed/
tags:
  - technology
  - computing-history
  - history
---

Google is presenting Wave at its I/O developer conference in San Francisco this week, with a long live demo of about 80 minutes led by Lars Rasmussen. Rasmussen and his brother Jens co-founded Where 2 Technologies, the company Google bought in 2004 and turned into Google Maps. The Wave team in Sydney has apparently been working on the project for about two years, and the question they started from is simple: what would email look like if it were invented today?

## What a wave is

A wave is a mix of three things we normally keep apart: a conversation, a shared document and a live chat. It lives on a server rather than being copied into each person's inbox, and participants are added to it rather than sent a copy.

Because everyone works on the same object, everyone sees changes as they happen. Other people's keystrokes appear character by character while they type, not when they press Send. Replies can be placed anywhere in the conversation, not only at the bottom, and a reply can open its own small thread inside the wave. Any participant can also edit earlier messages, which is the opposite of email, where a sent message never changes. A "playback" feature lets latecomers replay how a wave developed, step by step.

Google is also opening the platform to developers. Small programs called robots can join a wave as participants, for example to translate text or post updates, and gadgets can embed small interactive pieces such as maps or polls inside a wave.

## The algorithm underneath

The interesting part for an engineer is how many people can edit the same text at the same moment without breaking it. Wave uses Operational Transformation (OT), an idea from collaborative-editing research that goes back to the late 1980s.

Every edit is sent as an operation, such as "insert 'x' at position 5". If two users insert characters at position 5 at the same time, the server cannot simply apply both. OT transforms each incoming operation against the operations already applied since the client last synchronised. So one insertion is shifted by one position to make room for the other, and every participant ends up with the same document.

Google says it will publish the Wave protocol as an open federation standard, so that companies and universities can run their own Wave servers that talk to Google's, much as mail servers do today. It also plans to open-source most of the code. The web client itself is written with the Google Web Toolkit, which compiles Java into JavaScript, and it is a strong demonstration of how far a browser application can be pushed.

## What I think

The demo is impressive, and the engineering behind it is serious. My doubt is about people rather than technology. Email works partly because it is slow. I can write a careful reply, delete half of it and send it tomorrow. Seeing every typo appear live on someone else's screen may feel more like being watched than collaborating. Wave also asks users to leave a tool that everyone already has, for one that only works if their colleagues move too.

For shared documents and meeting notes, real-time editing looks clearly better than mailing attachments back and forth. Whether it can replace email itself is a much bigger claim. Wave is only available to developers for now, and a wider release is promised for later this year, so we will see soon enough.

## Afterwards

In September 2009 Google sent invitations to about 100,000 users. In December 2009 Google bought AppJet, the company behind the EtherPad real-time editor, and its team joined the Wave project. In May 2010 Wave opened to everyone without an invitation. On August 4, 2010, about 14 months after the I/O demo, Google announced that it would stop developing Wave, citing insufficient user adoption. The explanation was consistent with user feedback: Wave was technically sophisticated but conceptually difficult, and many people felt uneasy about others watching them type. The open-source Apache Wave project continued after Google shut down its Wave servers on April 30, 2012. Operational Transformation survived and spread: real-time collaborative editing became standard in Google Docs and Microsoft Office, in products that did not try to replace email.

**Sources:** [Update on Google Wave (Official Google Blog)](https://googleblog.blogspot.com/2010/08/update-on-google-wave.html), [Status of Google Wave (Google Help)](https://support.google.com/answer/1083134?hl=en)
