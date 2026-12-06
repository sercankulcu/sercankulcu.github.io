---
title: 'Tactical Environment Software'
excerpt: "How tactical software fuses maps, weather and surveillance into one picture, and why interoperability and interface design matter as much as the data."
date: 2007-08-02
permalink: /posts/2007/08/tactical-environment-software/
tags:
   - career
   - software
---

Digital maps have had a remarkable couple of years. Google Earth put satellite imagery on ordinary home PCs in 2005, and in May this year Google Maps started showing street-level photographs of a few American cities. Earlier this year Google also offered KML, the file format behind Google Earth, to the Open Geospatial Consortium (OGC) as a candidate open standard. Layers of geographic data that once needed expensive workstations are now something anyone can open in a browser.

I work as a software engineer at a defence technology company, so I see the other side of this trend: software that has to build a map-based picture of a military operation. From the outside it looks like the same kind of product as Google Earth. Inside, the requirements are very different.

<img width="200" height="111" alt="war" src="/images/posts/tactical-environment-software.webp" style="float: left; margin-right: 10px;" />

## A map that has to be trusted

In tactical software the map is the working surface. Terrain, elevation models, roads and imagery come first, often served through OGC interfaces such as Web Map Service (WMS) and Web Feature Service (WFS). On top of them come the symbols. In NATO and the US these follow common rules, APP-6A and MIL-STD-2525B, which define how a friendly armoured unit, a suspected enemy position or a minefield is drawn. The point is that an officer trained on one system can read a screen produced by another.

Then there are positions. The US Army's Blue Force Tracking system puts a GPS receiver and a satellite transceiver in each vehicle and shows friendly units on a digital map in near real time. It was used widely during the 2003 invasion of Iraq, and its main selling point is simple: fewer cases of units mistaking each other for the enemy.

A consumer map can be a little wrong or a little old without serious harm. A tactical map cannot. Every object on it needs to carry not only a position but also a time and a source.

## The age of information

This is where the engineering becomes interesting. A report about a moving vehicle is accurate for a few seconds or minutes and then slowly turns into a guess. A good display shows that ageing clearly, for example by fading or changing the symbol, so that a five-minute-old report is not read as current. Old data that looks fresh gives false confidence, which is worse than an empty map.

Weather adds another layer. Wind, cloud and visibility affect routes, and they also affect sensors. Decision aids such as the Target Acquisition Weather Software (TAWS), used by US military weather teams, take a forecast, a target and a sensor type and estimate the range at which an infrared or night-vision sensor will detect that target. The forecast becomes a number a planner can use.

## Many systems, one picture

No tactical system works alone. A fire support system such as the US Army's AFATDS passes target data to artillery and receives reports back. In the air and at sea, Link 16 shares tracks and mission assignments between aircraft, ships and ground stations over a time-division radio network, so that coalition forces see a common air picture. Each link has its own message formats, update rates and bandwidth limits. Much of the real work in this field is translation: taking a track from one network and representing it correctly in another, without duplicates and without losing who reported it and when.

## The screen and the person

Software can filter, sort and raise alerts much faster than a person can watch a screen. Some systems also suggest likely enemy courses of action using rules. I am cautious about that last part. The data is incomplete, the other side is trying to deceive, and the person at the screen remains responsible for the decision.

So interface design is not decoration here. If every symbol has the same visual weight, the one that matters is lost. Alert thresholds that are too sensitive teach users to ignore alerts. The operator may be tired, in a moving vehicle, and interrupted every few minutes.

What I like about this field is that it uses almost everything a computer engineering degree covers: networks, databases, graphics, real-time processing and human-computer interaction. Google is making maps easy for everyone. The tactical version has to make them reliable under pressure, and that is a harder problem.

**Sources:** [Target Acquisition Weather Software (TAWS), AMS Annual Meeting 2000](https://ams.confex.com/ams/annual2000/webprogram/Paper6148.html), [OGC moves Google's KML closer to a standard (Route Fifty, June 2007)](https://www.route-fifty.com/infrastructure/2007/06/ogc-moves-googles-kml-closer-to-a-standard/310645/)
