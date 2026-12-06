---
title: 'FAQ for Student Software Engineers'
excerpt: "Straight answers to common student questions: first language, math, grades, projects, internships, specializing, and learning how to learn."
date: 2021-12-18
permalink: /posts/2021/12/faq-of-student-software-engineers/
tags:
  - career
  - education
  - software
---

The weeks before the autumn exams bring the same questions every year, by e-mail and after class. This term they came with two new ones attached: is it still worth learning to code now that GitHub Copilot can write code, and what was that Log4j thing everyone panicked about last week? I have tried to answer the usual questions directly, and to fold the two new ones in where they belong.

## Which programming language should I learn first?

Pick one general-purpose language and learn it well enough to build something real. Python is a reasonable start because the syntax is readable and the libraries cover almost everything. Java is a good choice if you want to learn object-oriented design carefully; Java 17, released in September, is the new long-term support version, so material written for it will stay current for years. JavaScript is worth knowing for web development, though its quirks confuse beginners.

The choice matters less than students think. Variables, control flow, functions, data structures and recursion exist in all of these languages. Once you understand them in one, a second language is mostly new syntax.

A test for when you are ready to move on: can you write a program of a few hundred lines, split into functions or classes, that reads input from a file, and can you find your own bugs with a debugger? If not, a second language will not help yet.

## Will tools like Copilot make this unnecessary?

GitHub Copilot, in technical preview since June, suggests whole functions as you type, and it is often right. It is also wrong in ways that look right: an off-by-one loop, a deprecated function, a missing check for empty input. Judging a suggestion requires knowing what correct code would look like. A tool that writes the first draft makes the ability to read and test code more valuable, not less. My advice is to learn without it first, then try it once you can tell its good suggestions from its bad ones.

## Do I need to be good at mathematics?

Every developer needs logical thinking and some discrete mathematics. A SQL query is set theory, a loop invariant is logic, and counting how many times a nested loop runs is basic combinatorics.

Beyond that it depends on the work. Web and mobile developers rarely use calculus or linear algebra day to day. People in machine learning, graphics, signal processing, scientific computing or cryptography use advanced mathematics constantly. The field is wide enough to have a place for both.

Whatever your interests, study data structures and algorithms carefully. They appear in interviews, but more importantly they shape how you think about efficiency. The [Data Structures course](/teaching/data-structures/?lang=en) and the [Algorithms course](/teaching/algorithms/?lang=en) on this site are a place to start.

## Do grades matter?

They are one signal among several. Some employers filter applications by GPA; many care more about projects and how you solve problems in an interview. A strong transcript with no projects is weaker than students expect, and real projects with average grades are often competitive. One bad semester followed by a solid record is rarely held against anyone.

Do not trade understanding for grades. Knowing why a hash table is usually fast and when it becomes slow, because you implemented one and measured it, is worth more than a memorised definition.

## How many projects should I build?

One project you understand completely is worth more than five copied from tutorials. Build something you actually want to use: a script that sorts your phone photos by date, an expense tracker for shared flat costs, a tool that watches a course page and tells you when a new announcement appears. Each of these forces you to deal with files, dates, network errors and messy data, which tutorials avoid.

Put it on GitHub with a short README that says what it does and how to run it. Writing that README is harder than it sounds, and it is the first thing an interviewer reads. When the project is done, write down what you would do differently.

## Is an internship important?

Yes, and mostly for what it shows you. Professional code is older and larger than anything you have written. It has tests, build pipelines, code review and years of history, and it depends on dozens of libraries written by other people.

Log4Shell made that last point very concrete. On 9 December a vulnerability was disclosed in Log4j, a small Java logging library that sits inside a huge number of applications, often several layers deep, where nobody remembered adding it. Teams around the world spent the following days just finding out where they used it. You will not learn that kind of problem from a course assignment, but you will meet it in your first job.

Most engineering programs in Turkey require summer internships, and many students treat them as paperwork. The last two summers, some of them were done remotely, which made it even easier to drift. Ask for a real ticket, however small, ask how code gets reviewed and deployed, and keep notes. A small company where you touch real code can teach more than a famous one where you only watch.

## Should I specialize in web, mobile, AI, or something else?

In the first two years, build foundations first: data structures, algorithms, operating systems, databases, networking. They transfer to every specialization, and someone who knows them can pick up a framework quickly. Someone who knows one framework without the foundations struggles when it changes. After that, follow your real interest; motivation matters when the material gets hard.

## What matters most in the long run?

Learning how to learn. Java 17, Python 3.10, React 17 and Copilot will all be old news before you graduate. What lasts is the habit of reading documentation and error messages carefully, working through a problem step by step, and asking why something works instead of stopping when it does. In my experience of answering these questions, the students who do best are not the ones who picked the right first language. They are the ones who kept asking the next question.
