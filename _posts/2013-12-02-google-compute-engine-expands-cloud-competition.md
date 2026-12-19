---
title: Google Compute Engine Expands Cloud Competition
excerpt: "Google Compute Engine reaches general availability in December 2013: VM types, pricing against Amazon EC2 and its place in the IaaS market."
date: 2013-12-02
permalink: /posts/2013/12/google-compute-engine-expands-cloud-competition/
redirect_from:
  - /posts/2012/12/google-compute-engine-expands-cloud-competition/
tags:
  - cloud
  - software
  - distributed-systems
---

Google Compute Engine became generally available today, December 2, 2013. Google first showed it in preview at Google I/O in June 2012, so it has taken about eighteen months to go from "interesting experiment" to a product companies can sign contracts for. With general availability comes 24/7 support and a 99.95% monthly uptime SLA.

## What Compute Engine is

In plain words, Compute Engine rents you virtual machines running in Google's data centres. You choose a machine size, an operating system image and a disk, and you pay for the time the machine runs. This is Infrastructure as a Service (IaaS), the same model as Amazon EC2, which Amazon has sold since 2006.

That is a different idea from Google's older cloud product, App Engine. App Engine runs your code inside a managed platform: you write an application in a supported language, follow its rules, and Google handles servers and scaling. It is convenient, but you cannot bring arbitrary software. With Compute Engine you get a whole Linux machine and can install whatever you like. For a company that wants to move existing servers into the cloud, that is the version that matters.

The machine types are named plainly, from n1-standard-1 up to n1-standard-16 with 16 virtual CPUs and 60 GB of RAM. VMs get persistent disks that live independently of the machine, and snapshots for backup and cloning.

## What changed today

The GA announcement contains several concrete changes:

- **Prices**: 10% lower on the popular standard instances in all regions, and 60% lower per GB for persistent disks. Google also dropped separate charges for disk I/O, which makes bills more predictable.
- **Operating systems**: during the preview only Debian and CentOS with a Google-built kernel were supported. Now any standard Linux distribution can run, along with custom kernels and tools such as Docker. SUSE and Red Hat Enterprise Linux are in limited preview, and FreeBSD support was announced.
- **Transparent maintenance**: Google can move a running VM to another physical host with live migration, so hardware maintenance no longer means a reboot. If a machine does fail, the VM restarts automatically. This starts in US zones.
- **Bigger machines**: new 16-core types in limited preview, with up to 104 GB of RAM in the high-memory shape.

Google also named customers already using the service, including Snapchat and Wix.

## Where Google is different

The technical point Google stresses is networking. Compute Engine VMs sit on Google's private fibre network, which links its data centres in the US, Europe and Asia. Traffic between regions can stay on Google's own links instead of crossing the public internet.

Disks are another difference. Persistent disk throughput grows with the size of the volume. On Amazon's EBS, by contrast, performance has been a separate decision you make per volume. Google's model is simpler to reason about: a bigger disk is a faster disk. Google also moved to per-minute billing, with a ten-minute minimum, earlier this year, while EC2 still bills by the hour. For short batch jobs that difference is real money.

Live migration is the most interesting part to me as an engineer. Moving a running VM's memory to another host without stopping it is an old research idea, but doing it routinely across a large fleet is an operational achievement. It changes what "maintenance window" means for customers.

## The market

Google is not entering an empty field. Amazon Web Services is the clear market leader, with EC2, S3, RDS and a long list of supporting services. Microsoft Azure has been commercially available since February 2010. Google has fewer regions than Amazon and a much smaller catalogue of services. What it has is the same infrastructure that runs Search and Gmail, a strong engineering reputation, and the money to compete on price.

## My view

I think this is good news mainly because it creates real competition. When Amazon was nearly alone, it set the prices and the shape of the product. Now a second large company with its own network and data centres is offering comparable virtual machines and cutting prices on the first day. Whether Google can catch Amazon is unclear; AWS has years of head start and a huge customer base. But customers win either way, because every price cut from one side will push the other.

## Afterwards

Google's early cloud revenue remained a fraction of Amazon's; AWS reported $4.6 billion in revenue for 2014.

**Sources:** [Google Compute Engine is now Generally Available with expanded OS support, transparent maintenance, and lower prices (Google Developers Blog)](https://developers.googleblog.com/google-compute-engine-is-now-generally-available-with-expanded-os-support-transparent-maintenance-and-lower-prices/), [Ushering in the next generation of computing at Google I/O (Google Developers Blog)](https://developers.googleblog.com/ushering-in-the-next-generation-of-computing-at-google-io/), [AWS reveals US$5b annual revenue for first time (iTnews)](https://www.itnews.com.au/news/aws-reveals-us5b-annual-revenue-for-first-time-403105)
