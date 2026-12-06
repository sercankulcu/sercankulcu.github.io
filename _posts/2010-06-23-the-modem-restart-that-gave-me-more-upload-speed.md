---
title: "The Modem Restart That Gave Me More Upload Speed"
excerpt: "A 2010 call to Türk Telekom, an upload speed that jumped from 32k to 160k after a modem restart, and what it taught about metrics, restarts and root causes."
date: 2010-06-23
permalink: /posts/2010/06/the-modem-restart-that-gave-me-more-upload-speed/
tags:
  - internet
  - turkey
  - technology
  - memories
  - humor
---

At home, an internet problem is an event. You know what speed you should have, you see what you actually have, you stare at the modem statistics, and you call support. Sometimes, after thirty minutes of explaining, the answer is the oldest instruction in consumer electronics: turn it off and on again.

## The call from Türk Telekom

This month my contact with Türk Telekom began with them calling me. Someone asked whether they were speaking to me, and my first thought was: which campaign are they selling this time? I said yes. Then came the unexpected sentence: their system had a problem and they could not access my information. Could they call me later?

They had called me. They knew my number and my name. But once I answered, their system stopped cooperating, and the caller was asking permission to call again. My answer was simple: if possible, do not call at all. Nobody was doing anything wrong. The employee followed the system, I reacted to the system, and the system produced a conversation so absurd that we were both trapped in it.

## Expecting 128k, seeing 32k

Then I noticed my upload speed was wrong. It should have been around 128k; I was seeing roughly 32k. At these speeds, 96 kilobits is not an abstract percentage. You feel it in everything.

So I called support and entered the danger zone of every technical customer: you know enough to see the problem, but the person on the phone has a script, and the script does not know that you know. Is the modem connected? Are the lights on? Can you restart it? Basic troubleshooting is reasonable, since it solves most problems, but I did not believe a restart could explain a wrongly provisioned speed. What I felt, even if nobody said it, was: that upload speed is more than enough for you.

Eventually the advice came: restart the modem. I did, and checked again. The upload speed had not returned to 128k. It was now around 160k. I had called because I was getting less than normal; after the fix I was getting more.

## The button that adds 128

I started imagining the support interface. Somewhere there was a button, not "set upload speed to 128k" but "increase upload speed by 128k". Someone had clicked it, and my 32 had become 160. It was almost certainly not the real mechanism, but when you cannot inspect a system, you reverse-engineer it from behaviour: expected 128, saw 32, after intervention 160.

## Fixing the number, losing the problem

The original problem was still there. What I really cared about was download performance, and I had hoped that fixing the line would bring everything back to normal. Instead I had extra upload capacity, and the thing I cared about was as uncertain as before. It is a familiar failure: you fix the wrong metric, the dashboard turns green, and the user is still unhappy.

The surprise also made me a little uneasy. A normal user says: faster, excellent, do not touch anything. An engineer asks: why? Will it stay? What else changed by accident?

Still, the restart deserves respect. State accumulates, processes get stuck, connections go stale, and a restart clears all of that. But recovery is not diagnosis. For a home line, recovery is enough. For an aircraft or a payment system, it is not.

And after all the complaining, I still like them. We complain most about the services we depend on, and we become reluctant experts in their scripts. Then one day they give you more upload speed than you asked for, and you think: fine, maybe we can continue this relationship. What did they actually change? I do not know. The "add 128" button probably does not exist. But if you had seen the result, you might believe in it too.
