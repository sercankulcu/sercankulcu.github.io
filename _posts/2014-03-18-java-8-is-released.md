---
title: Java 8 Is Released
excerpt: "Java 8 brought lambda expressions, the Stream API and the java.time package, changing how everyday Java code is written and why these features mattered."
date: 2014-03-18
permalink: /posts/2014/03/java-8-is-released/
tags:
  - software
  - programming
  - computing-history
---

Oracle released Java 8 (JDK 8) today, March 18, 2014. It arrives more than two and a half years after Java 7 and about six months later than first planned; Oracle pushed the date back last year to spend more time on security fixes. The wait was worth it. This is the biggest change to the Java language since generics arrived in Java 5 in 2004.

## Lambdas: functions as values

The central addition is lambda expressions, developed as Project Lambda (JSR 335) with Brian Goetz as specification lead. A lambda is a small anonymous function you can pass around as a value. Until now, the way to pass behaviour in Java was an anonymous inner class: five or six lines of ceremony around one line that does the work, for every `Comparator`, `Runnable` or event listener. Now you write:

```java
Collections.sort(names, (a, b) -> a.length() - b.length());
```

Java did not add a new "function type" to do this. Instead, a lambda can be used wherever the code expects a **functional interface**, meaning an interface with exactly one abstract method. `Runnable`, `Comparator` and `Callable` already qualify, so old APIs accept lambdas without changes. The optional `@FunctionalInterface` annotation lets the compiler check the rule.

**Method references** go one step further and let you pass an existing method by name: `String::length`, `System.out::println`, `ArrayList::new`.

## Streams

The Stream API (`java.util.stream`) is where lambdas pay off. A stream describes a pipeline over a collection:

```java
List<String> result = words.stream()
    .filter(w -> w.length() > 5)
    .map(String::toUpperCase)
    .collect(Collectors.toList());
```

Intermediate operations such as `filter`, `map`, `flatMap`, `sorted`, `distinct` and `limit` are lazy. They only describe the work. Nothing runs until a terminal operation such as `collect`, `count`, `reduce` or `findFirst` asks for a result. This lets the library combine steps and stop early.

Calling `parallelStream()` instead of `stream()` runs the same pipeline on the fork/join thread pool. That is a remarkable thing to get from one changed word, but it is not magic: if your lambdas modify shared state, or the collection is not safe to read from many threads, you still get race conditions. Parallel streams also only help when there is enough work per element to cover the cost of splitting.

## Default methods

Streams created a problem. To add a `stream()` method to `Collection`, every class that implements `Collection` (in the JDK and in thousands of other libraries) would break. The solution is **default methods**: interfaces can now contain method bodies, and implementing classes inherit them unless they override them. This is how the JDK added streams to existing collections without breaking anyone. It also makes Java interfaces a little closer to traits in other languages, which will be interesting to watch.

## A new date and time API

The other large change is `java.time` (JSR 310). The old `java.util.Date` and `Calendar` classes are mutable, confusing (months start at zero), and poor at handling time zones. The new API is immutable and separates concepts that the old one mixed together: `LocalDate` for a calendar date, `LocalDateTime` without a zone, `ZonedDateTime` with one, `Instant` for a point on the timeline, `Duration` and `Period` for amounts of time. It is based on the Joda-Time library, whose author Stephen Colebourne co-led the JSR. Many projects already used Joda-Time to avoid the old classes. Now the standard library has the same ideas built in.

## Smaller changes

- `Optional<T>` for return values that may be absent, as a clearer alternative to returning `null`.
- `CompletableFuture`, which lets asynchronous tasks be chained with `thenApply`, `thenCompose` and `exceptionally` instead of blocking on `Future.get()`.
- Nashorn, a new and faster JavaScript engine, replaces Rhino.
- In the HotSpot JVM, the "permanent generation" memory area is removed and class metadata moves to native memory. This should end a familiar class of `OutOfMemoryError: PermGen space` crashes.

## My view

For years Java was criticised as verbose and slow to change, while C# and Scala added functional features. Java 8 answers much of that criticism without breaking old code, which is the hard part. Not everything is perfect: checked exceptions and lambdas do not mix well, and some people will overuse streams where a simple loop is clearer. But the everyday Java we write will look different from today. I expect most teams to need a while to move, because companies upgrade the JVM slowly. Once they do, I doubt anyone will want to go back to anonymous inner classes.

The [Object-Oriented Programming with Java course](/teaching/object-oriented-programming-with-java/?lang=en) covers the language fundamentals these features build on.

## Afterwards

Java 8 became one of the longest-lived Java releases in production use. It received a long-term support designation, with Oracle extending commercial support until 2030 and Adoptium and Red Hat continuing free OpenJDK 8 builds, and it remained the baseline for Spring Boot, Hibernate and other enterprise frameworks well into the late 2010s. From 2017, desugaring in Android's build tools brought most Java 8 language features, including lambdas, to all Android API levels.

**Sources:** [Java Date Time APIs (Oracle)](https://docs.oracle.com/javase/8/docs/technotes/guides/datetime/index.html), [Use Java 8 language features and APIs (Android Developers)](https://developer.android.com/studio/write/java8-support)
