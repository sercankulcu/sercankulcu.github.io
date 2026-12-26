---
title: Google Announces the Go Programming Language
excerpt: "Go, designed by Griesemer, Pike and Thompson, answered slow C++ builds with fast compilation, implicit interfaces and goroutines; Docker followed."
date: 2009-11-15
permalink: /posts/2009/11/google-announces-the-go-programming-language/
tags:
  - software
  - programming
  - computing-history
---

On November 10, Google released Go, a new open-source programming language, with the source code, documentation and a tutorial at golang.org. A new language from Google would get attention anyway, but the names behind it make it more interesting. Go was designed by Robert Griesemer, Rob Pike and Ken Thompson. Thompson co-created Unix at Bell Labs in 1969 and wrote the B language that led to C. Pike and Thompson worked together on the Plan 9 operating system and on the UTF-8 encoding. These are people with decades of systems programming behind them, and their opinions show in the design.

## The problem it tries to solve

The work started inside Google in September 2007. The motivation, as the team describes it, is frustration with the languages Google uses for large server software, mainly C++ and Java. Builds of large C++ programs are slow, dependency management is painful, and the languages were designed before multicore processors and networked services became the normal case. One of the headline claims is that a large Go program can be compiled in a few seconds on a single computer, and that claim says a lot about the priorities.

The goal is a language that feels almost as light as a dynamic language such as Python, but is compiled, statically typed and fast enough for systems work.

## What Go leaves out

Much of Go's design is subtraction. There are no classes and no inheritance. Instead there are structs with methods, and interfaces. A type satisfies an interface simply by having the right methods; it never has to declare that it implements it. There are no exceptions; functions can return several values, and errors are returned as ordinary values that the caller is expected to check. There are no generics either, although the FAQ says they may be added later if the team finds a design that fits. There is garbage collection, which removes a whole family of C and C++ memory bugs. There is also no pointer arithmetic.

## Concurrency built in

The part that feels most new is concurrency. Starting a goroutine is as cheap as writing `go f()`. Goroutines begin with small stacks of a few kilobytes that grow as needed, so a program can run many thousands of them. The runtime maps them onto a much smaller number of operating-system threads. Goroutines communicate through channels, an idea taken from Tony Hoare's Communicating Sequential Processes (1978). The slogan in the documentation is that you should share memory by communicating, not communicate by sharing memory.

## How finished it is

Not very, and Google says so clearly. The language is labelled experimental. It runs on Linux and Mac OS X, on x86, x86-64 and ARM, with two compilers: the team's own fast compilers and a front end for GCC called gccgo. There is no Windows version yet, and the language may still change. There is even a naming dispute already: Francis McCabe, who created a language called "Go!" some years ago, filed an issue on the project's tracker asking Google to choose another name.

## My view

I like the taste of the design. Implicit interfaces and multiple return values are small ideas that remove a lot of ceremony, and goroutines with channels make concurrent code look like ordinary code. The missing generics will annoy people who write container libraries, and explicit error checks will feel repetitive. Whether Go succeeds will depend less on its features than on whether people outside Google build real things with it. The people behind it make me think it deserves a serious look.

## Afterwards

Go 1.0 was released on March 28, 2012, with a compatibility promise that code written for Go 1 would keep compiling with later Go 1.x versions. Docker, released in March 2013 by Solomon Hykes, was written in Go and introduced the language to a much wider audience. Kubernetes (June 2014) further established Go as the language of cloud infrastructure, and tools such as Terraform, Prometheus and CockroachDB were also written in it. Generics finally arrived in Go 1.18 in 2022.

**Sources:** [Go FAQ (go.dev)](https://go.dev/doc/faq), [Go at Google: Language Design in the Service of Software Engineering (go.dev)](https://go.dev/talks/2012/splash.article), [Go: A New Programming Language (Google Developers Blog, 10 November 2009)](https://developers.googleblog.com/go-a-new-programming-language/)
