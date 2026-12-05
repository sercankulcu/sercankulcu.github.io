---
title: Cloud Computing Becomes a Serious Industry Strategy
excerpt: "How cloud computing became a serious industry strategy by 2008: programmable infrastructure, new economics for businesses, and the lasting shift in software."
date: 2008-12-15
permalink: /posts/2008/12/cloud-computing-becomes-a-serious-industry-strategy/
tags:
  - cloud
  - software
  - distributed-systems
---

At the start of this year, "cloud computing" sounded like a marketing phrase looking for a meaning. By December it has become a strategy that Amazon, Google and Microsoft are all betting on. The phrase is still vague and overused. The services behind it are not.

## A year of announcements

Amazon has been building this for almost three years. Its storage service, S3, opened in March 2006, and EC2, which rents virtual servers by the hour, started as a beta in August 2006. This year Amazon added Elastic Block Store in August, which gives virtual servers persistent disks, and on 23 October it took EC2 out of beta. EC2 now has a service level agreement that promises 99.95% availability, with credits if Amazon misses it. On the same day Amazon added Windows servers, starting at $0.125 per hour. In November came CloudFront, a content delivery network. A service with an SLA and Windows support is a signal to companies, not just to startups and hobbyists.

Google took a different route. In April it opened a preview of Google App Engine. You do not rent machines at all. You upload a Python web application, and Google runs it on its own infrastructure and scales it for you, with free quotas for small applications. It is more limited than EC2, but it removes even more work.

Microsoft, the company with the most to lose if software moves off the desktop, announced Windows Azure at its Professional Developers Conference at the end of October. Azure is a platform for running .NET applications in Microsoft's data centres. It is only a preview, and details such as pricing are not public yet, but Microsoft clearly does not want to leave this market to Amazon and Google.

## What is actually new

Companies have rented servers from hosting firms for years. Three things make the cloud different.

**Speed.** Getting a server from a hosting company takes days or weeks and a contract. Getting one from EC2 takes minutes and an API call.

**Pay as you go.** You pay by the hour or by the gigabyte. If you need a hundred machines for one night to process data, you pay for one night, not for a hundred machines for three years.

**Programmability.** Storage, servers, queues and databases are all controlled through APIs. Infrastructure becomes something a program can create and destroy. A developer can write a script that starts ten servers, runs a test, and shuts them down again.

Together these change how a small team can work. An idea can be tested on real infrastructure for a few dollars, and if it fails, nothing is left to pay for.

## Why companies listen, slowly

The economic argument comes at the right time. In the middle of the financial crisis, few companies want to spend money today on servers they might need next year. Turning capital spending into an operating cost that follows actual use is attractive to finance departments.

Large organisations will still move carefully. Where is the data physically stored? Who can access it? What happens if the provider has an outage, or goes out of business? Some laws require certain data to stay in a particular country. Existing applications were not designed to run on machines that can disappear at any time. None of these problems is solved by a press release.

## My view

I think the most important change is in how programmers think, not in the data centres. When a server is an object you create with one line of code, you start designing software that expects machines to fail and to be replaced. That is a healthy habit even outside the cloud. I would not move a hospital's patient records to EC2 tomorrow. But for a startup, a research group with a big one-off calculation, or a website with unpredictable traffic, renting computing by the hour already makes more sense than buying it.

## Afterwards

Cloud computing changed what users and developers expected from software: services that were always available and continuously updated, and managed infrastructure, logs, metrics and deployment automation as normal tools. It reshaped startups, enterprise IT and software architecture, and later the economics of artificial intelligence and large-scale data processing.

**Sources:** [Announcing Amazon Elastic Compute Cloud (Amazon EC2) - beta](https://aws.amazon.com/about-aws/whats-new/2006/08/24/announcing-amazon-elastic-compute-cloud-amazon-ec2---beta), [Amazon EC2 Exits Beta and Now Offers a Service Level Agreement (AWS)](https://aws.amazon.com/about-aws/whats-new/2008/10/23/amazon-ec2-exits-beta-and-now-offers-a-service-level-agreement/), [Amazon EC2 Running Windows Server Now Available (AWS)](https://aws.amazon.com/about-aws/whats-new/2008/10/23/amazon-ec2-running-windows-server-now-available)
