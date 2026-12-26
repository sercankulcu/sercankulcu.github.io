---
title: Amazon Expands the Idea of Cloud Computing
excerpt: "How Amazon S3, EC2 and SimpleDB turned rented infrastructure into pay-by-the-hour services, and how that changed what a startup needed to launch."
date: 2007-12-15
permalink: /posts/2007/12/amazon-expands-the-idea-of-cloud-computing/
tags:
  - cloud
  - software
  - distributed-systems
---

On December 13, Amazon announced SimpleDB, a database service that developers can use over the web and pay for by use. It is a small announcement on its own, but it completes a picture that Amazon Web Services has been building for almost two years: storage, computing, messaging and now a database, all rented by the hour or by the gigabyte from the same company that sells books.

## What Amazon has built so far

The pieces arrived one at a time.

- **S3 (Simple Storage Service)** opened on March 14, 2006. It stores files ("objects") behind a simple web API for $0.15 per GB per month, plus $0.18 or less per GB transferred out ($0.20 until this June). In October 2007 Amazon said S3 held more than 10 billion objects, and S3 is the first of its web services to come with a service level agreement: 99.9% monthly uptime, with service credits if Amazon misses it.
- **SQS (Simple Queue Service)** passes messages between parts of an application. It was in beta from late 2004 and became a production service in July 2006.
- **EC2 (Elastic Compute Cloud)** entered public beta on August 24, 2006. At first there was one machine size, now called Small: roughly one CPU, 1.7 GB of RAM and 160 GB of local disk, for $0.10 an hour. In October 2007 Amazon opened the beta to everyone and added Large ($0.40/hour, 7.5 GB RAM) and Extra Large ($0.80/hour, 15 GB RAM) instances. All of them are virtual machines running on the Xen hypervisor, in Amazon's own data centres.
- **SimpleDB**, the newest piece, is in limited beta. It is not a relational database. There are no schemas and no joins; you store items with attributes and query them, and the data is "eventually consistent", which means a read right after a write may return the old value for a short time.

Customers such as SmugMug, the photo-sharing site, already keep their files on S3 instead of buying their own storage.

## Why it matters

The important change is not the technology. Virtual machines and hosting companies existed before. The change is the billing model and the API.

Until now, a small company launching a web service had to buy or lease servers, wait for them to be delivered and installed, sign a contract, and pay for capacity it might never use. With EC2 a developer calls an API and gets a Linux machine in minutes. There is no minimum term. A Small instance running all month costs about $72. If a site suddenly becomes popular, a hundred Extra Large instances cost $80 an hour, and they can be switched off again when the traffic goes away. Capacity planning becomes a decision you can change every hour instead of a bet you make once a year.

The services also feed each other. A developer who stores files on S3 has a reason to process them on EC2, because transfer between the two is free. Someone who runs code on EC2 needs a queue and a database, so Amazon offers SQS and SimpleDB. More services bring more developers, and more developers ask for more services.

## What is still uncertain

EC2 is still labelled beta, and it shows. An instance's local disk disappears when the instance is terminated, so anything important has to be copied to S3. Each instance gets a new IP address when it starts, which makes running a public website awkward. There is no SLA for EC2 yet. SimpleDB's eventual consistency will surprise programmers who are used to MySQL. And for many companies the biggest question is trust: their data and their customers' data would sit on Amazon's disks, under Amazon's control.

## My view

I think this will change how small software companies start, more than how large companies run. A single developer or a two-person startup can now try an idea with the same kind of infrastructure that a big site uses, and pay a few dollars to find out whether it works. I am less sure that banks or hospitals will move their systems to a retailer's data centres soon. But the price list is public, the API is simple, and so far nobody else offers anything quite like it.

## Afterwards

Google launched App Engine in April 2008. CloudFront CDN launched in November 2008, Elastic Load Balancing in May 2009 and RDS (managed MySQL) in October 2009. Microsoft announced Windows Azure at its PDC conference in October 2008 and made it commercially available in February 2010, so both rivals were chasing the model AWS had established. In 2014, AWS reported $4.6 billion in revenue.

**Sources:** [New Pricing for Amazon S3 (MasterMaq, 1 May 2007)](https://blog.mastermaq.ca/2007/05/01/new-pricing-for-amazon-s3/), [Announcing Amazon Elastic Compute Cloud (Amazon EC2) - Beta](https://aws.amazon.com/about-aws/whats-new/2006/08/24/announcing-amazon-elastic-compute-cloud-amazon-ec2---beta), [Amazon EC2: Now in Unlimited Beta and Launching New Instance Types](https://aws.amazon.com/about-aws/whats-new/2007/10/22/amazon-ec2-now-in-unlimited-beta-and-launching-new-instance-types), [Announcing Amazon SimpleDB (limited beta)](https://aws.amazon.com/about-aws/whats-new/2007/12/13/announcing-amazon-simpledb-limited-beta), [Amazon: 10 Billion Objects on S3 Storage (Data Center Knowledge)](https://datacenterknowledge.com/data-storage/amazon-10-billion-objects-on-s3-storage), [Amazon Offers SLA for S3 Storage (Data Center Knowledge)](https://www.datacenterknowledge.com/data-storage/amazon-offers-sla-for-s3-storage), [Microsoft Unveils Windows Azure at PDC](https://news.microsoft.com/source/2008/10/27/microsoft-unveils-windows-azure-at-professional-developers-conference/), [AWS reveals US$5b annual revenue for first time (iTnews)](https://www.itnews.com.au/news/aws-reveals-us5b-annual-revenue-for-first-time-403105)
