---
title: Google App Engine Opens to Developers
excerpt: "Google App Engine's April 2008 preview: its Python sandbox, Datastore and automatic scaling, how it differed from EC2, and its place in the rise of PaaS."
date: 2008-04-15
permalink: /posts/2008/04/google-app-engine-opens-to-developers/
tags:
  - technology
  - computing-history
  - history
---

Google announced App Engine on April 7, 2008, and the first 10,000 places in the preview were gone within hours. A week later, the people who got in are writing their first impressions, and the people who did not are reading them. The idea is easy to explain: you write a web application, upload it with one command, and Google runs it on its own infrastructure. You never see a server.

## What the preview offers

The first release supports only Python 2.5. Applications run in a sandbox and talk to Google's services through a small set of APIs: the Datastore, a schemaless database built on Bigtable; URLFetch for HTTP requests to other sites; a Mail API for sending email; and a Users service that signs people in with their Google accounts. The SDK includes a local development server, a simple framework called webapp, and the Django template system. Queries to the Datastore are written in GQL, which looks like SQL but is much more limited.

The preview is free. Each application gets 500 MB of storage, 10 GB of bandwidth a day and a daily CPU allowance, which Google estimates is enough for about 5 million page views a month. Google says these free quotas will stay, and that developers will later be able to pay for more. Prices have not been announced yet.

## How it differs from EC2

The obvious comparison is Amazon EC2, which launched in August 2006. EC2 rents virtual machines. You choose an instance size, install an operating system and your software, watch for failures, and pay for every hour the machine is running, busy or idle. EC2 gives you a computer; App Engine gives you a place to put code.

That difference is the whole point. On App Engine, Google decides how many copies of your application run and adds more when traffic grows. A small developer can, in principle, survive a sudden wave of visitors without doing anything.

## The price of the sandbox

The automatic scaling comes with strict rules. An application cannot open raw sockets, write to the local filesystem or start its own threads. Each request must finish quickly. Outside access goes through URLFetch. These rules let Google pack many customers onto the same machines safely, but they also mean that much existing Python code will not run unchanged.

The Datastore is the biggest change for most developers. There are no joins, and transactions work only inside groups of related entities that the developer defines in advance. Data has to be modelled around the queries you plan to run, often by storing the same information in more than one place. Someone used to MySQL and a normal ORM has to unlearn some habits. Django's templates work, but its database layer does not, so a typical Django project needs real changes.

There is also the question of lock-in. Code written for these APIs runs on App Engine and on the local SDK, and, apart from a proof of concept called AppDrop published this week, nowhere else. Moving an application away later would mean rewriting its data layer.

## My view

I find App Engine more interesting than EC2 for small projects, because it removes the part of web development that has nothing to do with the application itself: configuring and watching servers. For a personal project or a weekend idea, a free, scalable host is very attractive. For a serious business, I would wait for the pricing, for languages other than Python, and for some evidence of how the service behaves when something goes wrong. The restrictions are not a bug; they are what makes the scaling possible. Whether developers accept that trade is the open question.

## Afterwards

Microsoft Azure appeared in preview in October 2008. Google added Java support to App Engine in April 2009. Heroku was acquired by Salesforce in 2010. Google added Go support in 2011 and PHP support in 2013, and over time relaxed the sandbox restrictions, adding background processing and more flexible runtimes. App Engine helped establish the platform-as-a-service model that Azure, Heroku and Google's own Cloud Run and Cloud Functions later extended.

**Sources:** [Exclusive: Google App Engine ported to Amazon's EC2 (Waxy.org)](https://waxy.org/2008/04/exclusive_google_app_engine_ported_to_amazons_ec2/), [Introducing Google App Engine + our new blog (Google App Engine Blog)](https://googleappengine.blogspot.com/2008/04/introducing-google-app-engine-our-new.html)
