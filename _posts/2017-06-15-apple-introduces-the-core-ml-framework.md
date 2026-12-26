---
title: Apple Introduces the Core ML Framework
excerpt: "Apple's Core ML (2017) brought on-device inference to iOS: model conversion, the Neural Engine, Vision, Create ML and on-device personalization in Core ML 3."
date: 2017-06-15
permalink: /posts/2017/06/apple-introduces-the-core-ml-framework/
tags:
  - technology
  - computing-history
  - history
---

Until now, an iPhone developer who wanted to recognise objects in a photo had two options. They could send the picture to a server and wait for an answer, or they could write the neural network code themselves on top of low-level libraries. At WWDC on June 5, 2017, Apple announced a third option, Core ML, which will ship this autumn with iOS 11, macOS High Sierra, watchOS 4 and tvOS 11.

## What Core ML is

Core ML is an inference framework. It does not train models; it runs models that were already trained elsewhere. The workflow is simple. A developer trains a model in a familiar tool, converts it to Apple's `.mlmodel` format with the `coremltools` Python package, and drags the file into an Xcode project. Xcode then generates a Swift or Objective-C class with typed inputs and outputs, so calling the model looks like calling any other method.

The converters at launch cover Keras, Caffe, scikit-learn, XGBoost and libsvm. The supported model types are neural networks (feedforward, convolutional and recurrent), generalized linear models, support vector machines, tree ensembles, and pipelines that chain preprocessing, a model and postprocessing together. Apple also offers a few ready-made models on its developer site (Places205-GoogLeNet, ResNet50, Inception v3 and VGG16), so developers can try the framework before training anything.

Notably missing is a converter for TensorFlow, which Google released in 2015 and which many researchers now use. Developers with TensorFlow models will need a workaround, such as going through Keras.

## Where the computation runs

At runtime Core ML decides where to run the model. On the CPU it uses Accelerate and BNNS (Basic Neural Network Subroutines), the optimized routines Apple added in iOS 10. On the GPU it uses Metal Performance Shaders, which suits large convolutional networks. The developer does not choose; the framework does.

This matters because these pieces already existed. In iOS 10 a developer could build a network with BNNS or Metal Performance Shaders, but had to describe every layer by hand and handle the weights directly. Core ML hides that work behind one file and one generated class.

## Vision and language on top

Two higher-level frameworks sit above Core ML. The new Vision framework handles common image tasks: face detection and tracking, barcode and QR code reading, horizon detection, rectangle detection for documents, and image classification with any Core ML model through the `VNCoreMLModel` class. Vision also does the boring preprocessing, such as scaling the image to the size the model expects, which developers would otherwise write themselves. For text, Apple's existing `NSLinguisticTagger` API gets machine-learning-based language identification, tokenization, part-of-speech tagging and named entity recognition.

## Why on-device

Apple's main argument is privacy and speed. If the photo or the message never leaves the phone, there is nothing to leak on a server, no network delay, and the feature works on a plane. It also costs Apple and developers nothing in server time.

The trade-offs are real, though. Models are bundled with the app, so a large network can add tens of megabytes to the download. Updating a model normally means shipping an app update. And phones have limited memory and battery, so not every model that runs well on a desktop GPU will be practical on an iPhone 6s. Google and Facebook are moving in the same direction: Google announced TensorFlow Lite at I/O in May, and Facebook released Caffe2 with mobile support in April. On-device inference is clearly becoming a standard part of mobile platforms.

In my view, Core ML's best feature is not speed but the low barrier. A developer who has never written a convolution can add image classification to an app in an afternoon. Whether apps will use it for something more interesting than telling cats from dogs is the open question.

## Afterwards

Core ML shipped with iOS 11 on September 19, 2017 and with macOS High Sierra on September 25, 2017. The A11 Bionic (iPhone X, September 2017) included Apple's first Neural Engine, a 2-core block of about 600 billion operations per second, but it was reserved for Apple's own features such as Face ID and Animoji and was not available to Core ML. Later versions of Vision added text recognition, and in September 2018 the Natural Language framework (iOS 12) followed with similar high-level APIs for text. The A12 Bionic (2018) expanded the Neural Engine to 8 cores capable of 5 trillion operations per second. Custom layers arrived with iOS 11.2 in December 2017. Core ML 2 (2018) added batch prediction and quantization in coremltools to shrink model files, and came together with Create ML, for training models on a Mac without Python. Core ML 3 (2019) added on-device personalization, letting models update from local user data without sending it to a server.

**Sources:** [iOS 11 brings new features to iPhone and iPad this fall (Apple)](https://www.apple.com/newsroom/2017/06/ios-11-brings-new-features-to-iphone-and-ipad-this-fall/), [Machine Learning, June 2017 (Apple Developer, archived)](https://web.archive.org/web/20170622193805/https://developer.apple.com/machine-learning/), [Creating and integrating a model with custom layers (Apple Developer)](https://developer.apple.com/documentation/coreml/creating-and-integrating-a-model-with-custom-layers)
