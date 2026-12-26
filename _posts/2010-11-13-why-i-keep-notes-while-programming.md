---
title: 'Why I Keep Notes While Programming'
excerpt: "Why programmers should keep notes: what to write down (decisions, quirks, dead ends, setup steps), where to keep it, and the habit that saves hours later."
date: 2010-11-13
permalink: /posts/2010/11/why-i-keep-notes-while-programming/
tags:
  - programming
  - productivity
  - life
---

When I am deep inside a programming problem, I believe that I will remember everything. The reason for this strange function is obvious, I know exactly why I changed that setting, and the error message has cost me three hours, so surely it will stay in my mind.

Then a few months pass. I open the project again and feel like a visitor to my own work. The function is still strange, but it is no longer obvious.

This is why I started keeping notes while programming, and it took me longer than it should have to see that I needed them.

## What the code cannot say

A finished program is already a kind of record. The code says what is done, version control says what changed and when, and a comment can explain why one line looks the way it does. For a long time that seems to be enough. What is missing is everything that happened around the code and left no line behind.

Take an imaginary but ordinary project: a small program that reads records from a file and sends them to a server. After a month of work, its notes file might look like this:

```
2010-10-12  Chose parser A. B is faster, but it loads the
            whole file into memory and our files are too big.

2010-10-20  Parser A gives an empty result for an empty list.
            No error, no warning.

2010-10-28  Server expects UTC. If we send local time, evening
            records are stored under the next day.

2010-11-05  Tried sending records in parallel. They arrive in the
            wrong order. Would need sequence numbers to work.

Setup: run the migration first. Start service B before
service C, or C fails on startup.
```

It took perhaps ten minutes to write, spread over a month. Now suppose that you come back to this program in two years.

## Reading it two years later

The first thing you notice is that the program is slow, and that everybody recommends parser B. Without the note, you would spend an afternoon comparing the two, discover the memory problem and return to parser A. It would be the same work with the same result as last time, which is pure waste. With the note, you spend a minute. You may even find that the files have become smaller and that B is now the right choice. A recorded reason can be checked again, while a forgotten one can only be obeyed or ignored.

The line about the empty list describes the library, not your own code, so there was no natural place for it in the source. It is also the kind of thing one discovers twice, and the second time is usually through a bug report from a customer.

The line about UTC protects the program from its next tidy programmer. The code converts every timestamp before sending it, and a reader who does not know the server will wonder why. The conversion looks unnecessary. Somebody removes it, all the tests that run in the morning pass, and the evening records quietly move to tomorrow.

I find the entry of 5 November the most valuable, because it is about something that is not in the program at all. The code only shows what worked. It cannot show the idea that was tried for two days and thrown away, so the same idea will look fresh and attractive to the next person, who may well be you. The note says that it was tested, why it failed and what would be needed to make it work.

And the last two lines, the dull ones about setup, are probably the first you will need. Nothing leaves my memory faster than the order in which things must be started.

## A text file next to the code

I use plain text files, one set for each project, stored alongside the code. Any tool can search them, they do not depend on an application that may disappear, and they can be committed to version control together with the code they describe.

Other people have other systems, and I am not convinced that there is one right answer. A wiki such as MediaWiki or Confluence is better when several people contribute or when the notes need many links between them, but it asks for more work, and it becomes disorganised unless somebody looks after it. Evernote has been popular for a few years, and for catching a thought quickly it is very convenient. I am less comfortable with keeping important technical notes in a proprietary format on someone else's server.

Whatever you choose, it should be easy enough to use on a bad day. An elaborate system with categories and templates soon becomes a reason for not writing anything, and three careless lines in a text file are worth more than that.

## When I write

I try to follow a simple pattern. If something surprised me, I write it down before I move on. If a decision had real arguments on both sides, I write the arguments. If a problem took more than an hour and the solution was not obvious, I write the solution and also why I did not see it.

Most of these notes are one to three sentences long. They cost a minute or two, and one of them is enough to save the two hours in which I would otherwise rediscover something that I already knew.

The difficulty is the moment. A note is easiest to write when it seems least necessary, just after the problem is solved, while everything is still perfectly clear. The thought that one could not possibly forget this is probably the best sign that it should go into the file.
