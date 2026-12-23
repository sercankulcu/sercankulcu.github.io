---
title: "How to Share a Secret"
excerpt: "Adi Shamir's method splits a password among three people so that any two can recover it, and one alone learns nothing. All you need is a straight line."
date: 2009-04-29
permalink: /posts/2009/04/how-to-share-a-secret/
tags:
  - security
  - software
  - programming
---

A company has one very important password. If only the director knows it, a traffic accident can close the company. If three people know it, any one of them can misuse it. You could cut the password in half and give each half to a different person, but then you need both of them every time, and each one already knows half of the answer.

What we would like is this: there are three people, any two of them together can open the safe, and one alone knows nothing at all. In 1979 Adi Shamir, who is the S in RSA, showed how to do it in a paper of two pages. Its title is "How to Share a Secret."

## A line

Through one point you can draw as many straight lines as you like. Through two points there is exactly one.

Let the secret be the number 42. Mark it on the vertical axis, at x = 0, and draw a line through it in a random direction, for example

```
f(x) = 42 + 30x
```

Now give each person one point of the line. The first gets f(1), the second f(2), the third f(3). Then throw the line away.

If two of them meet, they put a ruler through their two points, look at where it crosses the axis, and read 42. One person alone has a single point, and a line through it can cross the axis anywhere. Every secret is still possible.

## The clock

With ordinary numbers there is a small leak. If the shares are large, the secret is probably large too. The cure is to calculate on a clock. We choose a prime number, 97 in this example, and whenever a result passes 97 we begin again from zero:

| Person | Calculation | Share |
|---|---|---|
| 1 | 42 + 30 = 72 | 72 |
| 2 | 42 + 60 = 102 | 5 |
| 3 | 42 + 90 = 132 | 35 |

The shares now jump around and tell you nothing about the size of the secret. The line can still be found. Persons 1 and 3 have (1, 72) and (3, 35). The slope is (35 − 72) / 2. On this clock −37 is the same as 60, and half of 60 is 30, so the slope is 30 and the secret is 72 − 30 = 42.

In real use the prime is enormous, and the slope has to come from a good random generator. If somebody can guess the slope, one point is enough.

## More people

If three people should be needed, use a parabola, because three points decide a parabola. If five are needed, use a curve of the fourth degree. You can hand out as many points as you like. The general recipe for finding a curve through given points is called Lagrange interpolation, after a mathematician who died in 1813. It was waiting there for more than a century and a half before anyone locked a safe with it.

It has some pleasant extras. You can give the director two points and everyone else one. You can add a new person later without changing the shares of the others. And if you suspect that some shares have been seen, you can draw a new curve through the same secret and hand out new points.

## What it does not do

This is not a kind of encryption that will become weak when computers get faster. A person with too few points does not have a hard problem to solve. He has a question without an answer.

But the mathematics protects only the shares. Somebody knew the whole secret at the beginning, when he drew the line, and somebody knows it again at the end, when the points come together. If one person brings a false point, the others will calculate a wrong secret and will not know who lied. The method tells you how many people have to agree. Whether you can trust them is your own problem, as it was before 1979.

## Afterwards

In 2010 the most important key in the internet's address system, the one at the top of DNSSEC, was created in a ceremony in the United States. Its backup is protected in this spirit. The means to recover it are divided among several people from different countries, and no single one of them can do it alone.
