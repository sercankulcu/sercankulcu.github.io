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

Home internet problems are not background annoyances. They are events. You know what speed you are supposed to have, you know what speed you actually have, you stare at modem statistics and you call customer support. And sometimes, after thirty minutes of explaining a technical problem, the solution is the most universal instruction in consumer electronics: turn it off and turn it on again.

## The call from Türk Telekom

This month I had one of those encounters with Türk Telekom, and it began with them calling me. Someone asked whether they were speaking to me. My first thought was predictable: what campaign are they going to sell me this time? I said yes. Then came the unexpected sentence: their system was having a problem, so they could not access my information. Could they call me later?

They had called me. They knew my number and my name. But once I answered, their system stopped cooperating, and the caller was now asking permission to call again because the system behind the first call was not working. My answer was simple: if possible, do not call at all.

Nobody was really doing anything wrong. The employee was following the system, I was reacting to the system, and the system had produced a conversation so absurd that both of us were trapped inside it. My own description at the time was closer to: are you kidding me? But the better part came later.

## Expecting 128k, seeing 32k

I noticed that my upload speed was wrong. It was supposed to be around 128k. I was seeing roughly 32k. When speeds are this small, a difference of 96 kilobits is not an abstract percentage. You feel it in everything you do.

So I called support, and entered the danger zone of every technically inclined customer. You know enough to observe the problem, but the person on the phone has a script, and the script does not know that you know. Is the modem connected? Yes. Are the lights on? Yes. Can you restart it? Yes, I can, but I do not believe a restart explains why the provisioned upload speed is wrong. The script has momentum.

Engineers get irrationally offended by perfectly reasonable basic troubleshooting. We think: do they believe I know nothing? The agent thinks: most problems are solved by these steps. Both can be right. Still, the feeling I had was that they were treating me like someone who could not understand the numbers in front of him. The emotional translation was: what could you possibly know about this? That upload speed is already more than enough for you. Maybe nobody said it, but that is how it felt.

Eventually the advice came: restart the modem. Fine. I restarted it and checked again. My upload speed had not returned to 128k. It was now around 160k. I had called because I was getting less than normal; after the fix, I was getting more than normal.

## The button that adds 128

I began imagining the support interface. Somewhere there was a button, not "set upload speed to 128k" but "increase upload speed by 128k". Someone had clicked it, and my 32 had become 160. Problem solved. Sort of.

This was almost certainly not the real mechanism, but it was a satisfying explanation. When a system you cannot inspect behaves strangely, you reverse-engineer it from behavior: expected 128, current 32, after intervention 160. Ah, someone added 128. Case closed. It is half debugging and half comedy, and we do it with software, networks, bureaucracies and people, sometimes accurately and often creatively.

## Fixing the number, losing the problem

The funny part is that my original problem was still not solved. What I really cared about was download performance. I had hoped that fixing the line configuration would bring everything back to normal. Instead I had extra upload capacity, and the thing I cared about was as uncertain as before.

This is a familiar kind of failure: you fix the wrong metric, the dashboard turns green, and the user is still unhappy. CPU usage drops while latency gets worse; tickets are closed faster while customers reopen them. A metric is not the objective. It only represents the objective, and that is easy to forget.

The surprise also made me a little uncomfortable. Unexpected good behavior is still unexpected behavior. A normal user says: faster? Excellent, do not touch anything. An engineer asks: why is it faster? Should it be? Will it stay this way? What else did they change by accident? The contract says 128 and the line gives 160. Nobody complains, until some other part of the network assumes 128 and the generosity becomes a bug.

## In defense of the restart

The restart itself deserves some respect. Technical people love mocking it, yet it works for an embarrassing number of real problems. State accumulates, processes get stuck, connections go stale, configuration gets renegotiated. A restart destroys hidden state, and that is powerful.

The catch is the difference between recovery and diagnosis. A restart may bring the system back while teaching you nothing about why it failed. For a home internet line, recovery is enough. For an aircraft or a payment system, it is not. Knowing how much ignorance is acceptable in a given context is a real engineering judgment.

My connection sits on the harmless end of that spectrum. If the modem behaves strangely, nobody dies. I can experiment, restart, measure, call again and make jokes. Routers teach you networking, printers teach you drivers, and internet providers teach you infrastructure and patience. Ordinary life supplies broken systems for free.

And after all this complaining, I still like them. We complain most about the services we depend on. You learn the company's habits, its scripts and its usual fixes, and become a reluctant expert in someone else's system. Then one day they accidentally give you more upload speed than you asked for, and you think: fine, maybe we can continue this relationship.

## What did they change?

So the final engineering question remains: what exactly did they change? I do not know. Maybe somebody adjusted a profile. Maybe the modem renegotiated differently. Maybe my reading of the values was incomplete. All I can say is what I observed: I expected about 128k, I saw about 32k, and after the call and the restart I saw about 160k. Everything else is speculation, including my favourite theory that somewhere at Türk Telekom there is a button that says "add 128". It probably does not exist. But if you had seen the result, you might believe in it too.
