---
title: 'Daily Life Of A Software Engineer'
excerpt: "A realistic look at a software engineer's day: messages, standups, small changes, code review, debugging, and how junior and senior days differ."
date: 2019-08-14
permalink: /posts/2019/08/daily-life-of-a-software-engineer/
tags:
  - self-improvement
  - productivity
---

Ask a software engineer how much of yesterday went into writing new code and the honest answer is often "an hour or two". The rest went into reading code, reading messages, reading logs, testing, and talking to people. Here is a rough picture of an ordinary day in a product team in 2019, including the parts that job advertisements leave out.

## Catching up

The day usually starts with the overnight backlog: comments on a pull request in GitHub or GitLab, a Slack thread that went on after you logged off, a red build on the CI server, a Jira ticket that a colleague in another time zone moved back to "In Progress". Before choosing what to do, you need to know what changed while you were away.

Then comes the standup, normally fifteen minutes: what I did yesterday, what I will do today, what is blocking me. When it works, it surfaces the blocker that would otherwise have cost someone a day. When it does not, people read out their task lists and nobody listens.

## Focus time and its enemies

Paul Graham described the problem in his 2009 essay "Maker's Schedule, Manager's Schedule". A manager's day is cut into one-hour slots, so one more meeting costs one hour. A programmer needs a long stretch without interruption to get anything hard done, so a single meeting at 11:00 can break up the whole morning. Some teams protect a meeting-free block for exactly this reason. Others do not, and then the real work happens after five o'clock.

Even in focus time, the first step is rarely typing. You read the code around the place you are going to change, check what the existing tests cover, and read the ticket again to work out what the requester actually needs, which is not always what the words say.

Most changes are small. Say a customer reports that an invoice shows the wrong total. The cause is a rounding step applied before a discount instead of after it, and the fix is three lines. Around those three lines there is a test that reproduces the wrong total, a search for every other caller of the same function, and a note in the ticket explaining the cause. Systems grow through many changes of this size. A commit that rewrites hundreds of lines is the exception.

Code review belongs to the same block. A useful review is more than checking that the tests pass. The reviewer asks what happens with an empty list, a negative amount or a customer with no address, and whether the change will still make sense to someone reading it next year. Reviewing a 300-line change properly can take as long as writing a small one.

## Debugging

Debugging is its own kind of work: guess why something is wrong, find a way to test the guess, discover it was wrong, and guess again. The size of the fix says nothing about the size of the search.

Time zones give a good example from this part of the world. In September 2016 Turkey decided to stay on summer time permanently, only weeks before the clocks were due to go back. Devices and servers that did not get an updated time zone database moved their clocks back an hour at the end of October anyway. In a booking or billing system, that kind of fault appears as appointments that are an hour off, or daily totals that do not add up, while nothing in the application code looks wrong. The fix may be a package update; finding it can take days.

## Writing that is not code

A lot of the job is plain writing. A good commit message says why the change was made, not only what changed. A pull request description tells the reviewer where to look first. A ticket comment records what was tried and ruled out, so the next person does not repeat it. Larger features get a short design document that lists the options and why one was chosen. Six months later, these notes are often the only explanation of why the code looks the way it does.

## Junior and senior days

A junior engineer spends much of the day unsure: unsure where the relevant code is, whether the current approach is right, and whether to ask for help or keep trying. That is normal while learning a large codebase. The usual mistake is struggling alone for two days with something a colleague could explain in ten minutes.

A senior engineer spends more time on questions above the code. Should we build this at all? Is there a simpler design that makes this problem disappear? What happens in the case the specification forgot? Seniors also spend a good share of the day helping juniors, which never shows up in a commit count.

## What I think

The job is more tiring than it looks. Four hours of real concentration, broken up by meetings and messages, can leave you as drained as a day of physical work, even though you never left your chair. What keeps many people in it is that problems in software usually do have an answer. It may be slow to find and it may be ugly, but it is there, and finding it is satisfying. If that kind of satisfaction appeals to you, the reading, the meetings and the paperwork are a fair price.
