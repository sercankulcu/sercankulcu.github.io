---
title: 'Popular Questions About Software'
excerpt: "Plain answers to questions friends and relatives ask about software in 2018: bugs, updates after Meltdown and Spectre, whether phones listen, slow computers and late projects."
date: 2018-08-14
permalink: /posts/2018/08/popular-questions-about-software/
tags:
  - career
  - software
---

People who are not software developers often ask very good questions about how software works, usually because something has just gone wrong on their own computer or phone. Here are the ones I hear most often from friends and relatives, with answers that try to be honest rather than technical.

## What is the difference between hardware and software, and what does the operating system do?

Hardware is the part you can hold: the processor, the memory, the storage drive. Software is the list of instructions that tells the hardware what to do and in what order. The operating system, Windows, macOS, Android or iOS, is the piece of software in the middle. It decides which program gets the processor next, divides memory between programs, stores files and passes your keyboard and touch input to the right application. Without it, every app would have to do all of that itself.

## Why does software have bugs?

Not mainly because programmers are careless. A large program has millions of lines, and they interact in more ways than anyone can test. A piece of logic can be right in ninety-nine situations and wrong in the hundredth, which nobody thought of. A modern app also rests on dozens of libraries written by other people, each with its own assumptions. Testing catches many bugs before they reach you, but no amount of testing catches all of them.

## Why does software need so many updates?

Partly to fix bugs, partly to add features, but more and more because of security. A program that was safe on the day it was released may not stay safe, because people keep finding new ways to attack it.

This year gave a very clear example. In January, researchers published Meltdown and Spectre, two families of attacks that use a speed trick inside almost every modern processor, called speculative execution, to read memory that a program should never see. The flaw was in the hardware design, yet the first fixes had to come as software updates: to operating systems, to browsers and to the processors' own firmware. Some of those fixes also made computers slower for certain kinds of work. Microsoft said that people with older processors running Windows 7 or 8 would be the most likely to notice. So the same update can make a machine both safer and a little slower, which brings us to the next question.

## Is my phone listening to me?

This is the question I have heard most this year, usually after someone sees an advertisement for something they only talked about. After the Facebook and Cambridge Analytica news in March, many people simply assume the microphone is always on.

The best evidence so far says no. In July, a team at Northeastern University published the results of testing more than 17,000 popular Android apps with automated tools. They did not find a single app secretly turning on the microphone. They did find something they did not expect: some apps were taking screenshots or recordings of what was on the screen and sending them to analytics companies. The researchers were careful to say that their study cannot prove listening never happens.

My honest answer to relatives is that phones do not need to listen. Location history, browsing, purchases, the apps you use and the people you are connected to already say a great deal about you, and advertising systems are very good at guessing from that. The coincidence feels like listening. The real explanation is less dramatic and, in a way, more worrying.

## Why does my computer feel slower every year?

Usually the hardware has not changed. What changes is the software on it. Each new version of an operating system, a browser or an office suite is written for the computers that are common at the time of its release, not for the one you bought five years ago. Web pages have grown heavier too: a typical news page now loads several megabytes of scripts, fonts and advertising code. Background programs pile up, each one small, and together they take memory and processor time.

There is an old joke among programmers that software gets slower faster than hardware gets faster. It is not entirely fair, because much of the extra work buys real things, such as security checks, better graphics and support for many languages. But it is true that developers usually test on fast machines, and nobody feels the cost as clearly as the person with the oldest laptop. An SSD and more memory often help an old computer more than people expect.

## Why are software projects so often late?

Because most software is built for the first time. A bridge engineer can rely on hundreds of earlier bridges, but a team writing a new system is often solving a problem that is slightly different from anything they have done before. The parts that are hard only become visible once the work has started. Requirements also move: once people see a working version, they understand better what they actually wanted.

Adding more people to a late project rarely fixes it. New people need time to learn the system, and more people means more communication. Fred Brooks wrote about this in 1975 in *The Mythical Man-Month*, and the observation still holds. In my experience, the most honest estimate is a range, and the most useful habit is to deliver something small that works early, so that the surprises appear while there is still time to deal with them.

## Is software engineering just writing code?

Writing code is a smaller part of the job than most people think. Much of the time goes into finding out what the software should actually do, deciding how to structure it, testing it, reviewing other people's changes, fixing problems in code written years ago and explaining decisions to colleagues. When relatives imagine me typing all day, the more accurate picture is reading, talking and thinking, with bursts of typing in between.

**Sources:** [Meltdown and Spectre (Graz University of Technology)](https://meltdownattack.com/), [Understanding the performance impact of Spectre and Meltdown mitigations (Microsoft, January 2018)](https://www.microsoft.com/en-us/security/blog/2018/01/09/understanding-the-performance-impact-of-spectre-and-meltdown-mitigations-on-windows-systems/), [Is your smartphone spying on you? (Northeastern University, July 2018)](https://news.northeastern.edu/2018/07/06/is-your-smartphone-spying-on-you/)
