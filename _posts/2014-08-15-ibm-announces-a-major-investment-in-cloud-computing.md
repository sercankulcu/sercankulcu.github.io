---
title: IBM Announces a Major Investment in Cloud Computing
excerpt: "IBM's $1.2 billion cloud investment: SoftLayer's bare-metal servers, Bluemix and a hybrid cloud strategy aimed at enterprises with legacy systems."
date: 2014-08-15
permalink: /posts/2014/08/ibm-announces-a-major-investment-in-cloud-computing/
tags:
  - cloud
  - software
  - distributed-systems
---

This week IBM opened a SoftLayer data center in Markham, just outside Toronto, its first in Canada. On its own that is a small piece of news. It matters as a progress report: it is the latest step in the $1.2 billion cloud plan IBM announced in January, and it shows that the plan is turning into buildings and servers rather than staying a press release. Hong Kong came online in June and London in July, and Melbourne and Washington, D.C. are due next. Seven months in, it is a good moment to look at what IBM is building and why.

IBM is not the first name people think of when they hear "cloud". In 2014 that name is Amazon. IBM's bet is that large companies will not move to the cloud the way startups do, and that someone has to build the bridge between their old systems and the new ones.

### The plan, seven months in

The money goes mainly into SoftLayer, the hosting company IBM bought in 2013 for about $2 billion. SoftLayer was founded in 2005 and had 13 data centers when IBM bought it. The January plan was to add 15 more this year, in places such as London, Hong Kong, Toronto, Mexico City, Dallas, Washington D.C., China, Japan and India, reaching 40 cloud data centers in 15 countries. London alone has room for more than 15,000 physical servers. Toronto was already taking orders in its first days, which says something about how standardized SoftLayer's sites are.

For enterprise customers, the map itself is the product. Many banks and public bodies must keep data inside their own country. A Canadian bank that could not put customer records in a Dallas data center, however good the service, can now keep them in Ontario.

On top of this infrastructure sits Bluemix, IBM's Platform-as-a-Service, shown in February and generally available since the end of June. It is built on Cloud Foundry, an open-source platform, and a developer can push an application in Java, Node.js, Ruby or Python and let IBM run it. Around the runtimes there is a catalog of services, some new, such as the Cloudant database IBM bought in early 2014, and some that connect to products IBM customers already own, such as DB2, WebSphere and MQ.

### Why bare metal matters

SoftLayer's most interesting feature is the bare-metal server. On Amazon Web Services or Google's cloud, almost every workload runs inside a virtual machine. A hypervisor sits between the customer and the hardware, and several customers share the same physical machine.

SoftLayer can give you a whole physical server through the same web portal and API it uses for virtual machines. The operating system runs directly on the hardware. You get the performance of a dedicated server: no hypervisor overhead, steady memory bandwidth, direct disk access, and no noisy neighbors. You still get cloud-style provisioning and hourly or monthly billing.

This matters for large databases such as Oracle or SAP HANA, for high-performance computing, and for workloads where regulators are unhappy with shared hardware. SoftLayer also runs a private network between all its data centers, so traffic between regions does not have to cross the public internet.

### The hybrid argument

A large bank or insurer cannot simply move to the cloud. It has decades of investment in mainframes, middleware and custom applications. What it needs is a way to connect those systems to new cloud workloads, with secure networking, a single identity system and monitoring that covers both sides. IBM calls this hybrid cloud.

Amazon's approach is different. It wins new projects and new developers first and waits for the old systems to follow. IBM's advantage is that it already sits at the table with these customers. Many of the CIOs it talks to about cloud are also negotiating mainframe and software contracts with IBM.

### My view

I think the hybrid story is the right one for IBM, because it matches what its customers actually have. The open question is speed. Amazon cuts prices and adds services every few months, and developers choose tools by how easy they are to start with, not by who owns the mainframe. Bluemix is a good sign that IBM understands this. Whether a company of IBM's size can move at Amazon's pace is something we will only know in a few years.

## Afterwards

Bluemix later became IBM Cloud. For the full year 2014, IBM reported cloud revenue of about $7 billion, though the definition included hybrid cloud managed services and software licenses hosted by customers, not only public cloud infrastructure. In 2018, IBM agreed to buy Red Hat for $34 billion, which added enterprise Linux and Kubernetes (OpenShift) to IBM's hybrid cloud portfolio; the logic in 2014 was the same, but the tools were still being assembled.

**Sources:** [IBM pumps $1.2 billion into global cloud data centers (PCWorld)](https://www.pcworld.com/article/443421/ibm-pumps-12-billion-into-global-cloud-data-centers.html), [IBM commits $1.2 billion to cloud, adding 15 global data centers (Data Center Knowledge)](https://datacenterknowledge.com/cloud/ibm-commits-1-2-billion-to-cloud-adding-15-global-data-centers), [IBM opens SoftLayer data center in Toronto, Canada (Data Center Knowledge, August 2014)](https://www.datacenterknowledge.com/operations-and-management/ibm-opens-softlayer-data-center-in-toronto-canada)
