---
title: 'Machine Learning'
date: 2026-03-23
description: "Loss functions, gradient descent, overfitting, inductive bias and distribution shift show that machine learning's real goal is generalising to unseen data."
permalink: /nature/285-machine-learning/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 285
tags:
   - machine-learning
   - artificial-intelligence
   - abstraction
   - learning
   - reinforcement-learning
---

Traditional programming tells a machine exactly which procedure to follow. Machine learning changes the relationship. Instead of writing every rule, we provide data, an objective and some form of feedback, and the system finds useful patterns by itself. [The expert systems of the earlier piece](/nature/283-expert-systems/) failed largely because rules had to be written by hand; machine learning is the field's answer to that bottleneck. It works best for patterns that people use effortlessly but cannot describe, such as recognising a face or understanding speech, where no one could write down the rules even if they tried.

Tom Mitchell gave the most quoted definition in his 1997 textbook: a program learns from experience E with respect to some class of tasks T and performance measure P if its performance at tasks in T, as measured by P, improves with experience E. The value of this definition is its structure. It makes us say what the task is, how success is measured and what counts as experience, and it insists that learning means measurable improvement.

## Fitting a Model to Data

In **supervised learning**, each training example contains an input and the correct output, and the model learns a mapping $$x\rightarrow y$$. When the output is a category, such as spam or not spam, the task is classification; when it is a number, such as a house price or tomorrow's temperature, it is regression. Inputs are described by features, measurable properties such as pixel intensities, word frequencies or a person's age. Older systems relied on features designed by hand, while deep learning largely learns its own internal representations, which is why it reduced the need for manual feature engineering.

Training needs a measure of error. A **loss function** quantifies how wrong a prediction is. For regression a common choice is the mean squared error,

$$
L=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2,
$$

which penalises large errors heavily because they are squared. Classification usually uses cross-entropy, which compares the probabilities the model predicts with the correct labels. The model's adjustable numbers, its parameters $$\theta$$, might be the coefficients of a linear model or the millions of weights of a neural network, and learning becomes an optimisation problem:

$$
\theta^*=\arg\min_{\theta} L(\theta).
$$

The workhorse method for this is gradient descent, which repeatedly moves the parameters a small step in the direction that reduces the loss:

$$
\theta_{t+1}=\theta_t-\eta\nabla_\theta L.
$$

Here $$\eta$$ is the learning rate, which controls how large each step is. Too small a rate makes training slow; too large a rate makes it overshoot and diverge.

## Generalisation Is the Real Goal

Low error on the training data is not the aim. A model that has memorised its examples can score perfectly on them and still fail on the next case it sees. What we want is **generalisation**: learning the underlying pattern rather than the particular examples. For this reason data is split into a training set, used to fit the parameters, a validation set, used to choose settings such as model size, and a test set, kept aside to estimate performance on unseen cases. If information from the test set leaks into training, for example because the same patient appears in both, the evaluation becomes invalid and impressive results may be an artefact.

A model **overfits** when it fits the training data so closely that it captures noise and accidental details, and **underfits** when it is too simple to capture the real structure. In the language of the bias–variance trade-off, a high-bias model is too rigid and a high-variance model is too sensitive to the particular sample it was trained on. Regularisation methods such as weight penalties, dropout and early stopping push the model towards simpler solutions. This is Occam's razor turned into an engineering tool, with the caveat that what counts as "simple" depends on the representation.

No learner can generalise without assumptions. Every method has an **inductive bias**, a built-in preference for certain kinds of pattern, such as smooth functions, local structure or sparse explanations. The no-free-lunch theorems make the point formally: averaged over all possible data-generating processes, no algorithm beats any other, so success depends on matching the bias to the structure of the real problem.

## Learning Without Labels

In **unsupervised learning** the data has no target labels, and the system looks for structure on its own. Clustering groups similar points, but what "similar" means depends on the chosen distance measure and representation, so the algorithm does not discover the "true" categories automatically. Dimensionality reduction looks for lower-dimensional structure in high-dimensional data. The classic example is principal component analysis, which finds the directions of greatest variance and projects the data onto a few of them.

**Self-supervised learning** creates its training targets from the data itself, for example by hiding a word in a sentence and asking the model to predict it. Large language models rely on this idea. A model is first pretrained on a huge general dataset, learning broad structure, and then fine-tuned on a smaller dataset for a specific task. This transfer of knowledge from one task to another sharply reduces the amount of labelled data needed and is central to modern AI.

A third paradigm, **reinforcement learning**, has its own piece later in this chapter, so a brief sketch is enough here. An agent in state $$s$$ takes action $$a$$, receives reward $$r$$ and tries to maximise the discounted return

$$
G_t=\sum_{k=0}^{\infty}\gamma^k r_{t+k+1}.
$$

It learns value functions such as $$V(s)$$ and $$Q(s,a)$$, for example with the Q-learning update

$$
Q(s,a)\leftarrow Q(s,a)+\alpha[r+\gamma\max_{a'}Q(s',a')-Q(s,a)],
$$

while balancing the exploitation of known good actions against the exploration of uncertain ones. Because it optimises exactly the reward it is given, a badly specified reward can produce undesirable behaviour, which connects reinforcement learning directly to questions of alignment.

## When Learned Models Go Wrong

Machine learning overlaps heavily with statistics; both study inference, prediction and uncertainty, though machine learning tends to emphasise large-scale computation and predictive accuracy. One lesson it shares with statistics is that a model performs well only when future data resembles its training data. When the world changes, performance drops. This is **distribution shift**. In covariate shift the inputs change while the relation between input and output stays the same, as when a medical image classifier is moved to a hospital with different scanners; other kinds of shift change the labels or the causal structure itself. Inputs unlike anything seen in training are especially dangerous, because the model may still give confident answers.

Evaluation needs care too. If 99 per cent of transactions are legitimate, a model that never flags fraud is 99 per cent accurate and useless. Better measures are **precision**, the share of predicted positives that are correct, and **recall**, the share of real positives that are found. Many classifiers output a score, and moving the decision threshold trades false positives against false negatives; a cancer screening test and a spam filter should choose differently. A probabilistic model should also be calibrated: when it says 80 per cent, it should be right about 80 per cent of the time.

More data is not automatically better. Wrong labels, duplicates and sampling bias all damage models, and training data reflects the world that produced it, including historical inequality and choices about what was measured, so learning can reproduce social bias. Most models learn predictive associations rather than causes, and they may take shortcuts. In a well-known 2016 experiment, Marco Ribeiro and colleagues deliberately trained a classifier on photographs in which the wolves stood in snow and the huskies did not. It learned to rely on the snow, so its predictions could be right for the wrong reason. Interpretability methods try to expose which features and internal mechanisms drive a prediction, but none offers perfect transparency. Small, carefully designed changes to an input, invisible to a human, can also flip a model's output. These adversarial examples show that machine representations differ from human ones in important ways.

## What Learning Can and Cannot Do

Learning curves, which plot performance against the amount of data or computation, help diagnose underfitting and overfitting, and they also revealed the scaling behaviour of modern models: many improve fairly predictably as data, parameters and computation grow. Scaling does not solve everything, though; architecture and objectives still matter. Large models can both memorise examples and generalise patterns, which are not mutually exclusive, so evaluations must be designed to tell the two apart.

A model also cannot extract information that is not present in its data, its objective or its inductive bias. Learning transforms the structure it is given; it does not create truth from nothing. Humans learn from a few examples, from instruction, from other people and from bodily experience in the world, and machine learning captures only some of these mechanisms. Its central challenge is not fitting the data already seen, which is comparatively easy, but finding patterns that stay useful on the data that has not yet arrived.
