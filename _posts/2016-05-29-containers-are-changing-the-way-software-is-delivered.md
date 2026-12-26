---
title: 'Containers Are Changing The Way Software Is Delivered'
excerpt: "What containers are and how they differ from virtual machines, with a minimal Dockerfile and the complexity containers move into orchestration and storage."
date: 2016-05-29
permalink: /posts/2016/05/containers-are-changing-the-way-software-is-delivered/
tags:
  - cloud
  - software
---

Suppose you have written a small web application in Python. It runs on your laptop. You copy it to the staging server and it stops at the first import, because the server has an older version of one library. You install the newer version, and now another program on the same server stops. By the evening the application runs, and nobody can say exactly what was changed to make it run.

Most of us have met some version of this. The program was fine, but it depended on a hundred things around it that nobody had written down. The idea behind containers is to write them down and to ship them together with the program. Docker appeared in public in March 2013 and reached version 1.0 in June 2014, and by now it is the usual way of doing this.

## The list, written down

For our application, the list can be as short as this:

```dockerfile
FROM python:3.5-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

It starts from an official Python image, which Docker fetches from its public registry, Docker Hub. It copies the list of libraries, installs them, copies the program, and says what to run when the container starts. `docker build` turns the file into an image, and `docker run` starts a container from it. The Dockerfile is kept beside the code, so a colleague or the test server can build the same environment without asking you what you did that evening.

At first sight the order looks clumsy. Why copy `requirements.txt` first, when the whole folder is copied two lines later? The answer is in the way images are stored. Every instruction that changes files adds a layer on top of the previous ones, and Docker keeps the layers. When you build again, it reuses them until it meets something that has changed, and from there on it repeats everything. If you correct one line in `app.py`, the libraries are still in an untouched layer and the build takes a moment. If the whole folder were copied first, every small correction would install all the libraries again. Layers are also shared between images with the same base.

## Why it is so light

A virtual machine would solve the same problem. It brings a complete operating system with its own kernel, and it is well isolated, but an image is measured in gigabytes and the start in seconds or minutes.

A container has no kernel of its own. It is an ordinary process on the host, and the Linux kernel only shows it a limited view of the world. Two mechanisms do this. Namespaces decide what the process can see: it has its own process list, network interfaces and file system, and it does not see the processes of its neighbours. Control groups, or cgroups, decide how much processor time, memory and disk traffic it may use. Since there is nothing to boot, a container starts in under a second, and its image may be only tens of megabytes.

The shared kernel has a consequence. A Linux container needs a Linux kernel somewhere. Docker on a Mac works because a small Linux virtual machine is running quietly behind it.

## Then there are twelve of them

Containers are so cheap that they multiply. Because each one brings its own libraries, a service in Python, one in Go and one in Node.js can live on the same host without knowing about each other. This suits microservices, where a large application is divided into small ones which talk over HTTP or message queues and are deployed and scaled separately.

Now somebody has to connect them. Somebody also has to decide how many copies of each should run, on which machine, and what happens when a machine fails. This is called orchestration, and it has tools of its own. Docker Compose starts a group of containers on one computer, and Docker Swarm spreads them over a cluster. Kubernetes, which Google opened in June 2014, is becoming the serious choice for production.

And there is the question of where the data lives. Whatever a container writes into its own file system disappears when the container is removed. Databases and uploaded files therefore need volumes that exist outside the container. It is better to learn this from the documentation than from the database.

## Where the work has gone

Technology rarely removes complexity and usually moves it. The trouble of that evening on the staging server has moved into the Dockerfile, the registry and the orchestration tool, and learning those takes longer than an evening. I still think it is a good exchange. What used to be in one person's memory is now in a text file. Somebody who joins the project next year can start the application on the first day, without finding out what was once installed on your laptop.

**Sources:** [Docker build cache (Docker Docs)](https://docs.docker.com/build/cache/), [First Touch Down with Docker for Mac (Hypriot)](https://blog.hypriot.com/post/first-touch-down-with-docker-for-mac/)
