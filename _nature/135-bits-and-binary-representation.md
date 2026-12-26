---
title: 'Bits and Binary Representation'
date: 2025-10-24
description: "Bits are realised as physical differences, and bytes, hexadecimal, two's complement and floating point show both the power and the limits of base two."
permalink: /nature/135-bits-and-binary-representation/
chapter: 8
chapter_title: 'Information and Representation'
order: 135
tags:
   - bits
   - codes
   - computer-science
   - representation
   - information
---

Modern computers reduce text, photographs, music, films and programs to two symbols,

$$
0
$$

and

$$
1
$$

This does not mean reality is made of zeros and ones. It means that two distinguishable states are enough to build a general system of digital representation. This essay looks at how that works in practice: how a bit is realised physically, how strings of bits represent numbers, and where binary representation reaches its limits.

## What a Bit Is

A **bit**, short for "binary digit", a word first used in print by Claude Shannon in 1948, is an abstract symbol that takes one of two values,

$$
0
$$

or

$$
1
$$

To exist in a machine, it must be realised by some physical difference: high or low voltage in a circuit, the pattern of magnetisation on a hard disk, the presence or absence of electric charge in a flash memory cell, or the pattern of pits and flat areas on the surface of a CD. Very different technologies implement the same abstract bit, and a file can move between them without changing.

Why two states rather than ten? Because two broad categories are easy to tell apart in a noisy physical world. A circuit does not need to measure an exact voltage; it only needs to decide whether the voltage is "low" or "high". In classic TTL logic chips, an input below 0.8 volts counts as 0 and one above 2.0 volts counts as 1, while an output must stay below 0.4 or above 2.4 volts, so small fluctuations on the way do no harm. This **noise margin** is the secret of digital reliability: the representation deliberately ignores physical detail that does not matter. A transistor is never literally a 0 or a 1. It is in a physical state that the system treats as one of those values, and the difference between the physical and the logical level runs through all of computer science.

## Numbers in Base Two

Binary notation works like decimal, but each position stands for a power of two instead of a power of ten:

$$
\ldots, 2^3,2^2,2^1,2^0
$$

So the string

$$
1011_2
$$

means

$$
1\cdot2^3+0\cdot2^2+1\cdot2^1+1\cdot2^0
$$

which equals

$$
11_{10}
$$

The string and the number are not the same thing; the string represents the number under the positional convention. Binary is no less expressive than decimal. It uses fewer symbols and more positions.

Bits are usually grouped into **bytes** of eight. One byte, for example

$$
01000001
$$

can take

$$
2^8=256
$$

different patterns. The eight-bit byte was not always standard: early machines used words and character sizes of many lengths, and the term "byte" itself was coined by Werner Buchholz at IBM in 1956. The eight-bit byte spread with IBM's System/360 in 1964. Networking standards still use the word **octet** when they want to say "exactly eight bits" without any historical ambiguity.

Long binary strings are hard for people to read, so programmers use **hexadecimal**, which has sixteen symbols:

$$
0,1,\ldots,9,A,B,C,D,E,F
$$

Each hexadecimal digit corresponds exactly to four bits. The byte

$$
11111111
$$

splits into

$$
1111\ 1111
$$

each half is

$$
F
$$

and so the byte is written

$$
FF
$$

Hexadecimal changes nothing in the machine. It is purely a notation for human readers.

## Negative and Fractional Numbers

Representing negative numbers requires a further convention. Almost all modern computers use **two's complement**. In an eight-bit system, the pattern for $$-x$$ is the binary form of $$2^8-x$$, so $$-1$$ is stored as 255, which is $$11111111$$. Eight bits then cover the range from $$-128$$ to $$127$$. The advantage is that the ordinary addition circuit works for positive and negative numbers alike: adding 1 to $$11111111$$ gives $$00000000$$ once the extra carry bit is dropped, which is exactly $$-1+1=0$$.

Real numbers are harder. Most computers follow the IEEE 754 floating-point standard, first published in 1985, which divides a bit pattern into a sign, an exponent and a significand, a kind of scientific notation in base two. This gives an enormous range, from tiny to astronomically large values, but limited precision. Many ordinary decimals have no finite binary expansion. The number

$$
0.1
$$

in binary is an endlessly repeating fraction, just as one third is 0.333... in decimal, so the machine stores only an approximation. That is why in most programming languages adding 0.1 and 0.2 gives 0.30000000000000004. The representation directly affects the result of the computation, which matters in finance, science and engineering.

## Everything Else as Bits

Once numbers are available, everything else follows by further mapping. A character is assigned a code point, the code point is encoded as bytes, and the bytes are bit patterns; there is no letter shape inside the memory cell. An image is a grid of pixel values, sound is a series of sampled amplitudes, and a program is a series of machine instructions such as load, add, jump and store, each one a bit pattern defined by the processor's architecture. Because instructions and data are both just bits, they can share the same memory, the idea at the heart of the stored-program computer.

This has a deep consequence: the bits alone do not say what they are. The byte $$01000001$$ might be the number 65, the letter `A` or a pixel value, and even the order of bytes within a larger number (big-endian or little-endian) is a matter of convention. That problem deserves its own essay, the next one.

## Logic and Capacity

Bits also carry logic. If 0 means false and 1 means true, then circuits called logic gates can compute AND, OR and NOT. Transistors act as switches, a few transistors make a gate, gates combine into adders and memory cells, and these build processors with billions of transistors. Complex computation emerges from layer upon layer of simple binary distinctions.

The capacity of this scheme grows extremely fast. A system with $$n$$ independent bits has

$$
2^n
$$

distinct patterns. Ten bits give

$$
2^{10}=1024
$$

possibilities, and 100 bits give

$$
2^{100}
$$

which is about $$1.27\times10^{30}$$, more than the number of grains of sand on Earth by many orders of magnitude. A tiny alphabet generates vast spaces of possible states.

This fits naturally with Shannon's theory from the opening essay of this chapter. Telling apart two equally likely outcomes takes exactly one bit, and in general the average number of bits needed depends on the probabilities. The bit is at once a unit of storage and a unit of uncertainty.

## An Engineering Choice

Binary is not required for computation. ENIAC, completed in 1945, did its arithmetic in decimal. In 1958 a team at Moscow State University led by Nikolay Brusentsov built Setun, a working computer based on ternary logic with three states. Analog computers, which represent quantities by continuous voltages or shaft rotations, were widely used for engineering problems until the 1960s. Binary won because it is robust, simple to build with electronic switches, and easy to standardise. It is an engineering success, not a logical necessity.

Digital also does not mean exact. A digital representation of a continuous quantity has finite precision, finite storage and sampling limits, and it can approximate the world extremely well without reproducing every physical detail. What binary offers is universality: anything that can be expressed in discrete symbols can, in principle, be translated into bits and then stored, transmitted and computed with by the same machinery. A bit marks a distinction; it does not carry meaning by itself. Meaning appears only when some system maps patterns of bits to characters, numbers, images or actions.
