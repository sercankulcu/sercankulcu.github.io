---
title: 'Imaginary Numbers'
excerpt: "How imaginary numbers went from Cardano's 'useless' roots to Euler's formula, and why engineers and physicists now rely on them every day."
date: 2012-01-07
permalink: /posts/2012/01/imaginary-numbers/
tags:
  - mathematics
  - history
---

Find two numbers whose sum is 10 and whose product is 40.

<img width="200" height="112" alt="imaginary numbers" src="/images/posts/imaginary-numbers.webp" style="float: left; margin-right: 10px;" />

It looks like a school exercise, but try it. 4 and 6 give 24, and 5 and 5 give 25, which is already the largest product you can get. There is no such pair among the ordinary numbers.

Girolamo Cardano asked this question in his book *Ars Magna* in 1545, and he answered it anyway: 5 + √−15 and 5 − √−15. The sum is clearly 10, since the strange parts cancel. For the product, the usual rules of calculation give 25 − (−15), which is 40. The answer works, provided that nobody asks what the square root of −15 is. Cardano showed the calculation, called the result as subtle as it is useless, and did not explain why it works.

## Two centuries of bad names

The trouble is easy to see in the simplest equation of this kind, x² + 1 = 0. A positive number has a positive square, and so has a negative one, so no real number can give −1. Mathematicians went on using the forbidden roots because they led to correct results, but they did not like them. René Descartes called them "imaginary" in 1637, and he did not mean it as praise. In 1702 Gottfried Wilhelm Leibniz was more poetic. For him they were "a fine and wonderful recourse of the divine spirit, almost an amphibian between being and not being."

In the 18th century Leonhard Euler gave the amphibian its modern symbol: *i*, the number with *i*² = −1. The rest is ordinary algebra. A complex number has the form a + bi, where a and b are real. You add two of them part by part, and you multiply them with the usual rule for brackets, replacing *i*² with −1 whenever it appears:

(3 + 2i)(1 + i) = 3 + 3i + 2i + 2i² = 3 + 5i − 2 = 1 + 5i

So the calculation was safe. But what was being calculated?

## A quarter turn

The answer came around the beginning of the 19th century from Caspar Wessel, Jean-Robert Argand and later Carl Friedrich Gauss, and it is a picture. Put the real numbers on a horizontal line and the imaginary ones on a vertical line through zero. Now a + bi is a point in a plane, a steps to the side and b steps up. Instead of these two steps, you can also describe the point by its distance from zero and its angle. The number 1 + i, for example, has length √2 and angle 45 degrees.

In this description multiplication becomes very simple: **the lengths multiply and the angles add.**

The number *i* has length 1 and angle 90 degrees. Multiplying by it changes no length and turns everything by a quarter of a circle. Do it twice and you have made a half turn, and a half turn takes 1 to −1. That is all *i*² = −1 says. There is no number on the line that does this, because on a line you cannot turn.

Cardano's two numbers are easy to find in this plane. They are 5 steps to the right, one about 3.87 above the line and the other the same distance below it. Both have length √40. Their angles are about 37.8 degrees up and 37.8 degrees down. Multiply them, and the lengths give 40, while the angles cancel and bring us back to the real line. His useless answer was a short trip away from the line and back again.

If the picture is still not convincing, there is a dry alternative. In 1837 William Rowan Hamilton described a complex number simply as a pair of real numbers (a, b), with fixed rules for adding and multiplying pairs. The square of (0, 1) is then (−1, 0), and nobody has to write √−1 at all. Complex numbers are built from real numbers in the same way that fractions are built from whole numbers.

## Why engineers like them

Now let the point move. Euler had found the formula

e^(ix) = cos(x) + i sin(x)

which describes the point at angle x on a circle of radius 1. With x = π the point has made a half turn and stands at −1, so e^(iπ) + 1 = 0. This is the famous identity which brings five important constants together in one line. The formula also has more practical uses. Since e^(ix) times e^(iy) is e^(i(x+y)), the difficult formulas for the sine and cosine of a sum follow from one line of algebra.

A sine wave is what you see when you look at such a moving point from the side. An alternating current is a sine wave, so an electrical engineer can replace it with a point going round a circle. To shift the wave in time, you multiply by a fixed complex number. To differentiate it, you multiply by *i* times the frequency. Differential equations for a circuit turn into ordinary algebra.

Suppose that a coil has a resistance of 3 ohms and, at the frequency we use, a reactance of 4 ohms. An engineer writes Z = 3 + 4j, with j in place of *i*. The length of this number is 5, so the coil limits the current like 5 ohms, and its angle is about 53 degrees, which is how far the current falls behind the voltage. One complex number has answered both questions.

The same idea carries the Fourier transform, which splits a signal into its frequencies and is written most compactly with these turning points. Physics goes further still. In quantum mechanics the Schrödinger equation works with complex amplitudes, and the probabilities we observe are the squares of their lengths. The pure mathematicians were well served too: Augustin-Louis Cauchy built complex analysis, the study of functions of these numbers, and it became one of the most powerful and beautiful parts of mathematics.

## A larger system

I like this history because the same thing happens again and again in mathematics. A problem has no solution inside the system we have. Trying harder does not help, since no patience will make 5 times 5 larger than 25. What helps is to enlarge the system, and the larger one often turns out to have more order in it than the old one.

Only the name was never repaired. Descartes' small insult is still in every textbook, and it still makes people ask how a number can be imaginary. It is a fair question, and the coil has a good answer to it.
