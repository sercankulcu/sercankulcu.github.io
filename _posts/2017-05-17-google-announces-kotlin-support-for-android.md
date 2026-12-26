---
title: Google Announces Kotlin Support for Android
excerpt: "Google's 2017 endorsement of Kotlin for Android: null safety, data classes, coroutines, the Kotlin-first shift in 2019 and Jetpack Compose's Kotlin requirement."
date: 2017-05-17
permalink: /posts/2017/05/google-announces-kotlin-support-for-android/
tags:
  - hardware
  - software
  - computing-history
---

The loudest applause in today's Google I/O keynote was not for a new phone or an AI feature. It came when Stephanie Cuthbertson, who leads product for Android developer tools, announced on May 17, 2017 that Kotlin is now an officially supported language for Android, alongside Java.

## What was announced

The announcement has three practical parts.

First, tooling. The Kotlin plugin is now bundled with Android Studio 3.0, whose first preview (Canary 1) was released today. Developers no longer need to install anything extra: a new project can be created with Kotlin enabled from the wizard, and an existing Java file can be converted with a built-in tool.

Second, support. Kotlin is no longer a community experiment that happens to run on Android. Google presents it as an addition: Kotlin will be supported in the official tools, while existing Java code and tools keep working. Nobody has to move.

Third, governance. Google and JetBrains, the company that created Kotlin and also makes IntelliJ IDEA, on which Android Studio is built, say they will move Kotlin into a non-profit foundation. That matters for anyone worried about betting a large codebase on a language owned by one small company. JetBrains will continue to lead its development.

## Why Kotlin fits

Kotlin reached version 1.0 in February 2016, and version 1.1 came out in March with experimental coroutines for asynchronous code. Its central design decision is complete interoperability with Java. It compiles to the same JVM bytecode, so Kotlin and Java classes can live in the same project and call each other directly, and the whole Android SDK and every existing Java library work without change. A team can write its next screen in Kotlin and leave the rest of the app alone.

The language itself removes much of the friction of Java on Android. Nullability is part of the type: a `String` can never be null, and a `String?` must be checked before use, so many null pointer crashes become compile errors. Data classes replace long blocks of getters, `equals()` and `hashCode()`. Lambdas make click listeners and callbacks short. Extension functions let you add helpers to Android classes without utility classes full of static methods.

Many Android developers were already using all of this. Kotlin has been growing for a year or more in the Android community, and Google's own announcement names Expedia, Flipboard, Pinterest and Square as companies already using it in production apps. In that sense Google is following its developers, not leading them, and the cheering in the hall showed it.

## Why Google did it now

Google gave the reasons you would expect: developers asked for it, and the language is modern, safe and practical. There may be other reasons too. Android has been stuck with an older Java language level for years: Java 8 features such as lambdas only recently started to become available on Android, while Java itself keeps moving. Google is also still in a long legal dispute with Oracle over the Java APIs in Android. Kotlin does not remove Java from Android, since it uses the same APIs and runtime, so it does not end that question. But it does give Google a language whose future it can influence directly, through a partner rather than a rival.

## My view

This is a good decision, made in the least disruptive way possible. Nothing breaks, nothing has to be rewritten, and teams can adopt Kotlin one file at a time. The risk is a period of mixed codebases, where every Android developer has to read two languages and every tutorial exists in two versions. I think that cost is worth paying. Java will stay on Android for many years, but from today, a new Android project has a real choice, and I expect most new projects to choose Kotlin within a few years.

## Afterwards

Android Studio 3.0 was released in October 2017. Coroutines became stable in Kotlin 1.3 in October 2018 and largely replaced AsyncTask and RxJava for new code. In May 2019 at I/O, Google declared Android development "Kotlin-first": new APIs, samples, documentation and Jetpack libraries would be designed for Kotlin first. Jetpack Compose, the declarative UI toolkit that became stable in July 2021, works only with Kotlin, because it relies on a Kotlin compiler plugin. KSP (Kotlin Symbol Processing, stable in 2021) gradually replaced the slower KAPT for code generation in libraries such as Room and Hilt.

**Sources:** [Android Announces Support for Kotlin (Android Developers Blog)](https://android-developers.googleblog.com/2017/05/android-announces-support-for-kotlin.html), [Android Studio 3.0 Canary 1 (Android Developers Blog)](https://android-developers.googleblog.com/2017/05/android-studio-3-0-canary1.html)
