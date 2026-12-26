---
title: 'The Invention Of Imaginary Numbers: Separating Math From Reality'
excerpt: "How cubic equations forced mathematicians to accept square roots of negative numbers, from Cardano and Bombelli to Euler, Gauss and modern engineering."
date: 2012-01-09
permalink: /posts/2012/01/the-invention-of-imaginary-numbers/
tags:
  - mathematics
  - history
---

Mathematics began very close to the physical world. People counted objects, measured land, followed the movement of stars, and solved practical problems.

<img width="150" height="150" alt="imaginary numbers" src="/images/posts/the-invention-of-imaginary-numbers.webp" style="float: left; margin-right: 60px;" />

For a long time, numbers were expected to represent something we could imagine directly. Then algebra started asking questions that did not fit so comfortably inside physical reality.

## The cubic equation and the problem that forced the issue

One famous example came from the search for general solutions to cubic equations. In Renaissance Italy, mathematicians competed intensely over these problems — solutions were valuable in public contests and kept secret for advantage. Luca Pacioli had written in 1494 that a general solution to the cubic seemed impossible. Not long after, Scipione del Ferro found a method for one class of cubics and shared it with his student before he died.

The story became dramatic when Niccolò Tartaglia rediscovered methods and shared them with Gerolamo Cardano under conditions of secrecy and a sworn oath. Cardano eventually published a general treatment in *Ars Magna* in 1545, acknowledging del Ferro's earlier priority but breaking his promise to Tartaglia — a dispute that continued bitterly for years.

But the formulas created a strange problem. Even when a cubic equation had three perfectly real solutions, the formula required passing through expressions like √-1 in intermediate steps. Cardano himself called these "sophistic quantities" — formally useful but without meaning. The square root of a negative number appeared in the middle of a calculation that ended with a real, sensible answer. This was deeply uncomfortable for everyone who encountered it.

## Bombelli takes the strange expressions seriously

Rafael Bombelli made the decisive step in his 1572 work *L'Algebra*. He did not dismiss the square roots of negative numbers as meaningless. Instead, he developed consistent rules for manipulating them: a positive imaginary times a positive imaginary gives a negative, and so on. He showed that if you followed these rules carefully, the strange intermediate expressions could cancel out and leave real solutions. The imaginary quantities were not obstacles to be apologised for — they were part of the calculation that led to the correct answer.

This was not a proof that √-1 existed in any physical sense. It was a demonstration that treating it as a symbol governed by consistent rules produced reliable, correct results. Mathematics did not need every symbol to point to a visible object.

## The equation that convinced Bombelli

The example Bombelli used is worth following, because it shows why he could not simply ignore the problem. Take the cubic

x³ = 15x + 4

Anyone can check that x = 4 is a solution: 64 = 60 + 4. Yet when the Cardano formula is applied to this equation, it produces

x = ∛(2 + √−121) + ∛(2 − √−121)

For a mathematician of the 1500s this looked like nonsense. A perfectly ordinary equation with an obvious answer was being "solved" by an expression containing the square root of a negative number. The obvious reaction was to say that the formula had failed. Bombelli made a different guess. He suspected that the two cube roots might themselves be of the form a + b√−1, and that their strange parts might cancel. With his new rules he tested 2 + √−1 and found that its cube is exactly 2 + √−121. In the same way, the cube of 2 − √−1 is 2 − √−121. Adding the two cube roots gives (2 + √−1) + (2 − √−1) = 4, the real answer everyone already knew.

This small calculation changed the status of the impossible numbers. Instead of a warning that something had gone wrong, they became a road that led, correctly, to a real result, even though the road passed through territory nobody could picture. Later mathematicians called this situation the *casus irreducibilis*: when a cubic has three real roots, the general formula cannot reach them without passing through imaginary quantities. So the detour belongs to the problem itself, and no cleverer version of Cardano's method could have avoided it.

## The word "imaginary" and what comes after

René Descartes coined the term "imaginary" in 1637, intending it as a criticism — these were numbers that could not exist. The name stuck long after the criticism lost its force. During the eighteenth and early nineteenth centuries, mathematicians including Euler and Gauss developed the full system of complex numbers. Gauss devoted his 1799 doctoral dissertation to the fundamental theorem of algebra: every polynomial equation of degree n has exactly n roots in the complex numbers, counting repeated ones. He was still careful to avoid imaginary numbers there, and stated the result as the splitting of a real polynomial into real factors of first and second degree. The simple form of the theorem needs the complex numbers.

The geometric interpretation slowly became known after 1806, when Jean-Robert Argand published a way to represent complex numbers as points in a plane — real part on the horizontal axis, imaginary part on the vertical. This picture made multiplication by i visible as a 90-degree rotation, and it connected complex numbers to geometry in a way that made their behaviour intuitive.

Argand was not the first, though. The history of the picture is a good example of how ideas can be found and then lost. Caspar Wessel, a Norwegian-born surveyor working in Denmark, presented the same geometric idea to the Royal Danish Academy in 1797, and it was published in 1799. Wessel came to it from a practical direction: he wanted a convenient way to handle directions and lengths in surveying. Because his paper was written in Danish and appeared outside the main mathematical centres, it was almost completely ignored for about a century. Argand, a Paris bookkeeper with no academic position, reached the same idea independently, and his short booklet also attracted little attention at first.

What finally settled the matter was authority. In 1831 Gauss published his own account of the geometric representation and brought the name "complex numbers" into general use. When the leading mathematician of Europe treated these quantities as points in a plane, the question of whether they were respectable was effectively closed. It is a slightly uncomfortable lesson: the same idea, from a surveyor, a bookkeeper and a famous professor, received very different attention.

Euler's formula e^(ix) = cos(x) + i sin(x) — and the special case e^(iπ) + 1 = 0, sometimes called the most beautiful equation in mathematics — showed that imaginary exponents described rotation in the complex plane. These were not isolated tricks. They were a deep connection between algebra, geometry, and analysis.

## Where they appear today

Engineering uses complex numbers constantly. Alternating current circuits are analysed using impedance Z = R + jX, where the imaginary component represents the phase shift introduced by capacitors and inductors. Signal processing and control systems use the Fourier transform, which decomposes a signal into complex exponentials. Quantum mechanics describes quantum states as vectors in a complex Hilbert space; the Schrödinger equation itself is complex.

I like this history because it shows how knowledge sometimes grows. A strange idea appears, people resist it because it does not fit the old picture, and then someone asks a better question: not "Is this real in the way I already understand reality?" but "Is this idea consistent, useful, and mathematically meaningful?" That question, taken seriously, can change everything.
