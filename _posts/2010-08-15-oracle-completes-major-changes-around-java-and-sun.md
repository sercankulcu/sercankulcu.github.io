---
title: Oracle Completes Major Changes Around Java and Sun
excerpt: "Oracle's 2010 Sun acquisition put Java and MySQL under its control, leading to the Google lawsuit, forks like LibreOffice and Jenkins, and a new Java cadence."
date: 2010-08-15
permalink: /posts/2010/08/oracle-completes-major-changes-around-java-and-sun/
tags:
  - software
  - programming
  - computing-history
---

It took Oracle about seven months to show what owning Sun Microsystems means. The deal itself closed on January 27, 2010, nine months after it was announced in April 2009; the European Commission had held it up over concerns about MySQL. The price was $7.4 billion. This week brought two pieces of news that make the new direction much clearer than any press release did.

## What Oracle bought

Sun's portfolio was unusual for a hardware company. Besides SPARC servers and the Solaris operating system, it included Java (the language, the JVM and the OpenJDK project), MySQL, still the most widely used open-source database, plus ZFS, VirtualBox, NetBeans and OpenOffice.org. Larry Ellison presented the purchase as a way to offer a complete stack, from the chip to the database to the application. For most developers, though, the important question was always what would happen to Java, which runs a huge share of enterprise software, sits behind Android's development tools and is the first language in many universities.

There were early warning signs. James Gosling, the creator of Java, left Oracle in April, only a few months after the merger. Monty Widenius, MySQL's original author, had already started his MariaDB fork in 2009 and campaigned in late 2009 for the EU to block or limit the deal.

## The lawsuit against Google

On August 12, Oracle sued Google in the federal court for the Northern District of California. The complaint says Android infringes seven Java patents that Oracle acquired with Sun, and also Oracle's copyrights in Java. It calls the infringement willful and asks for damages and an order to stop it.

The background is that Google never took a Java license from Sun. Android apps are written in the Java language, but they run on Google's own Dalvik virtual machine, and Android's core libraries come largely from Apache Harmony, an independent implementation of the Java class libraries. Sun, in public at least, welcomed Android in 2007 and never went to court. Oracle has decided to do what Sun did not.

The copyright part is the one that worries me. If it means that the structure of an API, the names, signatures and organisation of classes and methods, can be owned, then many common practices are in trouble: reimplementing a library, writing a compatible clone, building an emulator. Interoperability has always depended on the idea that an interface can be copied even if the code behind it cannot.

## OpenSolaris goes quiet

The second piece of news came a day later. On August 13, an internal Oracle memo leaked to the OpenSolaris mailing list. It says Oracle will stop releasing OpenSolaris binaries and nightly source updates, that new work will appear first in Solaris 11, and that a free developer edition called Solaris 11 Express will come later this year. Oracle has not confirmed the memo publicly, but nobody seems to doubt it. The community that formed around OpenSolaris is already talking about continuing on its own.

## How it looks from here

Put together, the pattern is clear. Sun gave away a lot and hoped to earn money from servers and support; Oracle wants every asset to pay for itself and is ready to use lawyers to make that happen. That is a legal business decision, and Java may even get faster development under a company with money to spend. Still, I think the Google case is a mistake for the Java ecosystem. Java's strength was that everyone felt free to build on it. A language whose owner sues the biggest new platform using it does not feel quite as open as it did last year, and I expect more open-source projects to think about forking before Oracle gives them a reason.

## Afterwards

LibreOffice split from OpenOffice.org in September 2010 under the new Document Foundation, and the Jenkins CI project forked from Hudson in January 2011 after Oracle kept the "Hudson" trademark. In 2011 Oracle donated OpenOffice.org to Apache. Java 7 arrived in July 2011, the first Oracle-led JDK release, with try-with-resources, the diamond operator and NIO.2. Java 8 followed in March 2014 with lambda expressions, the Stream API and java.time.

In the Google case, the central claim turned out to be about 37 Java API packages. The district court ruled in 2012 that the APIs were not copyrightable, the Federal Circuit reversed that in 2014, and a jury later found fair use. Oracle's damages expert put the claim at up to $8.8 billion, a figure made public in 2016. Oracle moved Java to a six-month release cycle with Java 9 in 2017, with long-term support releases such as Java 11 (2018) and Java 17 (2021). After Oracle changed its licensing in 2019, other OpenJDK builds such as Eclipse Adoptium (Temurin) and Red Hat's became common alternatives. In April 2021 the U.S. Supreme Court ruled 6-2 that Google's use of the Java APIs was fair use.

**Sources:** [Google LLC v. Oracle America, Inc. (U.S. Supreme Court opinion)](https://www.supremecourt.gov/opinions/20pdf/18-956_d18f.pdf), [Oracle files suit over Android's use of Java (Fortune, August 13, 2010)](https://fortune.com/2010/08/13/oracle-files-suit-over-androids-use-of-java/), [OpenSolaris is dead (The Register, August 13, 2010)](https://www.theregister.com/off-prem/2010/08/13/opensolaris-axed-by-ellison/1201400)
