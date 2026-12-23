---
title: "Eleven Digits"
excerpt: "Type the same eleven-digit number into three Unix time converters and you may get the years 2361, 1970 and 1952. Each of them has a good reason."
date: 2009-04-28
permalink: /posts/2009/04/eleven-digits/
tags:
  - programming
  - software
  - computing-history
---

For a computer that runs Unix, the time is one number: the seconds that have passed since the beginning of 1 January 1970, in Greenwich. There are no months in it and no time zones. To find out how long something took, you subtract. It is hard to imagine a simpler clock.

People cannot read it, so the web is full of pages called "Unix time converter." You type the number, and the page tells you the date. This works very well as long as you type a normal number. I tried several of them with a number of eleven digits, and they did not agree.

## Counting the digits

You can tell a lot about these numbers from their length.

- **Ten digits** are seconds. The count reached one billion in September 2001, and it will have ten digits until November 2286. In February of this year it passed 1234567890, and there were people who held parties for it.
- **Thirteen digits** are milliseconds. Java and JavaScript count this way, also from 1970.
- **Eleven digits** are a mistake. Somebody has added a digit or lost two.

A converter has to decide what to do with a mistake. Take 12345678901:

| What the program thinks | Result |
|---|---|
| They are seconds, and I have large numbers | 21 March 2361 |
| They are milliseconds, because there are more than ten digits | 23 May 1970 |
| They are seconds, and I have 32 bits | 29 November 1952 |

All three programs have done something reasonable, and they are four hundred years apart.

The third one is the interesting one. A signed 32-bit integer can count up to 2,147,483,647. Our number is much larger, so the upper bits fall off, and what is left happens to be a negative number. Negative means before 1970. The program does not complain. It gives you a day in 1952 with the same confidence as any other day.

## The same thing without a mistake

That wrong answer is also a preview. On 19 January 2038, at 03:14:07 in Greenwich, the seconds will reach 2,147,483,647 honestly. One second later, a program that keeps them in a signed 32-bit integer will believe that it is 13 December 1901.

The solution is well known. With 64 bits there is enough room for hundreds of billions of years. The trouble is in the places that nobody looks at: old file formats, database columns, and small devices in walls and under roads. Some programs do not even have to wait until 2038. If you calculate the last payment of a thirty-year loan, you are already there.

## If you write one yourself

Do not guess in silence. If a number looks like milliseconds, say so on the screen. If it does not fit, refuse it. And in your own code put the unit into the name, `timeout_ms` or `created_s`, because a plain number cannot tell anybody what it is counting.

A converter is a very small program. Still, three of them can look at the same eleven digits and be hundreds of years apart, and none of them will mention that it was guessing.

## Afterwards

Linux got 64-bit time for 32-bit machines in version 5.6 of the kernel, in 2020. The kernel was the easier half. The devices that will never receive an update are still counting.
