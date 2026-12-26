---
title: 'Imaginary Numbers'
excerpt: "How imaginary numbers went from Cardano's 'useless' roots to Euler's formula, and why engineers and physicists now rely on them every day."
date: 2012-01-07
permalink: /posts/2012/01/imaginary-numbers/
tags:
  - mathematics
  - history
---

The name "imaginary number" sounds almost like a joke — how can a number be imaginary? The name reflects a history of suspicion. These numbers were useful before anyone was comfortable saying they were real.

The need for them appears when we try to solve equations with no answer among the real numbers. The simplest example:

<img width="200" height="112" alt="imaginary numbers" src="/images/posts/imaginary-numbers.webp" style="float: left; margin-right: 10px;" />

x² + 1 = 0

No real number squared gives −1. The real numbers have no solution. The first serious mathematician to work with square roots of negative numbers in calculation was Girolamo Cardano. In his 1545 book *Ars Magna*, he asked for two numbers whose sum is 10 and whose product is 40, and arrived at 5 + √−15 and 5 − √−15. He showed that they work if you follow the rules of calculation, but called the result as subtle as it is useless. He did not explain why it works.

The term "imaginary" came from René Descartes in 1637, used dismissively. Gottfried Wilhelm Leibniz in 1702 called them "a fine and wonderful recourse of the divine spirit, almost an amphibian between being and not being."

Leonhard Euler in the 18th century gave the imaginary unit, the number with *i*² = −1, its modern symbol *i*. Together with his work connecting complex numbers to trigonometry, this produced the formula:

e^(ix) = cos(x) + i sin(x)

Setting x = π gives the special case e^(iπ) + 1 = 0, now called Euler's identity, which connects five fundamental mathematical constants in a single equation. Caspar Wessel, Jean-Robert Argand and later Carl Friedrich Gauss gave complex numbers their geometric interpretation around the early 19th century: the complex plane, where real numbers appear on a horizontal axis and imaginary numbers on a vertical one. Multiplication by *i* is geometrically a 90-degree rotation in this plane, which turns out to explain a great deal about why complex numbers are useful.

## How the arithmetic actually works

The rules are short. A complex number has the form a + bi, where a and b are ordinary real numbers. Addition works part by part: (3 + 2i) + (1 − 4i) = 4 − 2i. Multiplication uses the usual rule for brackets, plus one extra fact, *i*² = −1:

(3 + 2i)(1 + i) = 3 + 3i + 2i + 2i² = 3 + 5i − 2 = 1 + 5i

Nothing mysterious happens here. The only new step is replacing *i*² with −1 whenever it appears.

The geometry becomes clear when we write a complex number by its distance from the origin and its angle, instead of its two coordinates. In this polar form, 1 + i has length √2 and angle 45 degrees. Multiplying two complex numbers then has a simple meaning: **the lengths multiply and the angles add.** Multiplying by *i*, which has length 1 and angle 90 degrees, keeps the length and turns the point by a quarter circle. Do it twice and you have turned 180 degrees, which is exactly multiplication by −1. That is why *i*² = −1 is not an arbitrary rule. It says that two quarter turns make a half turn.

Euler's formula fits into the same picture. The expression e^(ix) is the point at angle x on the circle of radius 1. Multiplying e^(ix) by e^(iy) gives e^(i(x+y)), so the rule for exponents, which we already trust, becomes the rule for adding angles. The awkward angle-sum formulas for sine and cosine from trigonometry drop out of a single line of algebra.

This is the main reason engineers like complex numbers. A sine wave is a point moving around a circle, seen from the side. If we represent the wave as a rotating complex number, shifting its phase becomes multiplication by a fixed complex number, and differentiating it becomes multiplication by *i* times the frequency. Differential equations for circuits turn into ordinary algebra.

There is also a way to remove any remaining doubt about whether these numbers "exist". In 1837 William Rowan Hamilton described a complex number simply as an ordered pair of real numbers (a, b), with a defined rule for adding and multiplying pairs. No symbol for √−1 is needed at all. The pair (0, 1) plays the role of *i*, and the rules guarantee that it squares to (−1, 0). Seen this way, complex numbers are built entirely from real numbers, just as fractions are built from whole numbers.

## Why they are not imaginary

By the early 19th century, complex numbers had become indispensable in several areas of mathematics. Augustin-Louis Cauchy developed complex analysis — the study of functions of complex variables — which turned out to be one of the most powerful and beautiful areas of mathematics ever developed.

The applications are not abstract. In electrical engineering, impedance (the complex resistance to alternating current) is expressed as Z = R + jX, where j is the engineering notation for *i*, R is resistance, and X is reactance. The mathematics of alternating current circuits only works cleanly in the complex number system. In signal processing, the Fourier transform — which decomposes a signal into its frequency components — is expressed most compactly using complex exponentials. In quantum mechanics, the Schrödinger equation, which governs how quantum states evolve, requires complex amplitudes; the probabilities we observe are the squared magnitudes of those complex numbers.

I like the history of imaginary numbers because it illustrates a pattern that appears throughout mathematics. Sometimes a problem cannot be solved inside the system we already have. The right response is not to try harder within the existing rules, but to expand the rules — to enlarge the number system to include what was previously impossible. The expanded system then turns out to have more structure and more applications than the original. A number that once looked impossible becomes, a few generations later, a fundamental tool that engineers use every day.
