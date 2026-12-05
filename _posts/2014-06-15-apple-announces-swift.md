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

Apple announced Swift at WWDC on June 2, 2014 — a complete surprise to the developer community, as the project had been kept entirely secret. Chris Lattner, who had joined Apple in 2005 and created the LLVM compiler infrastructure and Clang C/C++ frontend, had been developing Swift in secret since July 2010 as a modern replacement for Objective-C. Objective-C had been Apple's primary development language for iOS and macOS since NeXT's acquisition in 1997, but it carried decades of C compatibility baggage: pointer arithmetic could produce undefined behavior, nil pointer dereferences silently returned 0 or nil (a common source of logic errors), string handling required manual bridging between NSString and C strings, and the square-bracket message-sending syntax (``[object method:argument]``) was unfamiliar to developers coming from any other modern language. Xcode 6 Beta (released the same day) included full Swift support and Playgrounds — an interactive REPL-like environment where code executed incrementally and results appeared inline alongside the code, enabling exploration of Swift syntax and API behavior without the compile-run-debug cycle.

Swift 1.0 introduced a type system built around safety: optionals (``Int?`` can be nil, ``Int`` cannot — the compiler prevents using an optional value without explicitly unwrapping it via ``if let``, ``guard let``, or the force-unwrap ``!`` operator), type inference (``let x = 42`` infers ``Int`` without the declaration), generics (``func max<T: Comparable>(_ a: T, _ b: T) -> T`` with protocol-constrained type parameters), closures (``sorted(by: { a, b in a > b })``, with trailing closure syntax), value types (``struct`` and ``enum`` are value types with copy semantics, unlike Objective-C's reference-heavy design), and string interpolation (``"Hello, \(name)!"`` replacing NSString's ``stringWithFormat:``). The key architectural decision was 100% Objective-C interoperability: Swift code could call any Objective-C API without a wrapper layer, because both compiled to the same Objective-C runtime and shared ARC (Automatic Reference Counting) memory management. Developers could add a single Swift file to an existing 100,000-line Objective-C project and start writing new code in Swift while leaving the existing code unchanged.

## Afterwards

Swift 2.0 (announced at WWDC in June 2015) added protocol extensions, which enabled "protocol-oriented programming" as a design pattern, and Apple open-sourced Swift as a free software project at swift.org under the Apache License 2.0 on December 3, 2015, enabling Swift on Linux and in server contexts. Swift 3.0 (September 2016) made sweeping API naming changes that required significant migration work. Swift 4.0 (September 2017) added the Codable protocol, which allows automatic JSON and Property List serialization and was one of the most practically impactful additions for app developers handling REST API responses. By 2019, Google had made Kotlin the preferred language for Android development, and both languages shared the approach of incremental migration alongside the incumbent language on the same platform.

**Sources:** [Chris Lattner's homepage](https://nondot.org/sabre/), [Apple Releases Swift as Open Source (Apple Newsroom)](https://www.apple.com/newsroom/2015/12/03Apple-Releases-Swift-as-Open-Source/)
