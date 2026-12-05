---
title: Google Announces Kotlin Support for Android
excerpt: "Google's 2017 endorsement of Kotlin for Android: null safety, data classes, coroutines, the Kotlin-first shift in 2019 and Jetpack Compose's Kotlin requirement."
date: 2017-05-17
permalink: /posts/2017/05/google-announces-kotlin-support-for-android/
tags:
  - hardware
  - software
  - technology-history
---

Google announced first-class Kotlin support for Android at Google I/O on May 17, 2017, endorsing Kotlin as an officially supported language for Android development alongside Java. Kotlin was created by JetBrains (the company behind IntelliJ IDEA, on which Android Studio was based) and had reached version 1.0 in February 2016 after years of development that started in 2010. The announcement included immediate support in Android Studio 3.0 — Kotlin tooling was built into the IDE at the same level as Java, with full debugging support, code completion, refactoring, and a Java-to-Kotlin converter that could automatically translate existing Java files. Kotlin compiled to JVM bytecode (like Java), meaning Kotlin and Java source files in the same project compiled to interchangeable .class files, and Kotlin code could directly call Java APIs and vice versa — including the entire Android SDK (android.app.Activity, android.widget.*, android.content.*), all Jetpack libraries, and any Java library in Maven Central.

Kotlin addressed the most common Java pain points in Android development: null safety (the type system distinguished ``String`` from ``String?``, preventing NullPointerException at compile time rather than runtime — NPEs were the top cause of Android app crashes), data classes (``data class User(val name: String, val age: Int)`` auto-generated ``equals()``, ``hashCode()``, ``toString()``, ``copy()``, and destructuring), extension functions (``fun String.isPalindrome(): Boolean`` added methods to existing classes without inheritance), concise lambda syntax with SAM (Single Abstract Method) conversion (``button.setOnClickListener { startActivity(intent) }`` vs Java's anonymous class), and coroutines — Kotlin's concurrency model that expressed async operations sequentially using ``suspend`` functions and ``launch``/``async`` coroutine builders, as an alternative to Android's callback-heavy AsyncTask and the RxJava reactive streams pattern.

## Afterwards

Android Studio 3.0 was released in October 2017. Coroutines became stable in Kotlin 1.3 in October 2018, as a structured concurrency model that replaced AsyncTask and the RxJava pattern for most use cases. In May 2019 at I/O, Google escalated the commitment: Kotlin was declared the preferred language for Android development ("Kotlin-first"), meaning new Android API samples, documentation, and Jetpack library development would be written in Kotlin first and Java second. In January 2020, with Jetpack Lifecycle 2.2, coroutines integrated with Android's lifecycle-aware ``viewModelScope`` and ``lifecycleScope``, automatically cancelling background work when the associated lifecycle ended.

Jetpack Compose (stable July 2021), the modern declarative UI toolkit that replaced Android's XML View system, was designed exclusively in Kotlin using a Kotlin compiler plugin (the Compose compiler, which transformed ``@Composable`` functions at compile time into the Compose runtime's node tree). This made Kotlin a hard requirement for using the new UI toolkit rather than a preference. KSP (Kotlin Symbol Processing, stable 2021) replaced the slower KAPT (Kotlin Annotation Processing Tool) for compile-time code generation used by Room, Dagger/Hilt, and other annotation-based libraries, completing Kotlin's integration into Android's build and tooling ecosystem.

**Sources:** [Android Announces Support for Kotlin (Android Developers Blog)](https://android-developers.googleblog.com/2017/05/android-announces-support-for-kotlin.html)
