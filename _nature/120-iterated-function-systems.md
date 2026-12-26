---
title: 'Iterated Function Systems'
date: 2025-10-09
description: "A few shrinking maps applied again and again draw the Sierpiński triangle and Barnsley's fern, through Hutchinson's operator and the chaos game."
permalink: /nature/120-iterated-function-systems/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 120
tags:
   - iteration
   - fractals
   - recursion
   - geometry
---

A fern can be generated from a handful of equations, without drawing a single leaf and without storing a single pixel. All it takes is a small set of geometric transformations applied again and again. This is the idea behind an **iterated function system**, or **IFS**, and it shows one of the central themes of this chapter in its clearest form: a short rule can generate a vast structure.

## Shrinking Copies

A geometric transformation moves points: it can translate, rotate, scale, reflect or shear them. An IFS uses several transformations at once, and classic IFS theory uses **contractions**, maps that bring any two points closer together by at least some fixed ratio. A typical contraction shrinks the whole plane to half its size and then moves the result somewhere.

Take three such maps. Each shrinks the plane by one half, and each moves the result toward a different corner of a triangle. Apply all three to a filled triangle and you get three half-size triangles in the corners, with the middle missing. Apply all three again to that picture and you get nine smaller triangles. Repeated forever, this produces the **Sierpiński triangle**, an exactly self-similar shape whose empty center appears at every scale. The whole fractal is encoded in three short rules.

Mathematically, an IFS is a finite set of maps:

$$
f_1,f_2,\ldots,f_n
$$

In 1981 the Australian mathematician John Hutchinson showed how to treat them as a single operation on sets. Instead of applying one map to one point, we apply all of them to a whole set and take the union:

$$
F(S)=f_1(S)\cup f_2(S)\cup\cdots\cup f_n(S)
$$

When every $$f_i$$ is a contraction, this combined operator is itself a contraction on the space of shapes (closed, bounded and not empty), and by Banach's fixed-point theorem it has exactly one fixed shape. Repeated application converges to that shape from any starting set. The fractal is an attractor in the sense of the earlier essays: start with a square, a circle or a single dot, and the images converge to the same limit. The initial detail is forgotten; only the rules matter.

The limit $$A$$ is the set that the operator leaves unchanged:

$$
A=f_1(A)\cup f_2(A)\cup\cdots\cup f_n(A)
$$

This equation is self-similarity written formally: the whole is made of transformed copies of itself. It is also a recursive definition, the same structure found in recursive functions and branching grammars, in which something is defined in terms of smaller versions of itself.

## The Barnsley Fern

The maps used in practice are usually **affine transformations**. In two dimensions such a map can be written:

$$
\begin{pmatrix}
x'\\
y'
\end{pmatrix}
=
\begin{pmatrix}
a & b\\
c & d
\end{pmatrix}
\begin{pmatrix}
x\\
y
\end{pmatrix}
+
\begin{pmatrix}
e\\
f
\end{pmatrix}
$$

The matrix controls scaling, rotation and shear, and the vector controls translation. Each map therefore needs six numbers.

Michael Barnsley made the method famous with the fern that carries his name, presented in his 1988 book *Fractals Everywhere*. It uses just four affine maps, 24 numbers in all. One squeezes everything onto a thin vertical line and draws the stem. One shrinks the whole fern slightly, rotates it a little and moves it up, so that the fern is made of a copy of itself sitting on top of the lowest pair of leaflets. The other two produce those lowest leaflets on the left and right, each a smaller tilted copy of the whole fern. Every leaflet is therefore a small fern, made of smaller ferns, and the image looks surprisingly like a real fern.

How do we find maps that produce a given shape? Barnsley's **collage theorem** gives the practical answer: if the transformed copies of a shape cover that shape closely, like a collage, then the attractor of those maps will be close to the shape. Designing an IFS becomes a matter of tiling a target with shrunken copies of itself.

## The Chaos Game

The deterministic construction, applying every map to every piece, quickly becomes expensive, because the number of pieces multiplies at each step. Barnsley popularized a cheaper method with the playful name **the chaos game**. Start with any single point. Then repeat:

1. choose one of the maps at random,
2. apply it to the current point,
3. plot the new point.

After a few initial points, which are discarded, the plotted points fall on the attractor, and after tens of thousands of steps the picture fills in. For the Sierpiński triangle the rule is easy to try by hand: pick a corner at random and move halfway from your current point toward it. No single step is predictable, yet the cloud of points forms a precise structure, because whatever the random choices, the points end up on the attractor or too close to it for the eye to tell. Randomness chooses the order in which the shape is explored; the maps alone decide the shape.

The maps can be chosen with different probabilities, and this affects how quickly each part fills in. In the Barnsley fern, the map that copies the whole fern upward is chosen 85 percent of the time, each leaflet map 7 percent, and the stem map only 1 percent. The geometry comes from the maps, but the density of points, and so how the image looks after a given number of steps, depends on the weights.

## Compression, Models and Mechanisms

If a fern needs only 24 numbers, perhaps other images can be stored the same way. This idea led to **fractal image compression**, developed in the late 1980s and early 1990s by Barnsley and his student Arnaud Jacquin. The method searches an image for regions that look like shrunken, transformed versions of other regions and stores only the transformations. It worked well for some images, but encoding was slow, and methods such as JPEG came to dominate. The underlying idea is still valuable: an image can be described not by listing its details but by storing a rule that generates them. This is a form of algorithmic compression, a theme that returns later in the discussion of computation and information.

An IFS has no picture of a fern inside it; it stores transformations, and iteration produces the picture. In this respect it resembles development and recursive growth more than drawing. Still, a model that reproduces a form does not necessarily reproduce the process that made it. Real ferns do not grow by applying affine maps to themselves. The IFS captures a geometric regularity of ferns, the fact that each frond is built from smaller frond-like parts, but it is not a biological theory, and similar output does not mean the same mechanism.

The basic framework produces exact self-similarity, while natural forms are noisy. To come closer to nature, the framework can be extended. In a **random IFS**, the maps or their parameters vary by chance, which produces statistical self-similarity and more natural textures. Nonlinear maps can replace affine ones. **Fractal interpolation functions**, also introduced by Barnsley, pass exactly through a set of given data points while remaining rough between them, a reminder that fitting data does not always require a smooth curve.

What iterated function systems change is our sense of what a complex shape requires. It seemed natural to think that a complex shape needs a complex description. An IFS shows that repetition, contraction and recursion can produce great complexity from a very compact rule. The fern was never stored anywhere as a picture. It was stored as a few transformations and the instruction to repeat them.
