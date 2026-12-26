---
title: Google Introduces Android Studio
excerpt: "Google's 2013 Android Studio replaced Eclipse with IntelliJ and Gradle, bringing build variants, lint and a layout editor, later Instant Run and Kotlin."
date: 2013-05-15
permalink: /posts/2013/05/google-introduces-android-studio/
tags:
  - hardware
  - software
  - computing-history
---

The most interesting announcement at today's Google I/O keynote, at least for developers, was not a device. Google introduced Android Studio, a new development environment for Android, and released an early preview, version 0.1, for download the same day. It is free, and it is meant to replace the combination of Eclipse and the ADT (Android Development Tools) plugin that has been the official way to build Android apps since the first SDK in 2007.

## Why leave Eclipse

Eclipse has served Android well, but many developers have complained about it for years. Large Android projects make it slow to start and hungry for memory, and the ADT plugin always felt like a layer added on top of a general Java tool. Google did not build a new IDE from scratch. It took IntelliJ IDEA Community Edition, the open-source edition of JetBrains' Java IDE, and built Android Studio on it. IntelliJ is known for very good code completion and refactoring, and many Java developers already prefer it.

## Gradle instead of Ant

The bigger change is the build system. Eclipse projects used Ant, and the project setup lived partly inside the IDE. Android Studio uses Gradle, with build scripts written in a Groovy-based language. The build is described in a file, so it works the same in the IDE, on the command line and on a build server.

Gradle brings two ideas that Android projects badly needed. The first is dependency management: instead of copying JAR files into a libs folder, you write one line that names the library's group, artifact and version (for Google's Gson library: group com.google.code.gson, artifact gson, version 2.2.4), and Gradle downloads the library from a Maven repository. The second is build variants. Build types separate a debug build, signed with a test key and full of logging, from a release build that is shrunk with ProGuard and signed for the store. Product flavors describe versions of the same app, such as free and paid, with different resources or package names. One project can then produce every combination, which in Eclipse needed separate projects or manual work.

## A better editor for Android

On top of IntelliJ's general strengths, Android Studio understands Android. Code completion knows about XML resources and API levels. Android Lint runs while you type and marks performance, usability and translation problems in the editor, instead of in a separate report. The layout editor can preview one XML layout on several screen sizes side by side, which matters on a platform with so many different phones and tablets.

## Is it ready?

Not yet, and Google says so. Version 0.1 is an early access preview with known bugs and missing features. Eclipse with ADT is still supported, and moving a large project means rewriting its build.

My view: this is the right direction. An IDE that knows the platform, together with a build that does not depend on the IDE, is what serious Android work needs. I would try Android Studio on a new, small project now, and keep important apps on Eclipse until the tools settle.

## Afterwards

Android Studio 1.0 stable shipped on December 8, 2014. Google ended support for Eclipse ADT in December 2015. Android Studio 2.0 (April 2016) added Instant Run, which pushed code changes to a running device without a full rebuild, and by 2016 most Android developers had moved to Android Studio. Android Studio 3.0 (October 2017) added first-class Kotlin support after Google made Kotlin an official Android language. Gradle added a Kotlin DSL for build scripts, which became stable with Gradle 5.0 in 2018.

**Sources:** [Android Studio: An IDE built for Android (Android Developers Blog)](https://android-developers.googleblog.com/2013/05/android-studio-ide-built-for-android.html), [Open Handset Alliance Releases Android SDK (November 12, 2007)](https://www.openhandsetalliance.com/press_111207.html)
