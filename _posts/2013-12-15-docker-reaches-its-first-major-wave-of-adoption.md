---
title: Docker Reaches Its First Major Wave of Adoption
excerpt: "How Docker turned Linux namespaces and cgroups into images, a Dockerfile and a public image registry, and won backing from Red Hat and Google by late 2013."
date: 2013-12-15
permalink: /posts/2013/12/docker-reaches-its-first-major-wave-of-adoption/
tags:
  - cloud
  - software
  - distributed-systems
---

Nine months ago Docker was a five-minute lightning talk. Solomon Hykes presented it at PyCon US in March 2013 as an internal tool from dotCloud, a small platform-as-a-service company, and released it as open source. Infrastructure tools rarely spread this fast. By December, Red Hat, Google and a long list of individual developers have adopted it, dotCloud has renamed itself Docker Inc. (in October), and the project has not yet reached version 1.0.

## A year in a few steps

The first big signal came on September 19, when Red Hat and dotCloud announced a technical collaboration. Docker would be packaged for Fedora and integrated with Red Hat's OpenShift platform. At the time Docker did not even run properly on Red Hat-based systems, because it depended on AUFS, a union file system that Red Hat's kernels did not include. Part of the agreement was to fix that with a storage backend based on device-mapper thin provisioning.

That work arrived in Docker 0.7 at the end of November, which introduced pluggable storage drivers and, with them, support for the major Linux distributions rather than mainly Ubuntu. A few days later, on December 2, Google made Compute Engine generally available and named Docker among the software customers could now run on it, alongside custom kernels and CoreOS. Docker's documentation already has a page on installing it on Google's cloud.

## What Docker actually added

Very little of Docker is new at the kernel level. Linux namespaces isolate what a process can see: its process IDs, network interfaces, mount points, hostname and inter-process communication. They arrived in pieces over many years, starting with mount namespaces in 2002, and the last major one, user namespaces, was only completed in kernel 3.8 this February. Control groups (cgroups), merged in kernel 2.6.24 in early 2008, limit and account for a group of processes' CPU, memory and disk I/O. LXC has combined these features since 2008, but setting up a container by hand still means writing configuration files and knowing the kernel well.

Docker's contribution was the layer on top. A Dockerfile describes how to build an image step by step. Each step becomes a read-only layer in a union file system, so ten containers built on the same Ubuntu base share one copy of it on disk. A public registry, the Docker index, lets anyone push an image and anyone else pull it. In practice the whole workflow fits in four commands: `docker build`, `docker push`, `docker pull` and `docker run`. The result is an artifact that carries an application together with its Linux userspace — the right glibc, the right Python, the right system libraries — and starts in under a second because there is no guest operating system to boot.

## What is still missing

The current excitement should not hide how young the project is. Docker's own documentation warns against using it in production. The daemon runs as root, and containers share the host kernel, so a kernel bug is a path from one container to all of them; a virtual machine still gives a stronger boundary. Docker runs only on Linux; on a Mac it needs a Linux virtual machine underneath. And Docker manages containers on one host. Running hundreds of them across a cluster, with networking between machines, is a problem nobody has packaged as neatly yet.

My view is that the format matters more than the tool. If images built this way become the normal unit for shipping server software, the tools around them — schedulers, registries, monitoring — will follow, whether or not dotCloud's own code is the one that wins.

## Afterwards

In 2014, Amazon Web Services followed with Docker support on EC2 and Elastic Beanstalk. Docker 1.0 (“production ready”) shipped June 9, 2014, by which point Docker Hub hosted over 14,000 packaged applications and the Docker community had driven development far beyond what dotCloud had originally built. The container image format Docker established, layered union filesystem snapshots with a manifest, became the basis for the image specification of the Open Container Initiative (OCI), which was founded in 2015 and released version 1.0 in July 2017.

**Sources:** [Red Hat and dotCloud Collaborate on Docker (Red Hat, September 2013)](https://www.redhat.com/en/about/press-releases/red-hat-and-dotcloud-collaborate-on-docker-to-bring-next-generation-linux-container-enhancements-to-openshift), [Google Compute Engine is now Generally Available (Google Developers Blog)](https://developers.googleblog.com/google-compute-engine-is-now-generally-available-with-expanded-os-support-transparent-maintenance-and-lower-prices/), [Docker and Red Hat Expand Collaboration Around Container Technologies](https://www.redhat.com/en/about/press-releases/docker-and-red-hat-expand-collaboration-around-container-technologies), [Docker milestone release (The Register)](https://www.theregister.com/software/2014/06/10/docker-blasts-into-10-throwing-dust-onto-traditional-hypervisors/594689), [Open Container Initiative Releases v1.0 of Container Standards (Linux Foundation)](https://www.linuxfoundation.org/press/press-release/open-container-initiative-oci-releases-v1-0-of-container-standards)
