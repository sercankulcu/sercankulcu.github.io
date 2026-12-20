---
title: 'Java Superstars'
excerpt: "After Java 21, a look at Java Champions such as Heinz Kabutz, Venkat Subramaniam and Jose Paumard, and the larger community that sustains the platform."
date: 2023-11-28
permalink: /posts/2023/11/java-superstars/
tags:
  - programming
  - software
  - career
---

Java 21 arrived on September 19, 2023 as the newest long-term support release, and it is a big one. Virtual threads, the main result of Project Loom, are final (JEP 444). Pattern matching for switch (JEP 441) and record patterns (JEP 440) are final too, so code can take a record apart in an `instanceof` test or a `switch` case. Sequenced collections give lists, sets and maps a common way to reach the first and last element. Structured concurrency and scoped values are in preview. Since Java 10 in 2018 a new version has come out every six months, and the small steps have added up to a very different language from the Java 8 many people still write.

Releases like this make me think about the people around the language, not only the people at Oracle who design it.

## The Java Champions program

Sun Microsystems started the Java Champions program in 2005, and Oracle continued it. It recognises people outside the core team who have helped the Java community over a long time: authors, open-source maintainers, teachers, conference speakers, leaders of user groups, and contributors to OpenJDK. Many are not Oracle employees, and the program values that independence. Today there are a few hundred of them around the world.

The list is not a ranking of the best Java programmers. It recognises people who share what they know, consistently, for years.

## Three examples

**Heinz Kabutz** has written The Java Specialists' Newsletter since November 2000, more than three hundred issues on concurrency, JVM internals, performance and odd corners of the language. Many issues start from a small puzzle and end in a detail of the Java Memory Model or the JDK source that most books never reach. It is the kind of knowledge you need when something subtle breaks in production.

**Venkat Subramaniam** has written several books, including Functional Programming in Java, whose second edition came out this year for modern Java. He has spoken at Devoxx and many other conferences for years. His strength is making hard topics, such as lambdas, streams and concurrency, clear to developers who did not study them formally. Making difficult ideas teachable is technical work in its own right.

**José Paumard** is now a Java Developer Advocate at Oracle, but he was a well-known teacher and speaker long before that. In his JEP Café videos on the official Java YouTube channel, he takes one new feature at a time and explains it through running code, including why it was designed the way it was. For features like records and virtual threads, that "why" is what most developers miss.

The pattern is the same in all three: find something valuable that is poorly explained, build a reliable way to explain it, and keep doing it for years.

## The people nobody lists

A few hundred Champions are a small part of the real community. OpenJDK receives work from engineers at Oracle, Red Hat, SAP, Amazon, Microsoft, Google and other companies, and from individuals with no company behind them. Bug reports, test cases, reviews and documentation fixes keep a platform of Java's size working, and most of the people who write them are unknown outside the mailing lists.

The Java tag on Stack Overflow has collected well over a million questions in fifteen years. The people who answered them carefully built a resource that beginners still use every day. The same is true of library maintainers. When a testing tool, a JSON library or a build plugin works, nobody thinks about the person who maintains it; they notice only when it breaks.

## Why Java lasts

Java was announced in 1995, so it is in its twenty-ninth year, and it is still one of the most widely used languages in industry. Few languages stay relevant that long. They do it because people keep investing: porting to new hardware, building tools, writing libraries, training new developers and changing the language when real problems demand it.

Virtual threads are a good example of that last point. Project Loom started in 2017, led by Ron Pressler, who had earlier written Quasar, a library that brought lightweight threads to Java from the outside. The problem it solves was felt across the ecosystem for years: one operating-system thread per request does not scale to very many connections, and the reactive and callback-based alternatives force developers to restructure their code and lose readable stack traces. Loom's answer keeps the simple thread-per-request style and makes threads cheap.

The famous names are a good entry point, and I recommend all three. But the platform is kept alive by a much larger group of people whose names we will never see on a list.

The [Object-Oriented Programming with Java course](/teaching/object-oriented-programming-with-java/?lang=en) is one place on this site to learn the language itself.
