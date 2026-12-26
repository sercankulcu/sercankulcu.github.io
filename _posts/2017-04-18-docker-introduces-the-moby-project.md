---
title: Docker Introduces the Moby Project
excerpt: "Docker's 2017 Moby announcement: modular container components, the CE and EE rebrand, the contributor backlash and Kubernetes' growing dominance."
date: 2017-04-18
permalink: /posts/2017/04/docker-introduces-the-moby-project/
tags:
  - cloud
  - software
  - distributed-systems
---

At DockerCon 2017 in Austin, Texas, Docker founder and CTO Solomon Hykes announced the Moby Project today, April 18, 2017. Moby is an open framework of components from which container systems, including Docker itself, can be assembled. At the same moment, the main `docker/docker` repository on GitHub was renamed `moby/moby`.

## What Moby is

Over four years Docker has grown from one program into many parts. Moby collects them as separate building blocks:

- **containerd**, the container runtime that manages the life of containers on a host, which Docker donated to the Cloud Native Computing Foundation (CNCF) in March;
- **runc**, the low-level runtime that actually starts a container, which Docker gave to the Open Container Initiative (OCI) when it was founded in June 2015;
- **LinuxKit**, announced at the same conference, a toolkit for building small, immutable Linux systems that run everything in containers;
- **SwarmKit**, the orchestration library behind Docker's swarm mode, along with smaller pieces such as HyperKit, VPNKit and InfraKit, and libraries for building, logging, volumes and networking.

Docker's announcement uses two comparisons: Moby is a "Lego set" of container components, and it works like the car industry, where the same assemblies are reused to build very different cars. Docker says Moby is meant for system builders, not application developers. Moby is the open upstream where the parts are developed and anyone can assemble their own system. Docker, the product, is one assembly of those parts, made by Docker Inc.

The product side had already changed on March 2, when Docker split its offering into Docker CE (Community Edition, free) and Docker EE (Enterprise Edition, the paid version formerly called Docker CS). Moby completes that separation on the open-source side.

## Why contributors are unhappy

The first reaction from the community has been mostly confused and partly angry. Thousands of people contributed to `docker/docker` believing they were improving the tool they use every day. Overnight, the repository has a new name, the word "Docker" now refers to a company product, and the place where the open-source work happens has a name few had heard of a day earlier. Links in blog posts, issues and build scripts point to the old name, even if GitHub redirects them.

Docker's reassurance is that nothing changes for users: Docker CE stays free and is built from Moby, and `docker run`, `docker build` and `docker push` work exactly as before. That is true. But the change was announced, not discussed, and for a project that depends on outside contributors, the way a decision is made matters almost as much as the decision.

## The bigger picture

Moby also reflects the state of the container world in 2017. The OCI is close to finishing version 1.0 of its image and runtime specifications, which will let any compliant runtime run any compliant image. Other runtimes are appearing, such as CRI-O from Red Hat, built specifically for Kubernetes. Registries are now offered by Google, Amazon and Microsoft as well as Docker Hub.

Orchestration is the sharpest competition. Kubernetes, started by Google and now under the CNCF, has strong momentum, and Kubernetes 1.5 in December added a Container Runtime Interface so that it can work with runtimes other than Docker. Docker's own answer, swarm mode, built into Docker since version 1.12 last July, is simpler to set up but has a smaller ecosystem. Splitting Docker into parts lets those parts be used inside other systems, including Kubernetes, and that may be part of the reason for the move.

My view: technically, Moby makes sense. A container platform made of replaceable parts with clear boundaries is better engineering than one large daemon, and it fits where the industry is going. The communication was poor, though, and the renamed repository will confuse people for years. Docker invented the modern container workflow. Whether it will still control how containers are run in production is a question this announcement does not answer.

## Afterwards

The OCI image spec v1.0 and runtime spec v1.0 were both released in July 2017. At DockerCon Europe in October 2017, Docker acknowledged Kubernetes's dominance by announcing native Kubernetes integration into Docker CE and Docker EE, a significant strategic pivot from promoting Swarm as the default orchestrator. Google announced its sandboxed runtime gVisor in 2018, and image builders such as Docker's own BuildKit, Kaniko (Google), and Buildah (Red Hat) appeared. Harbor became a CNCF project. In the longer term, production Kubernetes clusters moved away from the Docker daemon and used containerd directly, through the CRI interface that Kubernetes 1.5 (December 2016) had introduced; Kubernetes removed its built-in Docker support in version 1.24, in May 2022.

**Sources:** [Introducing Moby Project (Docker blog)](https://www.docker.com/blog/introducing-the-moby-project/), [Docker Debuts Enterprise Edition (eWeek)](https://www.eweek.com/enterprise-apps/docker-debuts-enterprise-edition-to-advance-container-deployments/), [Dockershim Removal FAQ (Kubernetes)](https://kubernetes.io/blog/2022/02/17/dockershim-faq)
