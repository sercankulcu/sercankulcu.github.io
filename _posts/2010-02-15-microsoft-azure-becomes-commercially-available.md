---
title: Microsoft Azure Becomes Commercially Available
excerpt: "Azure's 2010 commercial launch showed that cloud computing was reaching enterprise software; how it fit .NET developers and why the shift mattered."
date: 2010-02-15
permalink: /posts/2010/02/microsoft-azure-becomes-commercially-available/
tags:
  - cloud
  - software
  - computing-history
---

Two weeks ago, on February 1, Microsoft started charging for Windows Azure. The free preview period is over, and the platform is now a commercial service in 21 countries, with service-level agreements and real bills. It was first announced at the Professional Developers Conference in October 2008, so this has taken more than a year, but the meaning of the date is simple: Microsoft is now selling computing time, not only software licences.

## What you actually get

The Windows Azure platform has three parts:

- **Windows Azure** itself: compute and storage. You package your application as "roles". A web role answers HTTP requests; a worker role runs background jobs. You choose how many instances of each to run, and Microsoft's data centres run them on virtual machines that you never manage directly. Storage offers blobs for files, tables for simple structured data and queues for passing messages between roles.
- **SQL Azure**: a relational database based on SQL Server, offered as a service.
- **AppFabric**: a service bus and access control, meant to connect cloud applications with systems still running inside a company. It is already running, but charges for it start only in April.

The prices show the model clearly. A compute instance costs $0.12 per hour. Storage is $0.15 per gigabyte per month. SQL Azure Web Edition, up to 1 GB, costs $9.99 a month, and Business Edition, up to 10 GB, costs $99.99. You pay for what you use, by the hour and by the gigabyte.

## How it differs from Amazon

Amazon has offered EC2 and S3 since 2006, and most cloud discussions still start there. EC2 gives you a virtual machine and leaves the rest to you: you install the operating system updates, the web server and the database, and you are responsible when they fail.

Azure starts higher up the stack. You do not log in to a server; you upload an application and say how many copies should run. The platform patches the operating system, restarts failed instances and spreads them across hardware. This is closer to Google App Engine than to EC2, but with full .NET and a real relational database.

That is a real trade-off. Azure removes a lot of operational work, but it also removes control. If your application expects a particular server setup, a local file system that survives restarts, or software you install yourself, it will need changes before it runs on Azure. Amazon is easier to move to; Azure may be easier to live with once you are there.

## Why it matters for Microsoft

Microsoft's business has been built on software that customers buy and run themselves: Windows Server, SQL Server, Exchange, Office, Visual Studio. Cloud computing threatens that model. If a company rents capacity instead of buying servers, it may also stop buying server licences.

Azure is Microsoft's answer: if customers move to the cloud, they should move to Microsoft's cloud. The strongest argument is the developer base. A team that already writes C# in Visual Studio can deploy to Azure from the same tool, with the same language and libraries. For a large enterprise with years of .NET code and staff trained on it, that is a much easier path than learning Linux administration for EC2.

## My view

I think the platform model is the right direction, but I am not sure it is the right starting point. Many companies are not ready to rewrite applications for a new model; they want to move what they already have. If Azure only accepts applications written its way, a lot of customers will wait. The pricing is clear and the tools are good. The open question is whether Microsoft will also offer something closer to plain virtual machines.

## Afterwards

Over the following years, Azure grew well beyond its first platform services into infrastructure, databases, analytics, identity, AI and hybrid cloud, and became one part of a much larger cloud market.

**Sources:** [Windows Azure General Availability (Official Microsoft Blog)](https://blogs.microsoft.com/blog/2010/02/01/windows-azure-general-availability/), [Commercial Offer Availability and Updated AppFabric Pricing (Microsoft)](https://learn.microsoft.com/en-us/archive/blogs/windowsazureappfabricannounce/commercial-offer-availability-and-updated-appfabric-pricing), [Microsoft Windows Azure Is Now Available in 21 Countries (eWeek)](https://www.eweek.com/news/microsoft-windows-azure-is-now-available-in-21-countries/)
