---
title: 'Some Popular Java Developers'
excerpt: "Five people who shaped Java: Gosling, Bloch, Goetz, Lea and Johnson, and how their language design, API, concurrency and Spring work still affects Java in 2021."
date: 2021-07-23
permalink: /posts/2021/07/some-of-popular-java-developers/
tags:
  - career
  - programming
  - software
---

Java has existed since 1995, and in 2021 it ships a new version every six months. Java 17, due in September, will be the next long-term support release. Records, sealed classes, pattern matching and text blocks are changing how everyday Java code looks, and Project Loom is preparing a new approach to concurrency. It is easy to talk about these as features of "the language", but each of them goes back to specific people who made specific decisions. Here are five whose work I meet almost every time I read or teach Java.

## James Gosling — what to leave out

James Gosling led the language project at Sun Microsystems that started in 1991 as part of the Green project. The language was first called Oak and was meant for consumer devices; it found its real audience when the web arrived. His experience with C++ shaped several deliberate choices: garbage collection, a single class hierarchy, no multiple inheritance of implementation, no operator overloading, and a bytecode verifier for code downloaded from untrusted places.

"Write once, run anywhere" was an engineering goal, not only a slogan. The Java Virtual Machine hid hardware differences behind one instruction set, and that decision is why the same JAR file can run on a laptop and on a server today. Gosling left Oracle in 2010, soon after it bought Sun, and has worked at Amazon since 2017. What I admire most in his design is the list of things he refused to add. Many of those omissions annoyed programmers in the 1990s and made large codebases easier to read later.

## Joshua Bloch — the API as a promise

Joshua Bloch designed the Collections Framework that shipped with Java 1.2 in 1998: `List`, `Set`, `Map` and the classes behind them. His book *Effective Java* (2001, with new editions in 2008 and 2017) is organized as numbered items of advice — prefer immutability, favor composition over inheritance, use generics carefully, minimize the accessibility of classes and members.

The idea that runs through the book is that a public API is a promise. Once other code depends on a method's exact behavior, you cannot quietly change it. That is why `java.util.Date` still exists, even though almost nobody would design it that way today. Bloch was also part of the long *Google v. Oracle* dispute, which the Supreme Court settled in Google's favor in April 2021: a nine-line `rangeCheck` method he wrote was one of the few pieces of literally copied code discussed in the trial. In my view *Effective Java* is still the best second book on the language: you read it after you can write Java, and it changes how you write it.

## Brian Goetz — concurrency and language evolution

Brian Goetz is the lead author of *Java Concurrency in Practice* (2006), written with Tim Peierls, Joshua Bloch, Joseph Bowbeer, David Holmes and Doug Lea. It is still the standard explanation of thread safety, visibility and the Java Memory Model, a topic where a small misunderstanding produces bugs that appear only under rare timing.

Today he is the Java Language Architect at Oracle. The recent language features — records, sealed classes and pattern matching — come from Project Amber, which he leads. He is also involved in Project Valhalla (value types) and in the design discussions around Loom's virtual threads, which aim to let ordinary thread-per-request code scale without rewriting it around callbacks. What I find instructive in his work is the pace: features arrive as previews, collect feedback over several releases, and only then become permanent.

## Doug Lea — the concurrency utilities

Doug Lea is a professor at SUNY Oswego. His book *Concurrent Programming in Java* (1996) and his freely available `util.concurrent` library became the basis of JSR 166, which added the `java.util.concurrent` package to Java 5 in 2004. Before that, correct concurrent Java meant careful use of `synchronized`, `wait` and `notify`. After it, developers could use tested locks, thread pools, queues, `ConcurrentHashMap` and atomic variables. He later added the fork/join framework in Java 7. Most Java programmers use his code every day without knowing his name, which is perhaps the best compliment a library author can receive.

## Rod Johnson — simpler enterprise Java

Rod Johnson's book *Expert One-on-One J2EE Design and Development* (2002) argued that enterprise Java had become too heavy. The code that came with the book grew into the Spring Framework, which reached version 1.0 in 2004. Spring made dependency injection and plain Java objects normal, and it made enterprise code testable without a full application server. Its success pushed later Java EE versions toward the same simpler style. Spring Boot, released in 2014, removed most of the remaining configuration, and in 2021 it is the default starting point for many new Java services.

## What they have in common

None of these contributions came from knowing syntax well. Gosling decided what to leave out. Bloch treated API design as engineering. Goetz explained the gap between what programmers believe about threads and what the memory model guarantees. Lea turned research on concurrent data structures into a library that millions of programs depend on. Johnson showed that complexity in a framework is a choice.

When someone asks me what makes a "good Java developer", I think of this list. All five wrote clearly, explained their decisions in public, and cared about the ecosystem over decades, not only about their own code.

For a structured introduction to the language itself, see the [Object-Oriented Programming with Java course](/teaching/object-oriented-programming-with-java/?lang=en).
