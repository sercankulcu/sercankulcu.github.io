---
title: Apple Announces Swift
excerpt: "Apple announced Swift at WWDC 2014 to replace Objective-C. Its safety features, Objective-C interoperability and how it evolved from Swift 1 to Swift 4."
date: 2014-06-15
permalink: /posts/2014/06/apple-announces-swift/
tags:
  - software
  - programming
  - computing-history
---

Apple announced Swift at WWDC on June 2, 2014, and it was a genuine surprise. New hardware usually leaks; a new programming language did not. Chris Lattner, who joined Apple in 2005 and leads its developer tools work, had started the project on his own in July 2010, and a small team had worked on it quietly since. Lattner began the LLVM compiler infrastructure as a graduate student, and Apple's Clang compiler is built on it, so Swift comes from people who know compilers very well.

## Why replace Objective-C?

Objective-C has been the main language for Mac and iOS development since Apple bought NeXT in 1997. It works, and millions of apps are written in it, but it carries its C heritage everywhere. Pointer arithmetic can produce undefined behavior. Sending a message to a nil object silently returns nil or zero, which hides bugs instead of reporting them. Strings, arrays and dictionaries need explicit Foundation classes, and the square-bracket syntax for method calls looks strange to almost everyone who comes from another language. For a platform that wants new developers, that first impression matters.

## What Swift offers

The design is built around safety and brevity. The most important idea is the optional. An `Int?` may hold a value or nothing; a plain `Int` always holds a value, and the compiler will not let you use an optional until you unwrap it, usually with `if let`. A whole class of nil bugs becomes a compile-time error.

Type inference keeps the code short: `let x = 42` is an integer constant without a type annotation. Generics allow one function to work with many types while keeping type checking. Closures are light, with a trailing-closure syntax for the common case of passing a function as the last argument. Structs and enums are value types, copied on assignment, which makes it easier to reason about who can change a piece of data. String interpolation such as `"Hello, \(name)!"` replaces format strings.

Apple's own summary was "Objective-C without the baggage of C," and the most practical decision supports that. Swift works with existing Objective-C code from day one. It uses the same runtime and the same automatic reference counting, so Swift code can call any Cocoa API, and a team can add one Swift file to a large Objective-C project without rewriting anything else. Xcode 6 beta, released the same day, also introduced Playgrounds, where code runs as you type and results appear beside each line.

## What is uncertain

Swift is in beta, and it shows. Early users report slow compile times and crashes in the compiler and in Xcode. Apple has said apps written in Swift can be submitted to the App Store when iOS 8 ships this autumn, but the language may still change before the final release, so code written now may need changes. The language is also tied to Apple: there is no word on Linux support or an open-source release.

My view is that Swift is the right move, and the interoperability decision is what makes it realistic. A language that required rewriting existing apps would have failed. A language that lets teams start with one file has a real chance, even if the first year is rough.

## Afterwards

Swift 2.0 (June 2015) added protocol extensions, and Apple open-sourced Swift under the Apache License 2.0 on December 3, 2015, enabling Swift on Linux and in server contexts. Swift 3.0 (September 2016) made sweeping API naming changes that required significant migration work, and Swift 4.0 (September 2017) added the Codable protocol for automatic JSON serialization. By 2019, Google had made Kotlin the preferred language for Android development, following the same path of incremental migration alongside the incumbent language.

**Sources:** [Chris Lattner's homepage](https://nondot.org/sabre/), [Apple Releases Swift as Open Source (Apple Newsroom)](https://www.apple.com/newsroom/2015/12/03Apple-Releases-Swift-as-Open-Source/), [Apple aims to speed up secure coding with Swift (The Register)](https://www.theregister.com/2014/06/02/apple_aims_to_speed_up_secure_coding_with_swift_programming_language/)
