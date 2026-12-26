---
title: Google Announces Kubernetes Is Graduating at the CNCF
excerpt: "Kubernetes became the first CNCF graduated project in March 2018: what graduation required, the cloud providers' managed offerings, and the ecosystem."
date: 2018-03-15
permalink: /posts/2018/03/google-announces-kubernetes-is-graduating-at-the-cncf/
tags:
  - cloud
  - software
  - distributed-systems
---

On March 6, 2018, the Cloud Native Computing Foundation announced that Kubernetes is its first graduated project. "Graduation" sounds like a ceremony, and in a sense it is. But it also marks the end of a question that has hung over Kubernetes since 2014: is this a Google product with an open-source licence, or a shared piece of infrastructure that nobody owns?

## How Kubernetes got here

Google released Kubernetes as open source in 2014, building on what it had learned from Borg, its internal system for running containers across huge clusters. Kubernetes 1.0 was announced on July 21, 2015, at OSCON in Portland. At the same event Google said it would hand the project to a new foundation, the CNCF, under the Linux Foundation.

That decision was strategic. Companies such as Red Hat, Microsoft and IBM were unlikely to invest heavily in a project that Google could steer alone. Putting the trademark and governance in a neutral foundation made it safe for competitors to contribute. Kubernetes became the CNCF's first project, accepted a little over two years ago, and has spent that time in the "incubating" stage.

## What graduation required

The CNCF's graduation criteria are about the project's health more than its code. A project must show broad adoption, a documented governance process, and committers from more than one organisation. Kubernetes adopted the CNCF Code of Conduct, set up its own Steering Committee, and earned a Core Infrastructure Initiative Best Practices Badge, a checklist of secure development practices, back in August 2016. The final step is a vote by the CNCF's Technical Oversight Committee, which needs a two-thirds majority.

The CNCF's announcement lists production users including Uber, Bloomberg, BlackRock, The New York Times, Lyft, eBay and Goldman Sachs, and cites a RedMonk finding that 71 percent of the Fortune 100 use containers and more than half of them use Kubernetes to orchestrate them.

## The orchestration fight is over

Two years ago, it was not obvious that Kubernetes would win. Docker had its own orchestrator, Docker Swarm, built into the Docker engine, and Mesos with Marathon was popular at large companies. In October 2017, at DockerCon Europe, Docker announced that it would ship Kubernetes alongside Swarm in its own products. That was effectively an admission of how the market had moved.

The cloud providers have moved the same way. Google's managed service, GKE, has been generally available since 2015. Microsoft opened a preview of AKS, its managed Kubernetes service, in October 2017, and Amazon announced EKS at re:Invent in November 2017; both are still in preview. In January, Red Hat agreed to buy CoreOS, another major Kubernetes contributor, to strengthen its OpenShift platform, which is itself built on Kubernetes.

## Why the model works

Kubernetes's core idea is declarative. Instead of writing scripts that say "start three copies of this program on these machines," you write a description, usually in YAML, of the state you want: three replicas of this container, reachable behind this service, with this configuration and this storage. Controllers then run in a loop, comparing the actual state of the cluster with the declared state and fixing the difference. If a machine dies, the controller notices that only two replicas are running and starts a third elsewhere.

This is simple to describe and hard to build, and it is why Kubernetes has become a common language across clouds. A Deployment written for GKE should run on AKS or on a cluster in a company's own data centre with few changes.

## What graduation does and does not mean

For companies choosing infrastructure, graduation is a useful signal. It says no single vendor controls the project, that its governance is written down, and that it follows a basic set of security practices. It does not mean Kubernetes is easy. Running a cluster well still requires real skill, and the project is large and young enough that serious bugs will be found.

My view is that the governance story is as important as the technology. Many good tools have died because one company lost interest. Kubernetes now has a better chance of outliving any single sponsor, including Google.

## Afterwards

Amazon EKS and Azure AKS both reached general availability in June 2018, so all three major cloud providers offered managed Kubernetes in the same year as graduation. In August 2018, Prometheus, the monitoring system originally developed at SoundCloud, also graduated. In December 2018, a critical vulnerability in Kubernetes's API server proxy (CVE-2018-1002105, CVSS 9.8) allowed privilege escalation and showed how much security review such infrastructure needs. Over the following years Envoy (2018), Fluentd, Jaeger and Vitess (2019) and Rook (2020) also graduated, and by the end of 2021 the CNCF hosted 120 projects, many of them built around Kubernetes.

**Sources:** [Cloud Native Computing Foundation Announces Kubernetes as First Graduated Project (CNCF)](https://www.cncf.io/announcements/2018/03/06/cloud-native-computing-foundation-announces-kubernetes-first-graduated-project/), [Prometheus graduates (CNCF, 9 August 2018)](https://www.cncf.io/announcements/2018/08/09/prometheus-graduates/), [CNCF Annual Report 2021](https://www.cncf.io/reports/cncf-annual-report-2021/)
