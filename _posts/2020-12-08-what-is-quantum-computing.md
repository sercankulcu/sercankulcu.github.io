---
title: 'What Is Quantum Computing?'
excerpt: "What a quantum computer really does, shown with one prize in four boxes, what Shor's and Grover's algorithms offer, and the state of the hardware in 2020."
date: 2020-12-08
permalink: /posts/2020/12/what-is-quantum-computing/
tags:
  - career
  - science
  - software
---

Somebody puts a prize in one of four closed boxes. You may open them one at a time. If you are lucky you need one look; if you are unlucky you need three, because after three empty boxes you know where the prize is. An ordinary computer can do no better.

A quantum computer can find the prize with one look, every time. The usual explanation, that it looks into all four boxes at once, is wrong. The right one takes a little arithmetic, but it also shows why these machines will not make your spreadsheet faster.

## One look at four boxes

An ordinary bit is 0 or 1. A quantum bit, or qubit, can be in a superposition of the two, and it becomes a definite 0 or 1 only when it is measured. Two qubits have four possible results, 00, 01, 10 and 11, so they can stand for our four boxes.

The machine keeps a number for each result, called an amplitude. The chance of seeing a result is the square of its amplitude. We begin with all four equal, at 1/2 each, so every box has a chance of 1/4. If we measured now, we would have four possibilities "at once" and nothing better than a blind guess.

But an amplitude, unlike a probability, can be negative. The one permitted look turns the sign of the box with the prize. If that is the third box, we have:

1/2, 1/2, -1/2, 1/2

The chances have not changed, since the square of -1/2 is still 1/4. The next step is to reflect every number about the average. The average is 1/4, so each 1/2 becomes 0, and the -1/2 becomes 1:

0, 0, 1, 0

Now we measure, and the third box comes out with certainty. The wrong answers have cancelled, as two waves can cancel each other on water, and the right one has grown. This is called interference, and arranging it is the real work of a quantum algorithm.

One more ingredient is hidden in the middle step. With the minus sign in place, the two qubits can no longer be described one by one, only as a pair. They are entangled, and ordinary bits have nothing like it.

## What the trick is good for

The four boxes are the smallest case of the algorithm Lov Grover published in 1996. With more boxes one look is not enough, and the two steps are repeated, about √N times for N boxes. For a million boxes that means roughly 785 rounds in place of up to a million looks. It is a fine improvement, but not a miracle, and for most practical problems it changes little.

Peter Shor's algorithm of 1994 is the one that makes people nervous. It uses interference to find the prime factors of a large number, exponentially faster than the best method known for ordinary computers. RSA encryption depends on that problem being hard. A large and reliable quantum computer could therefore break the keys in use today.

The most useful application may be a less famous one: imitating nature. To describe 50 qubits completely, an ordinary computer has to store 2^50 amplitudes, which is about 18 million gigabytes at 16 bytes each. Molecules follow the same quantum rules, so a machine that obeys those rules itself could help chemists study new materials and drugs. Many people expect the first real value there.

For most of what computers do every day, nobody has found a helpful pattern of this kind, and a quantum computer offers very little.

## The machines of December 2020

In October 2019 Google announced "quantum supremacy". Its 54-qubit Sycamore processor had finished a task in 200 seconds which, according to Google, would take the best supercomputer 10,000 years. IBM answered that its own Summit could do it in 2.5 days with a better method. They partly disagree about what the task was, but it was a notable demonstration.

IBM lets anyone try its smaller machines through the cloud, and keeps the larger ones, up to the 65-qubit Hummingbird, for the members of its network. Since the number of qubits alone says little, IBM also measures "quantum volume", which includes the errors and the connections between the qubits. It reported 64 in August on a machine with 27 qubits. Honeywell reported 128 in the autumn with only ten.

That comparison shows where the difficulty is. A little heat, a stray field or an imperfect control signal disturbs the amplitudes, and after enough steps the careful pattern of cancellation is lost. Error correction can build one dependable qubit out of many noisy ones, but at today's error rates it needs roughly 1,000 for each. No machine is close to that. The threat to RSA is years or decades away, and for the near future quantum processors will be assistants that ordinary computers call for special steps.

What attracts me to the field is not the promise of magical speed. The rules of arithmetic in our four boxes were not new; what changed was the physics that carried them out. I find it remarkable that this is enough to change what can be computed in one look.
