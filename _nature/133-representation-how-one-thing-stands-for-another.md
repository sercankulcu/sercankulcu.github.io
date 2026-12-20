---
title: 'Representation: How One Thing Stands for Another'
date: 2025-10-22
description: "Korzybski, Borges and Beck's Underground map show that representation works by keeping useful structure, a theme followed into place cells and teleosemantics."
permalink: /nature/133-representation-how-one-thing-stands-for-another/
chapter: 8
chapter_title: 'Information and Representation'
order: 133
tags:
   - representation
   - symbols
   - models
   - meaning
   - cognition
---

A map represents a city, a photograph represents a scene, an equation represents the motion of a planet. Representation is one of the most powerful tools of intelligence, because it lets us work on a stand-in instead of the thing itself. You can plan a journey on a map without walking the streets, or test a bridge design on paper before pouring concrete. The essay on symbols described three classic ways a sign can relate to what it stands for: resemblance, causal connection and convention. This essay looks at representation more broadly, as something we build and use, and asks what makes a representation good.

## The Map Is Not the Territory

The phrase "the map is not the territory" comes from the Polish-American philosopher Alfred Korzybski, who used it in 1931. A map, a word and a model are all different from what they describe, and that difference is exactly what makes them useful. Jorge Luis Borges took the opposite case to its absurd end in his very short story "On Exactitude in Science" (1946): cartographers draw a map of an empire at full scale, as large as the empire itself, and later generations find it useless and leave it to rot in the desert. A representation that kept every detail would be as hard to use as the world.

Resemblance alone does not explain representation either. A cloud can look like a face without representing anyone, and two identical twins resemble each other without one being a picture of the other. Resemblance helps when it is present, but something else has to make a thing count as standing for another.

## Structure Instead of Appearance

Many of the most useful representations look nothing like their targets. Harry Beck, an engineering draughtsman, redesigned the London Underground map in his spare time, and his version was first printed in 1933. He dropped real distances and geography and drew lines only horizontally, vertically or at 45 degrees, keeping just the order of stations and the points where lines connect. Geographically the map is badly distorted, yet passengers found it far easier to use, and almost every metro map in the world now follows his approach. What it preserves is structure: which station comes after which, and where you can change trains.

Mathematicians describe this as a structure-preserving mapping. In the strongest case, an **isomorphism**, every element and relation of the target corresponds to one in the representation. Most real representations are only partially structure-preserving, but the principle is the same. A circuit diagram ignores the physical layout of the wires and keeps the electrical connections. A graph data structure of nodes and edges can stand for roads, friendships, software dependencies or computer networks; the same formal structure fits very different domains, and only interpretation decides which one it describes.

Mathematics is the extreme case. The equation

$$
F=ma
$$

relates force, mass and acceleration. The symbols are not forces, and they do not look like anything. Their value lies in a pattern of relations that applies equally to a falling apple, a car braking and a rocket leaving orbit.

## Selective by Design

Every useful representation leaves things out, and the choice of what to leave out depends on the purpose. A world map shows countries, a city map shows streets, a floor plan shows rooms; none is best for every question. A medical scan gives up natural colour to show the contrast between tissues. A photograph takes one viewpoint, and every flat map uses a projection that distorts something, area, angle or distance, because a sphere cannot be flattened without distortion. This does not make representations arbitrary. It means their **fidelity** is relative to a purpose: the right question is not "Is it complete?" but "Does it preserve what matters here?"

Selection also explains why idealised models work. There are no frictionless planes, point masses or perfectly rational buyers, yet models built on them explain a great deal. A model can be literally false in some respects and still highly informative, provided the features it gets right are the ones that drive the behaviour we care about. Truth in a representation is not the same as detail.

Different purposes also justify several representations of the same thing. A molecule of water can be written as $$H_2O$$, drawn as a structural diagram showing the bond angle, built as a three-dimensional model or described by a quantum state. Each reveals something the others hide. In science this pluralism is normal, and much practical work consists of translating between representations: turning coordinates into a map, equations into a graph, text into bytes. A good representation often compresses as well. Instead of storing every pixel of a circle, you can store its centre and radius, and two numbers capture the whole shape.

Abstraction is selection applied to the representation itself. Many differently shaped marks count as the letter `A`, and a pedestrian sign shows a simplified figure that stands for any pedestrian, not one particular person. Treating different physical tokens as instances of one type is what lets one symbol apply to many cases.

## Representation Inside Brains and Machines

Representations also guide action. A navigation app represents roads so that it can choose a route; a motor plan in the brain represents a movement before it happens. Neuroscientists say that a neuron "represents" the orientation of an edge, a location in a room or a sound frequency when its activity varies reliably with that feature. In 1971 John O'Keefe and Jonathan Dostrovsky found "place cells" in the rat hippocampus that fire when the animal is in a particular location, work that later earned O'Keefe a share of the 2014 Nobel Prize. But no neuron contains a tiny picture. The representation is inferred from reliable relations and from the role the activity plays in behaviour, and whether mental representations are symbolic, distributed patterns or sensorimotor states is still debated.

Can something represent without any mind to interpret it? Biology suggests that it can, at least in a functional sense. A receptor responds differently to different molecules, and DNA sequences have effects that depend on cellular machinery. One philosophical approach, **teleosemantics**, developed especially by Ruth Millikan in the 1980s, says that a signal represents what it has the biological function of indicating, a function shaped by natural selection. A frog's prey-detecting neurons represent flies, on this view, because that is what they were selected to detect, even if they also fire at small dark pellets. The theory is attractive because it explains misrepresentation naturally: the system has gone wrong when it responds in the way that was selected for, but the usual target is absent. It remains controversial, though, because functions can be described in more than one way.

Machines represent in a purely operational sense. A memory address stands for a location, a bit pattern for a number, a data structure for a set of relationships, and none of this requires consciousness. What it does require is a system that uses the relation consistently. A representation is never complete in itself; it works through a combination of the representing thing, a user or mechanism, conventions and context. When representations are moved from one form into another, from text into binary or from sound into digital samples, we need explicit rules for that transformation, which the next essay calls encoding and decoding.
