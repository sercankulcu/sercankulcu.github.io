---
title: 'How To Be A Good Software Developer'
excerpt: "What makes a good software developer beyond languages: fundamentals, building real projects, readable code, communication and reliability habits (2016)."
date: 2016-08-14
permalink: /posts/2016/08/how-to-be-a-good-software-developer/
tags:
  - career
  - productivity
  - self-improvement
---

Becoming a good software developer is not only about learning more programming languages. Languages, tools and frameworks matter. But after spending enough time around software, I think the deeper skills are more stable and harder to replace.

## Build on fundamentals

Data structures, algorithms, databases, operating systems, and networking may not appear by name in every task, but they shape how you think about problems. When I first tried to understand why a query was slow, knowing about index lookups made the answer obvious. When a thread-safety bug appeared in production, knowing what shared mutable state meant helped me find the cause quickly. These concepts transfer. Specific frameworks come and go.

In 2016, JavaScript is everywhere and new frameworks appear faster than many developers can evaluate them. React, Angular, Ember, Backbone — each one promises to be the right way to build user interfaces. Developers who understand the underlying DOM, event loop, and state management have a real advantage. They can learn a new framework in days rather than weeks because they already know what problem it is solving.

## Practice by building real things

Reading is useful. Courses are useful. But programming is learned by programming. The projects that taught me the most were the ones where I had no idea how to start.

Build something you actually want to use. Keep it small enough to finish but real enough to break. When it breaks — and it will break — the debugging process teaches you more than any clean exercise.

## Know what you depend on

In March this year, a developer removed his packages from npm after a dispute over a package name. One of them was left-pad, eleven lines of code that pad a string with spaces. Thousands of projects depended on it, most of them indirectly, through other packages, and builds around the world started failing until npm restored it. Very few of the affected developers had ever chosen left-pad. They did not know it was there.

The lesson I take from this is not "never use libraries". It is to know what your project pulls in, to lock versions so that a build tomorrow uses the same code as a build today, and to ask whether a dependency is worth its cost. Sometimes a few lines of your own code are the cheaper choice.

## Read other people's code

Pick a library you already use and read part of its source. You will see how experienced developers handle the parts nobody writes tutorials about: configuration, logging, error messages, backwards compatibility. Reading the code of a dependency also has a practical reward. When it misbehaves, you can find out why yourself instead of waiting for an answer on a forum.

## Write code for the next person

Clever code can feel satisfying to write. But software usually lives longer than we expect, and the next person reading it may be you, six months later, with no memory of what you were thinking.

Here is a real piece of cleverness. This line returns -1, 0 or 1 depending on the sign of an integer:

```java
int sign = (x >> 31) | (-x >>> 31);
```

It works, including for `Integer.MIN_VALUE`, and it has no branches. But a reader has to stop and check the arithmetic shift, the logical shift and the edge cases before trusting it. The clear version is one word:

```java
int sign = Integer.signum(x);
```

The funny part is that the JDK implements `Integer.signum` with exactly that line. So the trick is not wrong. It just belongs in one place, behind a clear name, with tests and documentation, written by people who decided it was worth it. In everyday application code, the name is what the next reader needs. The same goes for nested ternary operators, one-letter variables and long chains of calls: each one saves the writer a few seconds and costs every later reader more.

## Communication is technical work

Most professional software is not written alone. We read other people's code, explain decisions in pull requests, discuss requirements, and sometimes disagree about the right approach.

A technically correct argument that nobody follows is not a solution. Getting comfortable with written communication — clear commit messages, short explanations, honest status updates — is part of the craft, not separate from it.

## Learn your tools properly

A developer spends thousands of hours inside an editor, a terminal, a debugger and version control. Small improvements there pay back every day. Learning to set a breakpoint and inspect variables is faster than adding print statements and rerunning. Learning a few more Git commands, such as `git bisect` to find the commit that introduced a bug, turns an afternoon of guessing into ten minutes. And reading the whole error message, including the line numbers in the stack trace, solves more problems than people expect.

## Invest in reliability habits

Testing, version control, code review and repeatable deployments are not the exciting parts of the job. The cost of skipping them can be enormous. In August 2012, the trading firm Knight Capital deployed new software to its servers, but one of the eight servers did not receive the update. Old code that should have been dead was triggered by a reused flag, and in about 45 minutes the firm lost around 440 million dollars. Nothing in that story needs a brilliant algorithm to prevent it. It needs an automated deployment that either updates every machine or stops, and the habit of deleting dead code instead of leaving it switched off.

Most failures are smaller, but the pattern is the same. These habits feel slow on the day you follow them and only show their value on the day something goes wrong.

## Keep learning without chasing everything

Technology in 2016 changes quickly enough that nobody can follow all of it. This year alone has brought the release candidates of Angular 2, a fast-growing interest in containers and talk of "serverless" computing. Trying to follow everything is exhausting and mostly counterproductive. Choose a few things to learn deeply and let the rest pass until you need them.

A good test before learning something new is to ask which problem it solves that you actually have. If the answer is "none yet", it can wait. Fundamentals, a habit of finishing real projects and the patience to read an error message to the end will still be useful when this year's frameworks have been replaced.

**Sources:** [kik, left-pad, and npm (npm blog, March 2016)](https://blog.npmjs.org/post/141577284765/kik-left-pad-and-npm), [SEC order on Knight Capital Americas (2013)](https://www.sec.gov/litigation/admin/2013/34-70694.pdf), [Integer.signum source (OpenJDK)](https://github.com/openjdk/jdk/blob/master/src/java.base/share/classes/java/lang/Integer.java)
