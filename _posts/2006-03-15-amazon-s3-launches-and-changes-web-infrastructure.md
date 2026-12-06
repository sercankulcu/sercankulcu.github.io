---
title: Amazon S3 Launches and Changes Web Infrastructure
excerpt: "How Amazon S3 in 2006 turned storage into a pay-as-you-go web API, and why that changed startup economics, stateless servers and cloud architecture."
date: 2006-03-15
permalink: /posts/2006/03/amazon-s3-launches-and-changes-web-infrastructure/
tags:
  - cloud
  - software
  - distributed-systems
---

Amazon launched Simple Storage Service, better known as S3, on March 14, 2006. At first glance it looks like a simple storage product: put files somewhere on the internet, get them back later, and pay for what you use. The deeper change is that storage no longer has to be something every small team buys, racks, monitors, replaces and over-plans before a product has even found its audience.

## What Amazon is offering

S3 starts with an intentionally modest idea. You create buckets, and inside them you store objects under keys. An object can be anything from one byte to 5 GB, and there is no limit on how many you store. Everything is reached through a web API, with both REST and SOAP interfaces, and each object can be private or readable by anyone with its URL.

The prices are what made people pay attention: $0.15 per gigabyte per month for storage and $0.20 per gigabyte of data transferred, with no minimum fee and no contract. Amazon says it is the same kind of infrastructure it uses to run its own websites.

For comparison, a small company today usually rents a dedicated server or buys its own, adds disks and a backup plan, and hopes it guessed the capacity right. If the guess is too low, the site falls over. If it is too high, the money sits in unused disks.

## Why object storage feels different

Traditional hosting makes storage feel local. A file lives on a server, and the health of that server matters directly to the application. S3 encourages a different mental model. Data is addressed through HTTP, organized by names rather than by a real directory tree, and managed by machines the developer never sees.

That design also nudges developers toward stateless application servers. If images, backups, logs and user uploads can live in S3, then web servers do not need to keep precious local files. Replacing a server, or adding three more, becomes much easier because the important data no longer sits on any one machine.

## The trade-offs

S3 is not a file system and not a database. You cannot append to a file or lock it, and there is no query language beyond listing keys by prefix. Every request goes over the internet, so latency is much higher than for a local disk. The service is also new, and Amazon's terms offer no formal uptime guarantee yet. A careful engineer will ask what happens to the business if S3 is slow for an afternoon, or if Amazon changes the prices.

There is also a question of trust. Putting customer data on a retailer's servers is a new idea for many companies, and some will not be comfortable with it for a long time.

## The startup impact

For startups, S3 changes the economics of ambition. A team can build for growth without buying hardware for a growth curve that might never arrive. Storage costs follow actual use. That does not make architecture effortless, but it lowers the price of trying something serious.

It also makes some products easier to build. Photo sharing, media hosting, static files for busy sites, backups and software downloads all need cheap, durable storage that a program can reach directly. These are exactly the cases where a small team today spends money it does not have.

## My view

The most interesting part, for me, is not the price but the shape. Amazon already offers a queue service in beta and talks openly about more "web services" for developers. If storage can be an API call, it is not hard to imagine computing power sold the same way. I would not move a bank onto S3 this year, but I would certainly use it for the next side project, and I suspect many people will make the same choice.

**Sources:** [Amazon Web Services Launches "Amazon S3" (Amazon press release, 14 March 2006)](https://press.aboutamazon.com/2006/3/amazon-web-services-launches), [Announcing Amazon S3 - Simple Storage Service (AWS What's New)](https://aws.amazon.com/about-aws/whats-new/2006/03/announcing-amazon-s3---simple-storage-service), [Amazon Launches Storage Service for Developers (eWeek, 14 March 2006)](https://www.eweek.com/storage/amazon-launches-storage-service-for-developers/)
