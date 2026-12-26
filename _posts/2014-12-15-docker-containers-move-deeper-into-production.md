---
title: Docker Containers Move Deeper Into Production
excerpt: "Docker by December 2014: image layers, namespaces and cgroups, the production gaps in networking and secrets, and the tools that answer them."
date: 2014-12-15
permalink: /posts/2014/12/docker-containers-move-deeper-into-production/
tags:
  - cloud
  - software
  - computing-history
---

Less than two years ago, Docker was an internal tool at a small hosting company called dotCloud, which open-sourced it in March 2013. This month the question people ask is no longer "what is Docker?" but "how do we run it in production?" A lot happened in 2014 to make that change.

### A year of fast growth

Docker 1.0 came out in June 2014 at the first DockerCon. It was the first release the company called ready for production, and it came with Docker Hub, a public registry for sharing images. In the autumn the big players followed. Microsoft announced in October that it would bring Docker containers to Windows Server. In November, Google opened an alpha of Google Container Engine, built on Kubernetes, the orchestration system Google had open-sourced in June. Later that month Amazon announced EC2 Container Service (ECS) in preview at its re:Invent conference.

Docker itself keeps moving. At DockerCon Europe in Amsterdam on December 4, the company announced three new tools: Machine for creating Docker hosts, Swarm for clustering them, and Compose for describing multi-container applications. Docker 1.4, released on December 11, added an experimental storage driver for OverlayFS, which has just entered the mainline Linux kernel in version 3.18.

### What a container really is

Nothing in Docker is new at the kernel level. A container is an ordinary Linux process with two kinds of fences around it. Namespaces (PID, network, IPC, mount and UTS) give the process its own view of the system, so it sees only its own processes, network interfaces and file tree. Control groups (cgroups) limit how much CPU, memory and I/O it can use. LXC used the same mechanisms years ago, and OpenVZ did something similar with its own patched kernel.

What Docker added was a simple tool chain and a good image format. An image is a stack of read-only layers, and each instruction in a Dockerfile creates a new layer. Images built on the same base, such as ubuntu:14.04, share those layers on disk and in the registry. Ten services built on one base image do not need ten copies of Ubuntu. When a container runs, a thin writable layer sits on top. This is why containers start in a second and why pulling an updated image is usually fast.

### The gaps in production

Running one container on a laptop is easy. Running hundreds across a cluster shows what Docker does not yet do:

- **Networking across hosts.** Containers on different machines cannot talk to each other without manual work. Projects such as Weave and CoreOS's Flannel have appeared this year to build overlay networks.
- **Service discovery.** A container can be restarted on another host with another IP address and port. Docker offers no built-in way to find it again, so teams use tools like etcd or Consul.
- **Secrets.** Passwords and API keys are usually passed as environment variables, which then show up in the output of `docker inspect`.
- **Health.** A restart policy can bring back a crashed container, but Docker cannot tell whether the application inside is actually ready to serve requests.
- **Scheduling.** Someone has to decide which container runs on which machine.

These gaps are where the orchestration tools come in. Apache Mesos, which started as a research project at UC Berkeley and now runs large clusters at Twitter and Airbnb, can schedule containers through frameworks such as Marathon. Kubernetes brings ideas from Google's internal cluster systems. Swarm is Docker's own answer. There is also some tension in the community: on December 1, CoreOS announced Rocket, its own container runtime, arguing that Docker is becoming too large a platform.

### My view

I think containers are here to stay. The kernel features are solid, and the image format solves a real problem: "it works on my machine" becomes "it works in this image". But I would be careful with large production systems today. The orchestration layer is young, there are three or four competing answers, and the one that wins will shape how we deploy software for years. For a small team, a few containers managed with simple scripts are fine. For a large one, it may be wise to wait a year and see which scheduler survives.

The [Operating Systems course](/teaching/operating-systems/?lang=en) covers the process isolation and resource limits that containers build on.

## Afterwards

Google Container Engine was renamed Google Kubernetes Engine in November 2017. Kubernetes emerged as the dominant orchestration solution by 2017.

**Sources:** [Docker 1.0 Released at DockerCon (InfoQ)](https://www.infoq.com/news/2014/06/docker_1.0), [Unleashing Containers and Kubernetes with Google Container Engine (Google Cloud Platform Blog)](https://cloudplatform.googleblog.com/2014/11/unleashing-containers-and-kubernetes-with-google-compute-engine.html), [Docker 1.4.0 and 1.3.3 released (InfoQ)](https://www.infoq.com/news/2014/12/docker-1.4.0-1.3.3/), [Introducing Certified Kubernetes and Google Kubernetes Engine (Google Cloud Blog)](https://cloud.google.com/blog/products/gcp/introducing-certified-kubernetes-and-google-kubernetes-engine)
