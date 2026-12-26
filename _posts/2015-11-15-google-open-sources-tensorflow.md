---
title: Google Open-Sources TensorFlow
excerpt: "Google open-sourced TensorFlow in November 2015: its dataflow graph design, automatic differentiation, and the later rivalry with PyTorch."
date: 2015-11-15
permalink: /posts/2015/11/google-open-sources-tensorflow/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Google open-sourced TensorFlow on November 9, 2015 under the Apache 2.0 license. It is the machine-learning library that Google uses inside its own products, and the announcement said it already ran behind features such as speech recognition, search in Google Photos and Smart Reply in Inbox. A company releasing its main internal tool, instead of a cut-down version, is unusual, and that is the first reason people paid attention.

## Where it came from

The project grew out of DistBelief, Google's first-generation system for training neural networks, built in 2011 to spread training across thousands of CPU cores. DistBelief worked, but it was tied to Google's infrastructure and hard to use for new kinds of models. TensorFlow was a complete rewrite, designed to be more flexible, faster on a single machine and usable outside Google. The first release (version 0.5) supports Python and C++ on Linux and Mac OS X, with CUDA GPU acceleration from day one. There is no Windows support yet. Along with the code came a white paper by Martín Abadi, Jeff Dean and many others, describing the design.

## How it works

TensorFlow represents a computation as a dataflow graph. Python code first describes operations (a matrix multiply, a convolution, an activation function) and the tensors flowing between them. Nothing is computed at that point. Then a session runs the graph on whatever hardware is available, CPU or GPU. The name comes from this picture: tensors flowing through a graph.

Automatic differentiation is built in. Because the system knows the whole graph, it can add the gradient of every operation by itself, so backpropagation works for any model a developer can describe. Writing those gradients by hand, as many people still did for new layer types, is slow and easy to get wrong. Having the graph also makes other tools possible: TensorBoard, which comes in the same release, draws the graph and plots training curves in a browser.

## What is missing

The open-source release runs on one machine. The distributed system that Google uses internally, the one that trains models on many machines, is not included. Jeff Dean explained that this part was still tied to Google's internal infrastructure and would come later. Early benchmarks posted by users also suggest that TensorFlow is not the fastest library on a single GPU yet. So for now the promise of one system that runs on anything from a phone to a data center is a design goal, not something outside users can try.

TensorFlow is also not the first open framework. Theano from Université de Montréal already offers graph-based automatic differentiation in Python, Caffe from UC Berkeley is popular for image models, and Torch is used at Facebook and by many researchers. TensorFlow enters a crowded field.

## My view

I think the important part is not any single feature. Theano had symbolic gradients years ago. The important part is that a large company with real production experience is offering its tool, with good documentation and tutorials, and says it will keep developing it in the open. That lowers the cost of starting with deep learning for students and small teams. The static graph has a cost, though: when something goes wrong, the error appears when the graph runs, far from the Python line that built it, and that makes debugging harder than in ordinary code. Whether Google keeps its promise about the distributed version will show how open the project really is.

## Afterwards

By 2017 TensorFlow was the most starred machine-learning project on GitHub. Facebook open-sourced PyTorch in January 2017, offering a dynamic computation graph (define-by-run rather than define-then-run) that made debugging and experimentation faster; by 2019 PyTorch had overtaken TensorFlow in papers at major research conferences. TensorFlow 2.0, released September 2019, made eager execution the default to close that gap.

**Sources:** [TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems (Abadi et al., 2015)](https://arxiv.org/abs/1603.04467), [TensorFlow - Google's latest machine learning system, open sourced for everyone (Google Research)](https://www.research.google/blog/tensorflow-googles-latest-machine-learning-system-open-sourced-for-everyone/)
