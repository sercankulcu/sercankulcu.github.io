---
title: AWS Announces Graviton3
excerpt: "AWS's Graviton3 Arm server processor, announced at re:Invent 2021, and why Google and Microsoft also design their own cloud chips."
date: 2021-12-01
permalink: /posts/2021/12/aws-announces-graviton3/
redirect_from:
  - /posts/2021/11/aws-announces-graviton3/
tags:
  - technology
  - computing-history
  - history
---

Amazon Web Services announced Graviton3 on November 30, 2021, at its re:Invent conference in Las Vegas. It is the third generation of AWS's own Arm-based server processor, and it is available for now only in preview, inside a new instance family called C7g. Three years ago a cloud provider designing its own CPU sounded like an experiment. With Graviton3 it looks like a long-term plan.

## What AWS announced

Graviton3 has 64 cores. AWS has not named the Arm design behind them, but the new features point to Neoverse V1, a more powerful core than the Neoverse N1 used in Graviton2. Compared with Graviton2, AWS claims up to 25% better compute performance, up to twice the floating-point performance, twice the speed for cryptographic work, and up to three times better performance for machine learning inference. The machine learning gain comes mainly from wider vector units (Arm's Scalable Vector Extension) and support for the bfloat16 number format, which many neural networks use.

The memory system also changes. C7g is the first cloud instance type to use DDR5 memory, which AWS says gives about 50% more memory bandwidth than the DDR4 in Graviton2 instances. For many server programs this matters as much as core speed, because cores spend a lot of time waiting for data. AWS also says Graviton3 uses up to 60% less energy than comparable EC2 instances for the same performance.

These are vendor numbers from the launch keynote, measured on workloads AWS chose. Independent benchmarks will come only when the instances leave preview.

## How AWS got here

The story starts in 2015, when Amazon bought Annapurna Labs, an Israeli chip design company. Annapurna first built the Nitro cards that move networking, storage and security work off the main CPU in AWS servers. The first Graviton, announced at re:Invent 2018, used 16 off-the-shelf Arm Cortex-A72 cores. It was slow compared with Intel's Xeon, but it proved that AWS could design and deploy its own server chip.

Graviton2, announced in December 2019 and generally available in 2020, was the real turning point. With 64 Neoverse N1 cores it was competitive with x86 servers, and AWS priced its instances about 20% below comparable x86 instances while claiming up to 40% better price-performance. Customers such as Formula 1, Honeycomb and Snap have described moving workloads to it, and AWS now offers Graviton2 options in its managed database and caching services as well.

## Why build your own CPU

Intel's Xeon and AMD's EPYC processors are designed for a wide market: banks, universities, telecom companies, cloud providers. A cloud provider has a narrower and very well measured workload. It knows how many web servers, databases, containers and batch jobs it runs, and it can design a chip around that mix. It can also choose its own trade-offs between core count, power and cost, instead of paying for features its customers rarely use.

There is a business reason as well. Every Graviton server is one fewer server bought from Intel or AMD, and a cheaper option inside AWS keeps price-sensitive customers from moving elsewhere. AWS is not alone in this direction. Google has used its own TPU chips for machine learning since 2015, and Apple's M1 laptops, released in November 2020, convinced many people that Arm cores could compete with x86 at the high end.

## The costs for customers

Moving to Graviton is not free. Software compiled for x86 must be rebuilt for Arm. For programs in Java, Python, Node.js or Go this is often easy, because the runtime or compiler already supports Arm. It gets harder with native libraries, old binary-only dependencies, or container images built for only one architecture. Teams need multi-architecture builds and tests, at least during the transition.

There is also lock-in. An x86 server design runs in every cloud and in your own data center. Graviton exists only inside AWS. Code that is portable across Arm and x86 is fine, but cost models and capacity plans built around Graviton instances will not move to another provider.

## My view

I find Graviton3 more interesting as a sign than as a chip. The main cloud provider is now designing processors on a regular schedule, with real changes in each generation, and the gains it claims come as much from memory bandwidth and vector units as from raw core speed. For developers the practical lesson is to make Arm builds part of normal CI now, because the cheapest instance in the catalog is increasingly likely to be an Arm one. For Intel and AMD, one of their biggest customers is becoming a competitor.

## Afterwards

In May 2022, Graviton3 EC2 instances launched as the C7g family, with instance sizes from c7g.medium (1 vCPU, 2 GB RAM) to c7g.16xlarge (64 vCPUs, 128 GB RAM). Microsoft Azure announced Cobalt (based on Neoverse N2) in November 2023. Graviton4 (Neoverse V2, 96 cores), announced at re:Invent 2023, continued the cadence. Google announced its general compute Arm chip, Axion (based on Neoverse V2), in 2024.

**Sources:** [Join the Preview – Amazon EC2 C7g Instances Powered by New AWS Graviton3 Processors](https://aws.amazon.com/blogs/aws/join-the-preview-amazon-ec2-c7g-instances-powered-by-new-aws-graviton3-processors/), [AWS Graviton Processors](https://aws.amazon.com/ec2/graviton/), [Tensor Processing Unit (Wikipedia)](https://en.wikipedia.org/wiki/Tensor_Processing_Unit), [AWS announces three new Amazon EC2 instances powered by AWS-designed chips](https://press.aboutamazon.com/2021/11/aws-announces-three-new-amazon-ec2-instances-powered-by-aws-designed-chips)
