---
title: Google Announces Kubernetes
excerpt: "Kubernetes in 2014: its Borg roots, Pods, replication controllers and Services, the declarative control loop, and the CNCF donation that made it standard."
date: 2014-07-15
permalink: /posts/2014/07/google-announces-kubernetes/
tags:
  - cloud
  - software
  - distributed-systems
---

Five weeks ago, on June 10, 2014, Google announced Kubernetes at DockerCon: an open-source container manager, written in Go and released under the Apache 2.0 license. The name is Greek for "helmsman". Last Thursday, July 10, Microsoft, Red Hat, IBM, Docker, CoreOS, Mesosphere and SaltStack said they would join the project and contribute to it. For a codebase that is a few weeks old and clearly unfinished, that is a remarkable list.

## Why Google is doing this

Google has run almost everything in containers for years. In its announcement the company said it launches more than 2 billion container instances a week across its data centers, managed by internal systems it has never released. Kubernetes was started by Joe Beda, Brendan Burns and Craig McLuckie to bring those ideas to everyone else, and the people behind it are open that it draws on lessons from Google's internal cluster managers.

The timing follows Docker. Over the past year Docker has made it easy to build a container image and run it on one machine. It does not say what should happen when you have a hundred machines and a thousand containers: which container goes where, what happens when a machine dies, how one service finds another. Kubernetes is an answer to that question. There is also a business reason. If containers become the normal way to deploy software, Google wants the tooling to work well on Google Compute Engine, where it competes with a much larger Amazon.

## The main ideas

Kubernetes introduces a small vocabulary. A **Pod** is the smallest unit it schedules: one or more containers that always run together on the same machine and share an IP address and storage volumes. A web server and a helper that refreshes its content, for example, can live in one Pod. Every Pod gets its own IP address, so containers do not have to fight over ports on the host.

A **replication controller** keeps a given number of copies of a Pod running. If a machine fails and two copies disappear, the controller notices and starts two more elsewhere. A **Service** gives a set of Pods a stable address and spreads traffic across them, so clients do not need to know where the Pods are at any moment. **Labels**, simple key-value tags, tie these together: a Service or controller selects the Pods it is responsible for by label, not by name.

Behind this is a declarative model. You do not tell Kubernetes "start a container on machine 7". You tell it "five copies of this image should be running", and its controllers keep comparing that desired state with the actual state of the cluster and acting on the difference. Cluster state is stored in etcd, the distributed key-value store from CoreOS, and an agent called the kubelet runs on each machine to start and stop containers.

## How early it is

Kubernetes is at a very early stage. It runs best on Google Compute Engine, the command-line tool is basic, and much of the design is still being discussed in public on GitHub. It is also not alone. Apache Mesos already runs large clusters at companies such as Twitter, and its Marathon framework can start containers on them; CoreOS has its own scheduler called fleet, and Docker announced libswarm at the same conference. The July 10 announcement matters because it brings several of these camps toward one API instead of four.

My view is that the control-loop model is the most valuable part, more than any single feature. Failure recovery and scaling become the normal behavior of the system rather than scripts someone has to write and maintain. If the project can keep this many large companies working on the same code, it has a good chance of becoming the common layer for running containers.

## Afterwards

Replication controllers were later complemented by ReplicaSets and Deployments, which became the standard way to manage replicas and rolling updates. Google donated Kubernetes to the newly formed Cloud Native Computing Foundation (CNCF) in July 2015, when Kubernetes 1.0 was released. By 2018 Amazon EKS, Azure AKS, and Google GKE all offered managed Kubernetes services, making it the de-facto standard for deploying containerized applications at scale. Projects used alongside it, such as Helm for package management, Istio for service mesh, and Prometheus for monitoring, formed a broader cloud-native ecosystem, much of it hosted by the CNCF.

**Sources:** [An update on container support on Google Cloud Platform (Google Cloud Platform Blog)](https://cloudplatform.googleblog.com/2014/06/an-update-on-container-support-on-google-cloud-platform.html), [Welcome Microsoft, Red Hat, IBM, Docker and more to the Kubernetes community (Google Cloud Platform Blog)](https://cloudplatform.googleblog.com/2014/07/welcome-microsoft-redhat-ibm-docker-and-more-to-the-kubernetes-community.html), [As Kubernetes Hits 1.0, Google Donates Technology To Newly Formed Cloud Native Computing Foundation (TechCrunch)](https://techcrunch.com/2015/07/21/as-kubernetes-hits-1-0-google-donates-technology-to-newly-formed-cloud-native-computing-foundation-with-ibm-intel-twitter-and-others/), [10 Years of Kubernetes (kubernetes.io)](https://kubernetes.io/blog/2024/06/06/10-Years-of-Kubernetes/)
