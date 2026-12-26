---
title: 'Deep Learning Is Changing Computer Vision'
excerpt: "How AlexNet and ImageNet changed computer vision: how convolutional networks work, why GPUs mattered in 2012, and the limits shown by adversarial examples."
date: 2016-04-30
permalink: /posts/2016/04/deep-learning-is-changing-computer-vision/
tags:
  - artificial-intelligence
---

Take one row of pixels from a grey photograph, with brightness values 10, 10, 10, 200, 200. A person sees a dark area that ends and a bright one that begins. To let a computer see it, slide a little row of three numbers, -1, 0 and 1, along the pixels, multiply and add. Over the first three pixels the result is 0, because nothing changes there. One step further it is 190. The three numbers have found an edge.

Such a row of numbers is called a filter, and people have designed good ones by hand for decades. Computer vision has always fascinated me because its tasks sound so simple: find the object in this image, recognize this face, tell me what is happening in this picture. Humans do these things before they can write, and yet they have been among the hardest problems in artificial intelligence. Nobody has managed to write down the numbers that find a dog.

## Letting the examples choose the numbers

The idea of a convolutional neural network is to leave the choice of the numbers to the training. The filters start with random values. The network looks at a labelled photograph, makes a guess, and every number is corrected a little in the direction that would have made the guess better. After a great many photographs, filters in the first layer have usually turned into edge and colour detectors, much like the handmade ones. Those in the next layers combine edges into curves and textures, and later ones respond to larger parts of objects.

The other half of the idea is thrift. A small colour image of 224 by 224 pixels consists of 150,528 numbers. If one artificial neuron were connected to all of them, it would need 150,528 weights. A filter of 5 by 5 pixels needs only 75 weights for the three colours, and the same 75 are used everywhere in the image. Pooling layers then shrink the result, so that a small shift of the dog makes little difference, and a few fully connected layers make the decision.

## 2012

None of this was new in 2012. What was missing was proof that it worked on a large scale, and that came from a competition. ImageNet is a very large collection of labelled photographs. Since 2010, researchers have used more than a million of them, in a thousand categories, to compare their systems. A system may give five answers for each picture, and it fails if the right one is not among them. In the first two years the best systems, built on features designed by hand, failed on 26 to 28 percent.

Then three people from the University of Toronto, Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, entered a convolutional network that is now known as AlexNet. It failed on 15.3 percent, and the second-best entry on 26.2. It had 60 million parameters, and training it took about a week on two NVIDIA GTX 580 cards, which are sold for playing games. A simpler activation function (ReLU) made the training faster, and a trick called dropout, which switches off random neurons during training, kept the network from learning its examples by heart.

After that, almost everybody changed sides:

| Year | Winner       | Error rate |
|------|--------------|------------|
| 2011 | Conventional | 25.8%      |
| 2012 | AlexNet      | 15.3%      |
| 2014 | GoogLeNet    | 6.7%       |
| 2015 | ResNet       | 3.57%      |

A human makes about 5 percent errors on the same task, so since last year the machine has been ahead, at least in this game. The later networks are much deeper, and training methods and graphics cards have improved as well.

Google released TensorFlow as open source in November 2015, Caffe from Berkeley has been popular in research for longer, and both do the calculus and the work with the graphics card for you. Training on the whole of ImageNet still needs several strong cards and days or weeks. Most people therefore take a network that somebody else has trained and continue its training with their own, much smaller set of pictures.

## What the numbers do not know

The network has learned which patterns of pixels go with which word. I would not call that understanding, and there is an experiment that shows the difference. Take a photograph that the network recognizes correctly and change every pixel by an amount too small to see. If the changes are chosen well, the network gives a different answer, often with great confidence, while for us it is still the same photograph.

The explanation given by Ian Goodfellow and his colleagues brings us back to multiplying and adding. A tiny change in one pixel changes the sum by almost nothing. But if thousands of pixels are all pushed slightly in the direction that their weights prefer, the small amounts add up to a large one. The weakness lies in how such networks calculate, not in one particular program.

Unusual light or a strange angle can do similar damage without any bad intention. That deserves some thought when Google Photos sorts our holiday pictures, and much more when research groups report good results in detecting skin cancer or reading radiology images. I think this is a genuine revolution, and we are in the middle of it: the machine finds the dog better than we could ever have explained to it, and we cannot yet say when it will fail to.

**Sources:** [Explaining and Harnessing Adversarial Examples (Goodfellow, Shlens and Szegedy, arXiv)](https://arxiv.org/abs/1412.6572)
