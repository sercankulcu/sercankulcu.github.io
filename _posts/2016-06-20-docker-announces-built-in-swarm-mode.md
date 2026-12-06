---
title: Docker Announces Built-In Swarm Mode
excerpt: "Docker Engine 1.12 built Swarm orchestration in, using Raft and mutual TLS, then lost the 2016 container race to Kubernetes."
date: 2016-06-20
permalink: /posts/2016/06/docker-announces-built-in-swarm-mode/
tags:
  - docker
  - distributed-systems
  - software
  - computing-history
---

At DockerCon in Seattle today, Docker announced that orchestration is moving into Docker Engine itself. Version 1.12, available now as a release candidate and planned for general availability in July, includes a "swarm mode": a set of machines running Docker can form a cluster and run services across it, with no extra software to install.

## What changes

Docker already had a clustering tool called Docker Swarm, first shown in late 2014. It ran as a separate component and needed an external key-value store, such as etcd, Consul or ZooKeeper, to keep cluster state. TLS certificates between nodes had to be managed by hand. For a team that only wanted to run containers on a few hosts, that was a lot of moving parts.

In 1.12 all of this is built in. `docker swarm init` turns one machine into a manager, other machines join it, and `docker service create` starts a service on the cluster. In the keynote demo a small cluster was set up in a few commands.

## How it works

- **Consensus.** Manager nodes use the Raft consensus algorithm to agree on the state of the cluster: which services exist, how many replicas each should have, which nodes are healthy. With n managers, the cluster tolerates floor((n − 1) / 2) manager failures, so three managers survive one failure and five survive two. Raft's store is inside the engine; no etcd is needed.
- **Desired state.** Services are declarative. `docker service create --replicas 3 my-image` says "keep three copies running". If a container or a whole node dies, the managers notice and start replacements elsewhere. Scaling is one command, and rolling updates replace containers a few at a time with a delay between batches.
- **Networking.** Overlay networks use VXLAN to connect containers on different hosts as if they were on one network. A "routing mesh" built on the kernel's IPVS load balancer means a published port answers on every node, and the request is forwarded to a healthy container wherever it runs. Services find each other by name through built-in DNS.
- **Security by default.** Nodes talk to each other over mutual TLS. The managers act as a certificate authority, issue certificates to nodes when they join and rotate them automatically.

The same keynote also opened the Docker for Mac and Docker for Windows betas to everyone.

## The competition

Docker is not alone in this space. Kubernetes, which came out of Google and joined the Cloud Native Computing Foundation in March, has strong momentum and a large community. Apache Mesos, with Mesosphere's Marathon on top, runs some very large deployments. HashiCorp offers Nomad. Docker's advantage is familiarity: millions of developers already type `docker run`, and swarm mode lets them go to a cluster with almost no new concepts.

## My view

For small teams, this is attractive. A cluster with encryption, service discovery and load balancing in three commands is far easier than anything that existed a year ago. I am less sure that putting orchestration inside the engine is the right design. The engine becomes larger, every user gets the orchestration code whether they want it or not, and tools like Kubernetes, which use Docker only to run containers, now sit on top of an engine that competes with them. Simplicity is a strong argument, but so is a clean separation between running a container and managing a cluster. Which argument wins will depend less on the technology than on where the large users decide to go.

## Afterwards

Kubernetes 1.3 was released in early July 2016, and Docker Engine 1.12 shipped with swarm mode on July 28, 2016. Despite Docker's head start in familiarity, Kubernetes gained production adoption faster, helped by managed services such as Google's GKE, AWS EKS (launched June 2018) and Azure AKS. A CNCF survey in 2019 reported that 78% of respondents were using Kubernetes in production. In November 2019, Docker Inc. sold its enterprise business, including Docker Engine - Enterprise and the commercial Swarm product, to Mirantis, and kept Docker Desktop and Docker Hub.

**Sources:** [Docker 1.12: Now with Built-in Orchestration](https://www.docker.com/blog/docker-1-12-built-in-orchestration/), [Docker Engine release notes](https://docs.docker.com/engine/release-notes/prior-releases/), [Kubernetes 1.3: Bridging Cloud Native and Enterprise Workloads](https://kubernetes.io/blog/2016/07/kubernetes-1-3-bridging-cloud-native-and-enterprise-workloads/)
