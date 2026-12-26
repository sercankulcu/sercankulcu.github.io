---
title: 'The Mandelbrot Set'
date: 2025-10-11
description: "Iterating z squared plus c draws the Mandelbrot set, explained through the escape radius, bulbs as stable cycles, connectedness and Julia sets."
permalink: /nature/122-the-mandelbrot-set/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 122
tags:
   - mandelbrot-set
   - fractals
   - mathematics
   - iteration
   - chaos
---

One short equation produces an image of almost impossible complexity:

$$
z_{n+1}=z_n^2+c
$$

Start with $$z_0=0$$, choose a complex number $$c$$, and apply the rule again and again. If the resulting sequence stays bounded, $$c$$ belongs to the **Mandelbrot set**. If it runs off to infinity, it does not. That is almost the entire definition. The surprise is what this rule draws when we test every point of a plane.

## Points, Orbits and the Escape Radius

A complex number has the form $$c=a+bi$$, where $$i^2=-1$$. We can draw it as a point in a plane: the real part $$a$$ is the horizontal coordinate and the imaginary part $$b$$ is the vertical one. The Mandelbrot set is a region of this complex plane.

For a chosen $$c$$, the first steps of the iteration are

$$
z_1=c,\qquad z_2=c^2+c,\qquad z_3=(c^2+c)^2+c,
$$

and so on. This sequence is called the orbit of zero. For some values of $$c$$ it stays inside a limited region forever; for others it grows without bound. So every point of the picture stands for a whole history of iteration, and the set is really a map of long-term behaviour.

A useful fact makes this map computable. If at any step

$$
\lvert z_n\rvert>2,
$$

then the orbit is certain to escape to infinity. A program therefore never needs to iterate forever for points outside the set: as soon as the magnitude passes 2, the answer is known. This is the escape radius, and it is the reason the set can be drawn at all.

## The Shape and Its Boundary

The overall shape is familiar from posters: a large heart-shaped body, called the main cardioid, with a round bulb attached on its left and smaller bulbs sprouting all around. Zooming into the edge reveals filaments, spirals, branching structures and, again and again, tiny copies of the whole set. These mini-Mandelbrots are not exact copies, as the small pieces of the Koch curve are. Each one sits inside its own new decorations, so the set repeats its themes without ever becoming the same everywhere.

The boundary has structure at every scale. However far we zoom, it never smooths out into a simple line. In 1998 Mitsuhiro Shishikura published a proof that the boundary has Hausdorff dimension 2, the largest possible value for a curve in the plane. At the same time the set itself is bounded and has a finite area, estimated at about 1.506. A finite object can have an edge of unlimited intricacy.

Another key property is that the set is connected: it forms one single piece. Early computer plots made this look doubtful, because many parts seemed to float as separate islands. In 1982 Adrien Douady and John Hubbard proved that every one of these islands is joined to the main body by filaments too thin for the plots to show.

The bulbs are not decoration. For values of $$c$$ in the main cardioid, the orbit of zero settles towards a single attracting fixed point. In the large bulb to its left, it settles into a cycle that alternates between two values; this period-2 bulb is a disc of radius $$\frac{1}{4}$$ centred at $$-1$$. Other bulbs correspond to cycles of period 3, 4, 5 and higher. The picture is therefore a catalogue of stable behaviours. Near the boundary, tiny changes in $$c$$ can switch an orbit from converging to cycling, to wandering chaotically, to escaping. The border is where these regimes meet, which is why the most complicated structure is found there.

## Julia Sets: Two Kinds of Plane

The Mandelbrot set has close relatives, the **Julia sets**, named after Gaston Julia, who studied them with Pierre Fatou around 1918, long before anyone could draw them. Fix one value of $$c$$ and iterate the same rule

$$
z_{n+1}=z_n^2+c
$$

from many different starting values $$z_0$$. Some starting points stay bounded and some escape. The boundary between the two groups is the Julia set for that $$c$$.

The difference between the two objects is subtle but important. The Mandelbrot set lives in **parameter space**: each point is a value of $$c$$, always started from zero. A Julia set lives in **dynamical space**: $$c$$ is fixed and each point is a starting value $$z_0$$. There is one Mandelbrot set but infinitely many Julia sets, one for every $$c$$.

The two are linked by a famous result. When $$c$$ lies inside the Mandelbrot set, its Julia set is connected. When $$c$$ lies outside, the Julia set breaks into a scattered dust of points. So the Mandelbrot set works as an index for the whole family: it tells you, for each parameter, whether the corresponding Julia set is one piece or dust.

## Drawing It With a Computer

Julia and Fatou had the theory but no pictures. The Mandelbrot set became famous only when computers made the enormous amount of repeated arithmetic practical. Robert Brooks and Peter Matelski made a rough printout of it in 1978, and Benoit Mandelbrot, working at IBM, produced much better images in 1980. The definition is tiny; the image needs millions of iterations.

The standard method is the escape-time algorithm:

1. treat each pixel as a value of $$c$$,
2. set $$z=0$$,
3. repeat $$z=z^2+c$$,
4. stop if $$\lvert z\rvert>2$$ or a maximum number of iterations is reached,
5. record how many steps were taken.

The black interior in most pictures shows points that did not escape within the iteration limit. The colours outside usually show how quickly points escaped. These colours are choices made by the programmer, not properties of the mathematical set.

This also means every image is an approximation. A point that has not escaped after 1,000 iterations might escape after 10,000. The set itself is an exact mathematical object; our picture is a finite sample of it, at limited resolution and limited depth. Visualisation suggests structure, and proof establishes it, as the connectedness question showed. In this sense the computer works like a microscope. It does not invent the set; it lets us see consequences of the definition that no one could work out by hand.

The pictures often remind people of coastlines, plants, clouds or seashells, and the spirals look almost organic. This does not mean nature secretly runs on $$z^2+c$$. It means that repeated nonlinear processes tend to produce similar visual motifs, whatever they are made of. The Mandelbrot set is the clearest case of a lesson that runs through this whole chapter: a simple cause does not guarantee a simple result. Nobody put the spirals and the mini-copies into the equation by hand. They were already there, waiting in the iteration, and the boundary is where they gather.
