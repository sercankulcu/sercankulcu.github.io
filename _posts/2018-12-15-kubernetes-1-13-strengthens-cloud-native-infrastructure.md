---
title: Kubernetes 1.13 Strengthens Cloud-Native Infrastructure
excerpt: "Kubernetes 1.13 made kubeadm and the Container Storage Interface generally available, as Kubernetes became the dominant container orchestrator in 2018."
date: 2018-12-15
permalink: /posts/2018/12/kubernetes-1-13-strengthens-cloud-native-infrastructure/
tags:
  - cloud
  - software
  - distributed-systems
---

Kubernetes 1.13 came out on December 3, 2018, the fourth and last release of the year. It had no big new feature to put on a poster. What it did was finish things. Three pieces that people had been using in alpha or beta for a long time became the stable, default way of doing the job: kubeadm for building a cluster, the Container Storage Interface (CSI) for connecting storage, and CoreDNS for name resolution inside the cluster.

That sounds boring, and in a way it is. But for a system that companies now run in production, boring is exactly what you want.

## kubeadm: a standard way to build a cluster

A Kubernetes cluster is not one program. It is etcd (the key-value store that holds the cluster state), the API server, the scheduler, the controller manager, and an agent called the kubelet on every machine. All of these need certificates, configuration files and the right start-up order.

Before kubeadm, you had two choices. You could use an installer such as kops, Rancher or OpenShift, each of which made its own decisions about networking and storage. Or you could follow long guides and set up every component by hand as a system service. Many people learned Kubernetes the hard way because there was no easy middle way.

kubeadm, which first appeared as an alpha in late 2016, gives that middle way. `kubeadm init` sets up a control-plane node, and `kubeadm join` adds a worker to it. It does not try to create machines or choose a network plugin for you; it only does the bootstrapping part, and does it the same way everywhere. With 1.13 it became generally available (GA), which means installers and distributions can now build on it as a stable interface instead of writing their own bootstrapping code.

## CSI: storage drivers leave the core

The second change is more important in the long run. Until now, drivers for AWS EBS, GCE persistent disks, Azure Disk, Ceph RBD, NFS and others lived inside the Kubernetes source tree and were shipped in the Kubernetes binaries. A bug in one storage driver meant waiting for a new Kubernetes release. Every new storage vendor also had to get code merged into the core project, which did not scale.

CSI fixes this with a clear contract. It is a gRPC API between the container orchestrator and a storage plugin. The vendor writes a driver that runs as ordinary Kubernetes workloads (usually a DaemonSet and a Deployment), and Kubernetes talks to it through the API. CSI arrived as alpha in Kubernetes 1.9 in December 2017 and now, a year later, it is GA. Vendors such as NetApp, Pure Storage, Dell EMC and Portworx can ship and fix their drivers on their own schedule. It is the same idea as moving drivers out of an operating system kernel into separate modules.

## CoreDNS becomes the default

The third change is smaller. CoreDNS, a CNCF project written in Go, replaces kube-dns as the default cluster DNS server. kube-dns used several containers working together; CoreDNS is a single program configured with a simple file (the Corefile) and extended with plugins. For most users this is invisible, which is how DNS should be.

## Where Kubernetes stands at the end of 2018

The more interesting story is around the release. Kubernetes 1.0 shipped on July 21, 2015, based on ideas from Google's internal Borg and Omega systems. Three and a half years later, the question "which orchestrator?" is mostly answered. Docker Swarm and Mesos still have users, but new projects pick Kubernetes.

The clearest sign is that all three big cloud providers now sell it as a managed service. Google has had GKE for years, and in June 2018 both Amazon EKS and Azure AKS became generally available. The cloud provider runs the control plane; the customer runs only the worker nodes. Helm, the package manager for Kubernetes, is widely used to install third-party software onto clusters, although its server-side component, Tiller, runs inside the cluster with very broad permissions, which worries security-minded teams.

My view: 1.13 is the kind of release that shows a project growing up. When the core team spends a cycle moving drivers out of the core and freezing interfaces, it is saying that Kubernetes should be a stable platform that others build on, not a product that has to contain everything. That is the right direction, even if it makes for a quiet changelog.

## Afterwards

Helm 3, released in November 2019, removed Tiller and with it the security concern described above.

**Sources:** [Kubernetes 1.13: Simplified Cluster Management with Kubeadm, Container Storage Interface (CSI), and CoreDNS as Default DNS are Now Generally Available (Kubernetes Blog)](https://kubernetes.io/blog/2018/12/03/kubernetes-1-13-release-announcement/)
