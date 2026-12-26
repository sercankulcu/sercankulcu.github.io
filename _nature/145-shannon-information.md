---
title: 'Shannon Information'
date: 2025-11-03
description: "Shannon's measure of surprise, entropy, the coding limit, mutual information and channel capacity are explained with coins, simple sources and English text."
permalink: /nature/145-shannon-information/
chapter: 8
chapter_title: 'Information and Representation'
order: 145
tags:
   - shannon-information
   - probability
   - communication
   - entropy
   - bits
---

How much information does a message contain? The answer depends on what we expected before it arrived. A message that tells us something we were already certain of gives us nothing new. A message that settles one of many open possibilities gives us a lot. Claude Shannon turned this intuition into mathematics in "A Mathematical Theory of Communication," published in the *Bell System Technical Journal* in 1948, and the result became the foundation of digital communication.

## Surprise and the Bit

Suppose an event $$x$$ has probability $$p(x)$$. A rare event is more surprising than a common one, so in Shannon's theory the information gained by observing it is

$$
I(x)=-\log_2 p(x)
$$

The smaller the probability, the larger the information. The logarithm is chosen for a good reason: it makes information add up across independent events. If two events are independent, so that

$$
p(x,y)=p(x)p(y)
$$

then

$$
I(x,y)=I(x)+I(y)
$$

Learning the results of two separate coin tosses gives you twice as much information as learning one, which is exactly how we would want a measure of information to behave.

With base-2 logarithms the unit is the **bit**. If two outcomes are equally likely, each has

$$
p=\frac{1}{2}
$$

and observing one gives

$$
I=-\log_2\left(\frac{1}{2}\right)=1
$$

bit. A fair coin toss is the standard example: before the toss there are two equal possibilities, and seeing the result resolves one bit of uncertainty.

A biased coin shows how the measure tracks probability rather than importance. If heads comes up 99% of the time, seeing heads tells you almost nothing, about 0.015 bits, while seeing tails tells you about 6.6 bits, because it is rare. The same dependence on expectations appears everywhere. In a city where it rains every day, the report "rain today" carries little information; in a desert, the same report carries a great deal. Shannon information is always defined relative to an assumed probability model of the source.

## Entropy and Compression

The average information produced by a source is its **Shannon entropy**:

$$
H(X)=-\sum_x p(x)\log_2 p(x)
$$

Entropy can be read in two ways: as the average uncertainty before we see an outcome, or as the average information we gain after seeing it. For a fixed number of outcomes it is highest when all are equally likely and low when one outcome is nearly certain. The biased coin above has an entropy of only about 0.08 bits per toss, compared with 1 bit for a fair coin.

Consider a source that emits four symbols

$$
A,B,C,D
$$

each with probability

$$
\frac{1}{4}
$$

Each symbol then carries

$$
-\log_2\left(\frac{1}{4}\right)=2
$$

bits, and the entropy is 2 bits per symbol. Now change the probabilities to 0.7 for A and 0.1 for each of the others. The source becomes more predictable, and its entropy falls to about 1.36 bits per symbol. A good code can exploit this, for example by giving A a short codeword and the rarer symbols longer ones, as Huffman coding does.

Shannon's source coding theorem shows that this has a hard limit: on average, messages from a source cannot be encoded in fewer bits per symbol than its entropy without losing information. Entropy is therefore the fundamental compression limit. Natural language sits well above that limit in its raw form because it is highly redundant. In a 1951 experiment in which people guessed the next letter of English text, Shannon estimated that printed English carries roughly one bit per letter, far less than the 4.7 bits that 26 equally likely letters would allow. That redundancy is why text compresses well, and also why you can still read a sentence with some of its letters missing.

## Shared Information

Knowing one variable can reduce uncertainty about another. The remaining uncertainty is measured by **conditional entropy**, written $$H(X\mid Y)$$, and the reduction itself is the **mutual information**:

$$
I(X;Y)=H(X)-H(X\mid Y)
$$

If $$X$$ and $$Y$$ are independent, knowing one tells you nothing about the other, and

$$
I(X;Y)=0
$$

The more strongly they are related, the larger the mutual information. This simple idea links information theory to prediction, and it is now used widely, from measuring how much a neuron's firing tells us about a stimulus, to selecting features in machine learning, to finding pairs of positions in a gene that change together.

## Channels and Noise

Shannon's central problem was communication through a noisy channel. A sender produces symbols, the channel carries them, noise corrupts some of them, and the receiver has to infer what was sent. The receiver may see a 0 where a 1 was transmitted. Shannon proved that every noisy channel has a **capacity**, a maximum rate of reliable transmission, and that below this rate the error probability can be made as small as we like by using suitable codes. Before 1948 engineers generally assumed that more reliability always cost more speed in a smooth trade-off. Shannon showed that, up to the capacity, near-perfect reliability is possible in principle. For a channel with bandwidth $$B$$, white Gaussian noise and signal-to-noise ratio $$S/N$$, the capacity is given by the Shannon–Hartley formula:

$$
C=B\log_2\left(1+\frac{S}{N}\right)
$$

Error-correcting codes achieve this by adding structured redundancy. That seems to contradict compression, which removes redundancy, but the two solve different problems. Compression removes the predictable redundancy that the source happens to have, to save space. Error correction then adds carefully designed redundancy, to survive the channel. Modern systems do both, one after the other.

## What the Measure Leaves Out

As [an earlier piece in this series](/nature/138-information-is-not-meaning/) discussed, Shannon deliberately set meaning aside. A transmission system does not care whether it carries poetry, stock prices or nonsense; it cares only about symbol probabilities and reliable delivery. A random bit string has high Shannon information and may mean nothing, so the measure says nothing about truth, usefulness or importance.

That narrowness is the source of the theory's reach. Because it ignores semantics, the same mathematics describes telegraphs, radio, the internet and genetic sequences and, in an extended form, quantum communication. Put simply, Shannon information measures how much uncertainty an observation resolves relative to a probability model. That is narrower than the everyday word, but it is precise. Shannon also borrowed the name "entropy" for his measure from thermodynamics, which raises the question of whether the two quantities are related, and how.
