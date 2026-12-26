---
title: 'Cloud Computing Still Feels Like A Strange Name'
excerpt: "Cloud computing in December 2008: what EC2, S3, App Engine and Azure offer developers, why the economics appeal, and the trade-offs behind the name."
date: 2008-12-07
permalink: /posts/2008/12/cloud-computing-still-feels-like-a-strange-name/
tags:
  - cloud
  - web
  - technology
---

On July 20, a Sunday, the photo-sharing site SmugMug was offline for more than eight hours. The fault was not its own. SmugMug keeps its pictures in Amazon's storage service, S3, and S3 was down. The photographs were in the cloud, and that day the cloud had closed.

I am still not sure that I like this name. A cloud is light, belongs to nobody and floats away. The thing we call "the cloud" is a building full of somebody else's computers, somewhere I cannot see, reached through a network cable. But the thing itself is real and growing, and it is easy to see why many accept the risk.

## Ten servers for one day

Suppose you have written a small photo site in your free time. For months one server may be too much for it. Then a popular blog mentions it on a Tuesday, and for one day you need ten.

If you buy the machines, either ten servers stand idle most of the year, or one server falls over on the only day that counted.

Amazon rents them by the hour instead. Its Elastic Compute Cloud, EC2, started as a limited beta in August 2006 and became a full public service this October. You choose a virtual machine, start it, and stop paying when you stop it. The smallest one costs 10 cents an hour, so a single server for a month of thirty days comes to $72. The nine extra ones for that busy Tuesday cost $21.60, and on Wednesday they are gone. The pictures go to S3, open since March 2006 and paid for in similarly small portions. If the project fails, there is no hardware to sell.

In the middle of a financial crisis, when no manager enjoys signing an order for servers, this argument is easy to make.

## How much do you want to rent?

The same word covers quite different offers. With EC2 you rent a bare machine, and everything on it is your problem. With Google App Engine, in limited preview since April, you hand over your code, and Google decides how many machines it runs on. In return the program must be written in the way App Engine wants, so it cannot easily move elsewhere. Microsoft showed a preview of its own platform, Azure, in October, and the commercial service is expected next year.

At the far end you rent the finished program. Salesforce.com has been selling customer management through the browser since 1999, and Google Docs and Spreadsheets has done the same for office work since 2006. What Amazon and Google have added is that the programmer's machine room may live somewhere else as well.

The more you rent, the less you have to look after, and the harder it becomes to leave.

## What the landlord decides

That is the real cost, and it does not appear on the bill. A tenant depends on the landlord's prices: if Amazon raises them, a site that just paid for itself may stop doing so from one day to the next. He depends on the landlord's locks, too, because a break-in at the provider is a break-in at every customer. And on a Sunday in July he depends on the landlord's repairmen.

To be fair, a server in your own cupboard also breaks on Sundays, and Amazon probably has better repairmen. But you can at least open the cupboard.

An application in the cloud is only as reliable as the connection to it. A developer in a big city with a fast line forgets this easily. Someone on a train with a phone is reminded of it several times a day.

## Under the cloud

The name bothers me mainly because it hides the halls with cooling systems, fiber cables, disks that wear out, and the people who replace them. Not having to think about all this is exactly what is being sold, and it is worth paying for.

But the abstraction holds only until something goes wrong, and something always does. On that day it helps to know what is underneath. The cloud that swallowed the SmugMug pictures was a system of ordinary computers, and somebody had to go through it and start it again.

**Sources:** [S3 Outage Highlights Fragility of Web Services (GigaOM)](https://om.co/gigaom/amazon-s3-outage-july-2008/), [S3 Downtime: More Missing Bites (Data Center Knowledge)](https://www.datacenterknowledge.com/outages/s3-downtime-more-missing-bites), [Feature Guide: New Instance Types (Amazon Web Services)](https://aws.amazon.com/articles/feature-guide-new-instance-types)
