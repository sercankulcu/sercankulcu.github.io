---
title: "Seven Functions"
date: 2011-04-21
period: work
description: "I found an audio library with only seven functions and wrote the shortest review I could think of. Does it work? It works. That was all I needed."
tags:
   - software
   - programming
   - simplicity
   - engineering
---

I opened the documentation for an audio library expecting the usual ceremony. Audio programming sounded like the kind of subject that needs several layers of preparation: devices, streams, formats, buffers, callbacks, and enough new vocabulary to make a simple sound feel like an engineering project.

Then I looked at the list of functions. There were seven. I checked again, and there were still seven.

It was almost suspicious. Software libraries were supposed to grow forests of functions, until you needed a second library just to understand the first one. This one appeared to have missed the meeting.

So I wrote the shortest review I could think of:

> Does it work?
>
> It works.

I initialised the library, opened what I needed, moved the audio through it, and went on with my actual problem. It didn't ask me to learn a new philosophy of software development first. It didn't introduce five objects whose only purpose was to create three other objects. It stood between my program and the sound card and did its job.

Programmers are easily impressed by the opposite. A large API looks powerful, and a long manual looks serious. But every new concept has a price, because somebody must understand it, somebody must remember it, and somebody will eventually have to debug it at two in the morning. Seven functions I could hold in my head all at once.

Of course, what lay underneath them wasn't seven lines. Somebody had dealt with the operating systems, the devices, the timing and all the ugly details, and had then been polite enough not to show me. I've used much larger systems since, and I understand why many of them had to be large. But that small library is still my standard for good manners in software. The difficult part had been difficult for its author, who saw no reason why it should be difficult for me too.
