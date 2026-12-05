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

Apple introduced Core ML at WWDC on June 5, 2017, shipping with iOS 11, macOS High Sierra, watchOS 4, and tvOS 11. Core ML provided a unified on-device inference framework: developers converted pre-trained models from common training frameworks (Keras, Caffe 1, scikit-learn, XGBoost, libsvm) into Apple's .mlmodel format using the coremltools Python package, then added the .mlmodel file to an Xcode project where Xcode automatically generated a Swift/Objective-C class wrapping the model's inputs and outputs. At runtime, Core ML automatically routed computation to the most appropriate hardware: the CPU (using BNNS — Basic Neural Network Subroutines — a low-level optimized library), GPU (via Metal Performance Shaders, for models with GPU-friendly layer types).

Core ML 1 launched with support for neural networks (feedforward, convolutional, recurrent), generalized linear models, support vector machines, tree ensembles, and pipelines (chaining preprocessing + model + postprocessing steps). The Vision framework (also iOS 11) provided a higher-level API built on Core ML for image analysis tasks: face detection and tracking (returning bounding boxes for human faces in still images or video frames), barcode/QR code recognition, horizon detection (finding the tilt angle of a landscape photo), rectangle detection (finding document boundaries), and image classification using Core ML models loaded via the VNCoreMLModel class. Vision handled the image pre-processing (scaling to the model's expected input size, color channel normalization) that developers would otherwise need to perform manually.

## Afterwards

Core ML shipped with iOS 11 on September 19, 2017 and with macOS High Sierra on September 25, 2017. The A11 Bionic (iPhone X, September 2017) shipped the first dedicated Neural Engine, a 2-core block running at approximately 600 GOPS, reserved for Apple's own features and not exposed to Core ML, Metal, or third-party developers, enabling face recognition for Face ID and Animoji at low power. Later versions of Vision added text recognition (OCR). In September 2018, the Natural Language framework (iOS 12) followed with similar high-level APIs for text: language identification, tokenization, part-of-speech tagging, named entity recognition, and lemmatization. The A12 Bionic (iPhone XS, September 2018) expanded the Neural Engine to 8 cores capable of 5 TOPS, an 8× improvement, and established it as a permanent dedicated accelerator on all subsequent Apple SoCs. Core ML 2 (iOS 12/macOS Mojave, September 2018) added batch prediction, custom model support (implementing layers in Metal that Core ML didn't natively support), quantization via coremltools (reducing model file sizes from about 50 MB to 12 MB or 6 MB with acceptable accuracy degradation for many classification tasks), and Create ML, a macOS app for training Core ML models on the Mac without writing Python code or using cloud services.

Core ML 3 (iOS 13/macOS Catalina, September 2019) introduced on-device model personalization: models could update their weights from local user data without sending that data to a server, enabling federated learning-style personalization of recommendation models and activity classifiers while preserving user privacy. This architecture became central to Apple's privacy-preserving AI strategy, differentiated from cloud-dependent alternatives.

**Sources:** [iOS 11 brings new features to iPhone and iPad this fall (Apple)](https://www.apple.com/newsroom/2017/06/ios-11-brings-new-features-to-iphone-and-ipad-this-fall/)
