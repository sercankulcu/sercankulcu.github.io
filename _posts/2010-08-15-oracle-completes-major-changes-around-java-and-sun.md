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

Oracle completed its $7.4 billion acquisition of Sun Microsystems on January 27, 2010, nine months after announcing the deal in April 2009 (delayed by EU antitrust review). Sun's portfolio included Java (language, JVM, and OpenJDK), MySQL (then the world's most widely used open-source database), Solaris OS, ZFS, VirtualBox, and SPARC server hardware. Oracle CEO Larry Ellison framed the acquisition as adding strategic technology assets to Oracle's enterprise software and database stack; the most commercially sensitive asset was Java, given its ubiquity in enterprise applications, Android's toolchain, and university education — and Oracle's pending legal strategy.

In August 2010, Oracle filed a lawsuit against Google claiming that Android's use of 37 Java API packages infringed Oracle's Java copyrights and patents. The case centered on whether Java's API specifications (method names, signatures, and organization) were copyrightable — a question with implications for interoperability across software broadly. Community reactions to Oracle's stewardship were wary: MySQL drew a MariaDB fork from original creator Michael "Monty" Widenius in 2009 in anticipation of the acquisition.

## Afterwards

Oracle's damages expert later put its claim against Google at up to $8.8 billion (made public in 2016). LibreOffice split from OpenOffice.org in September 2010 (the Document Foundation), and the Jenkins CI project forked from Hudson in January 2011 after Oracle retained the "Hudson" trademark. In 2011, Oracle donated OpenOffice.org to Apache. The district court ruled in 2012 that the APIs were not copyrightable, the Federal Circuit reversed that in 2014, and a jury later found fair use. After years of appeals, the U.S. Supreme Court ruled 6-2 in Oracle v. Google in April 2021 that Google's use of the Java APIs constituted fair use, but the decade-long litigation chilled Java ecosystem relationships.

Java itself progressed under Oracle. Java 7 (July 2011, the first Oracle-led JDK release) added try-with-resources, diamond operator, and NIO.2 file I/O. Java 8 (March 2014) added lambda expressions, the Stream API, and java.time, the most developer-significant Java release in a decade and a direct competitive response to Scala and Groovy features. Oracle moved to a six-month release cadence in 2017 with Java 9, accelerating Java evolution but splitting the community between LTS releases (Java 11, 2018; Java 17, 2021) and short-lived feature releases. After Oracle changed its licensing model in 2019, the Eclipse Foundation (steward of Eclipse IDE) and Red Hat maintained separate OpenJDK distributions (Adoptium/Temurin, Red Hat OpenJDK) as alternatives to Oracle's binary distribution.

**Sources:** [Google LLC v. Oracle America, Inc. (U.S. Supreme Court opinion)](https://www.supremecourt.gov/opinions/20pdf/18-956_d18f.pdf)
