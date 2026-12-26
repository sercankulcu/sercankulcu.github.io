---
title: 'Neural Networks and Deep Learning'
date: 2026-03-24
description: "From the perceptron and XOR through backpropagation, CNNs, LSTMs and transformers, deep networks learn their own representations, which also makes them opaque."
permalink: /nature/286-neural-networks-and-deep-learning/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 286
tags:
   - neural-networks
   - machine-learning
   - representation
   - artificial-intelligence
---

Neural networks are among the most influential ideas in modern artificial intelligence. Their name comes from biology, but they are not digital brains. They are mathematical models built from many simple connected units, and their power comes from one thing above all: they learn their own internal representations from data. [The previous piece](/nature/285-machine-learning/) described machine learning in general; this one follows the family of models that came to dominate it, from a single artificial neuron to the transformers behind today's language models.

## From the Perceptron to Hidden Layers

An artificial neuron receives inputs $$x_1,x_2,\ldots,x_n$$, each with a weight $$w_1,w_2,\ldots,w_n$$, and computes a weighted sum with a bias term,

$$
z=\sum_i w_i x_i+b,
$$

to which it then applies an activation function such as the sigmoid, tanh or the rectified linear unit (ReLU). The nonlinearity is essential. Without it, any stack of layers would collapse into a single linear transformation, and depth would add nothing.

Frank Rosenblatt's perceptron of 1958 was the first well-known trainable neural model. It learns a linear decision boundary, a hyperplane that separates two classes, and it works whenever such a boundary exists. Many problems are not linearly separable, however, and the standard example is exclusive or (XOR):

$$
0\oplus0=0,\quad 0\oplus1=1,\quad 1\oplus0=1,\quad 1\oplus1=0.
$$

If the four input pairs are drawn as points on a plane, no single straight line separates the two cases that give 1 from the two that give 0. In their 1969 book *Perceptrons*, Marvin Minsky and Seymour Papert analysed such limitations of single-layer networks with mathematical care. The book is often said to have "killed" neural network research for a decade, but the real story is more complicated: funding was shifting for several reasons, and what Minsky and Papert proved did not rule out multilayer networks, although they suspected that the extension would be "sterile". A further problem was that nobody yet knew how to train such networks well.

A multilayer network adds hidden layers between input and output. In a forward pass, each layer transforms the representation it receives, and the last layer produces a prediction. A network with one hidden layer solves XOR easily, because the hidden units can create a new representation in which the classes become separable. The hard question was how to assign credit or blame to each of the weights when the prediction is wrong.

## Learning by Backpropagation

The answer was **backpropagation**, made widely known by David Rumelhart, Geoffrey Hinton and Ronald Williams in 1986. It computes the gradient of the loss with respect to every weight by applying the chain rule of calculus backwards from the output. For a composed function $$y=f(g(x))$$,

$$
\frac{dy}{dx}=\frac{df}{dg}\frac{dg}{dx},
$$

and backpropagation applies this idea systematically across the whole computational graph, so each parameter learns how changing it would affect the loss. The weights are then updated by gradient descent,

$$
\theta\leftarrow\theta-\eta\nabla_\theta L,
$$

usually in its stochastic or mini-batch form, which estimates the gradient from a small random subset of examples. This makes each step cheap and adds a little noise that often helps. The learning rate $$\eta$$ must be chosen carefully: too large and training becomes unstable, too small and it crawls.

What makes the result interesting is not just that the outputs fit. The hidden layers discover representations that are useful for the task, with earlier layers tending to capture simple structure and later layers more abstract combinations. Instead of telling the model which features matter, we let training find them.

## Architectures with Built-In Assumptions

Much of the progress in deep learning came from architectures whose structure matches the data. **Convolutional neural networks** (CNNs), developed by Yann LeCun and others from the late 1980s for reading handwritten digits, slide a small filter across an image and apply the same detector at every position. Local receptive fields and shared weights give the network an inductive bias suited to images: a cat's ear is the same pattern wherever it appears. Early layers come to respond to edges and textures, and deeper layers combine them into shapes, object parts and whole categories, which resembles hierarchical processing in the visual cortex only loosely. Pooling layers reduce resolution while keeping the strongest signals. The turning point came in 2012, when AlexNet, a deep CNN trained on graphics processors by Alex Krizhevsky, Ilya Sutskever and Hinton, won the ImageNet competition by a wide margin and convinced much of the field to switch to deep learning.

For sequences such as language, speech and time series, **recurrent neural networks** (RNNs) carry an internal state from step to step. Training them over long sequences suffers from vanishing gradients: the error signal shrinks as it passes backwards through many steps, so long-range dependencies are hard to learn. Long Short-Term Memory networks, introduced by Sepp Hochreiter and Jürgen Schmidhuber in 1997, added gates that control what enters and leaves a memory cell. A gate for forgetting followed a few years later, and LSTMs went on to become the standard sequence model until transformers arrived.

**Attention** changed this picture. Instead of squeezing a whole sequence into one fixed state, an attention mechanism lets the model look back at all inputs and retrieve whatever is relevant. The 2017 paper "Attention Is All You Need" by Ashish Vaswani and colleagues introduced the transformer, which drops recurrence altogether and is built from self-attention layers, feed-forward layers and normalisation. Each token is mapped to a query, a key and a value; the similarity between one token's query and the other tokens' keys decides how their values are mixed:

$$
Attention(Q,K,V)=softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V.
$$

Multiple attention heads can learn different patterns of relation, some local and some long-range, although interpreting individual heads needs caution. Because attention by itself ignores word order, transformers add positional information through fixed encodings, learned embeddings or relative schemes.

Two further ideas made very deep networks trainable. Residual connections, introduced in the ResNet architecture by Kaiming He and colleagues in 2015, let a block learn a change to its input rather than a whole new function: instead of learning $$H(x)$$ directly, the block computes $$F(x)+x$$. Normalisation methods such as batch and layer normalisation keep the scale of activations stable during training. Depth lets networks build complex functions by composition, and width increases capacity, but neither is automatically better; performance depends on how depth, width, data and computation interact.

## What the Representations Look Like

Discrete items such as words are mapped to dense vectors called embeddings, turning symbols into geometry in which related items lie near each other. Knowledge in such a network is distributed: a concept is spread across many dimensions, and each dimension takes part in many concepts. Research on **superposition** suggests that models can store more features than they have dimensions by sharing directions between them, which increases capacity but makes interpretation harder.

Theory explains only part of the success. Universal approximation theorems show that networks with enough capacity can approximate very broad classes of functions, but they say nothing about how much data is needed, whether training will find a good solution or whether it will generalise. Expressive power is not the same as learnability. Training means navigating a loss landscape with millions of dimensions, full of saddle points and flat regions, and it succeeds far more often than early intuition predicted. Large networks also generalise well despite having many more parameters than training examples, which classical statistics would expect to cause severe overfitting. In 2019 Mikhail Belkin and colleagues described **double descent**: as capacity grows, test error first falls, then rises, then falls again, a pattern that does not fit the simple bias–variance story. Part of the explanation seems to be implicit regularisation from the optimiser, the architecture and data augmentation, in addition to explicit methods such as weight decay and dropout. Augmentation, which crops, rotates or perturbs examples without changing their labels, teaches invariances, but the choice of transformations is itself an assumption about the world.

## Scale and Its Limits

Features learned on a large dataset can be reused for many downstream tasks, and this made pretrained models valuable infrastructure. Today's foundation models are adapted through prompting, fine-tuning or small adapter modules. Empirical scaling laws found fairly smooth relationships between model size, data, compute and loss over wide ranges, so improvements became predictable to some degree. Some abilities seem to appear suddenly at a certain scale, but a 2023 analysis by Rylan Schaeffer and colleagues argued that many such jumps come from the use of all-or-nothing benchmark metrics, so claims of emergence need careful checking.

The results across fields have been remarkable. Deep networks transformed image classification, object detection and segmentation, replaced hand-engineered components in speech recognition and synthesis, and made possible language models that translate, summarise and write code. In science, AlphaFold 2 predicted protein structures with near-experimental accuracy in the 2020 CASP assessment, and neural models now compete with traditional numerical weather forecasting.

The weaknesses are just as real. Deep models predict through correlations and do not by themselves learn causes. They can fail when the data distribution shifts, and scale reduces but does not remove this problem. Adversarial examples show that their decision boundaries can differ sharply from human perception. Generative models produce fluent but false statements, because they are trained to predict plausible text, not to guarantee truth. Interpretability research studies activations, features and circuits, and mechanistic interpretability tries to reverse-engineer the internal mechanisms that implement copying, arithmetic or factual recall, treating trained networks as objects of scientific study.

The biological analogy should not be taken literally. Real neurons differ from artificial units in their learning rules, architecture, timing, embodiment and energy use, and whether the brain implements anything functionally equivalent to backpropagation is still debated, with several proposed approximations and no consensus. Deep learning does not need biological realism to succeed, just as aircraft fly without flapping their wings. What it does show is that complex behaviour can arise from simple local operations, learned weights and distributed representations. Its great strength is learning representations nobody designed, and its great weakness is that those same representations can remain opaque and fail in ways that are hard to predict.
