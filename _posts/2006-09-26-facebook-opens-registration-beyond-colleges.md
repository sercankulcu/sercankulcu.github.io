---
title: Facebook Opens Registration Beyond Colleges
excerpt: "Facebook opened sign-up to everyone 13 and older in 2006, after News Feed: the backlash, the growth numbers and the Memcached and Cassandra stack behind it."
date: 2006-09-26
permalink: /posts/2006/09/facebook-opens-registration-beyond-colleges/
tags:
  - technology
  - computing-history
  - history
---

From today, anyone aged 13 or older with a valid email address can join Facebook. Until now the site has worked as a set of closed networks. It started at Harvard in 2004, spread to other universities, added high schools in 2005 and some company networks earlier this year. To join, you needed an email address from one of those schools or employers.

Facebook has roughly ten million registered users, most of them students or recent graduates. That is small next to Myspace, which passed 100 million accounts this summer and is the social network most people mean when they use the term. Friendster has faded, and LinkedIn serves professionals. So the question is whether a site built on campus identity can grow outside the campus.

## Networks, not a free-for-all

Facebook is trying to open up without losing what made it different. New members still join networks, now including regional ones, and by default their profiles are visible only to friends and people in the same networks. The company's announcement talks about connecting "in a trusted environment", and the privacy settings are the main tool for that. Compared with Myspace, where many profiles are public and heavily decorated, Facebook still looks plain and controlled.

## Three weeks of News Feed

The timing is interesting, because Facebook has just been through its first big crisis. On September 5 it launched News Feed, a stream on the home page that shows what your friends are doing: new photos, changed relationship status, groups joined, wall posts. Before that, you had to visit each profile to see what had changed.

Nothing in News Feed was secret. Every item was already visible on someone's profile. But collecting it into one stream made it feel very different, and many users reacted angrily. A group called "Students Against Facebook News Feed" gathered hundreds of thousands of members, around 700,000 by most counts, within days. Mark Zuckerberg first answered with a blog post titled "Calm down. Breathe. We hear you." On September 8 he followed with an open letter that began by admitting, "We really messed this one up", and Facebook added privacy controls to choose what appears in the feed. It did not remove News Feed.

That episode says something about the product. People complained loudly, but they kept logging in to complain, and the feed gave them a reason to come back several times a day.

## What runs behind it

Facebook is built with familiar open-source tools: PHP for the pages, MySQL for the data, and Memcached, a distributed memory cache first written at Danga Interactive for LiveJournal in 2003. Memcached keeps the results of common database queries in RAM across many servers, so most page views never touch the database.

A social site is hard to scale for a specific reason. A news feed page for one user must collect recent activity from hundreds of friends, and each of those friends has their own friends. Opening the doors to everyone will multiply that load, and the engineering team will need to keep up.

## Business pressure

There are also reports this month that Yahoo has offered about $1 billion to buy Facebook. Some observers think opening registration is partly about showing that the site can grow beyond students. Zuckerberg has not sold so far.

## My view

I think opening up is risky but necessary. Students liked Facebook partly because their parents and employers were not there, and some will leave once they arrive. On the other hand, a social network limited to people with a school email address has a natural ceiling. The News Feed fight suggests users will tolerate a lot if the product is useful to them. If Facebook can keep its privacy controls simple while it grows, it has a real chance to challenge Myspace.

## Afterwards

The combination of open registration and News Feed changed Facebook's growth curve: it reached 12 million users by the end of 2006, 50 million by October 2007 and 100 million by August 2008. The feed, which showed users what their friends were doing instead of making them search for it, became the centre of the product. By 2008 Facebook ran one of the world's largest Memcached deployments, with hundreds of servers caching database results. Also in 2008, it open-sourced Cassandra, a distributed wide-column store originally built for Inbox search. The infrastructure Facebook built for this growth produced distributed systems tools used across the industry.

**Sources:** [Facebook Expansion Enables More People to Connect with Friends in a Trusted Environment](https://about.fb.com/news/2006/09/facebook-expansion-enables-more-people-to-connect-with-friends-in-a-trusted-environment/), [Fortune: Facebook News Feed headlines 10 years ago](https://fortune.com/2016/09/06/facebook-news-feed-headlines-10-years-ago/)
