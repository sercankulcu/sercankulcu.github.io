---
title: Google Street View Appears
excerpt: "Google Street View's 2007 launch in five US cities: the camera and sensor pipeline, the privacy backlash and blurring, and the computer vision it later fed."
date: 2007-05-25
permalink: /posts/2007/05/google-street-view-appears/
tags:
  - technology
  - computing-history
  - history
---

Google added a new button to Google Maps today, May 25, 2007. It is called Street View, and in five US cities, San Francisco, New York, Las Vegas, Miami and Denver, it lets you drop down from the map to street level and look around in a 360-degree photograph. Click an arrow on the road and you move to the next photograph, a few metres further on. After a few minutes of "walking" through San Francisco, the usual top-down map suddenly feels flat.

## How the pictures are made

The idea is simple, but the engineering behind it is not. The imagery comes from cars with camera systems on the roof. Some of it was captured by Immersive Media, whose Dodeca 2360 camera has eleven lenses pointing in different directions and records a full sphere at once. Google has also been building its own camera cars. Each car also records its position with GPS, its orientation with an inertial measurement unit, and distances with laser rangefinders.

Turning this raw material into something you can click through takes a long pipeline:

- the images from the different cameras must be matched in time, because they are not taken at exactly the same moment;
- lens distortion and colour differences between cameras must be corrected;
- the pictures are stitched into one panorama, usually stored as an equirectangular image, a flat projection of the whole sphere;
- GPS and inertial data are combined to place each panorama at the right point on the map, even where tall buildings disturb the GPS signal;
- finally everything is compressed and cut into tiles for delivery over the web.

Multiply this by every few metres of road in five cities and it becomes a very large data problem. It is the kind of project that only a company with Google's storage and processing capacity can attempt at this scale.

## Not the first, but the most ambitious

Street-level photographs on a map are not completely new. Amazon's A9 search engine offered "BlockView" photographs of US city streets in 2005 and 2006, and Google's project grew out of research at Stanford on capturing city blocks with cameras. Microsoft's Live Search Maps has "bird's eye" views taken from aircraft at an angle. What is different about Street View is the full 360-degree view, the smooth movement from one point to the next, and the direct link with Google Maps, which already has a huge number of users.

## The privacy question

My first reaction, after the fun, was a little uneasy. The images are taken in public streets, but they are sharp. In some views you can recognise faces, read number plates and see people walking into buildings or standing in their front gardens. Nothing is blurred in this first release. A person photographed in front of a clinic, a bar or someone else's house did not choose to be on a public website.

Legally, taking photographs in a US street is generally allowed. But the law was written for a person with a camera, not for a company that photographs every street and puts the result online for the whole world. I suspect the rules will be very different in Europe, where privacy laws are stricter. I think Google will have to find an automatic way to hide faces and plates, and that is a hard computer vision problem by itself.

Still, this is one of the most impressive things I have seen on the web this year. It shows what happens when cameras, positioning sensors, cheap storage and a fast network are put together for one purpose: the map becomes a place you can visit.

## Afterwards

Privacy complaints followed soon after launch. In 2008 Google started to blur faces and licence plates automatically. As Street View expanded to Australia, Japan, New Zealand and Europe in 2008–2009, each region raised its own questions: Greece temporarily stopped Google's photography in 2009, and in Germany about 244,000 households asked for their homes to be blurred before the service launched there in November 2010. Google later added a backpack camera, the Trekker, for trails and other places cars cannot reach, and indoor imagery of museums and shops. The images also became training data for computer vision: in 2013–2014 Google researchers described a neural network that read house numbers from Street View images with about human-level accuracy, and similar systems were used to read street signs for map updates. By 2019 Google reported that Street View covered more than 10 million miles of roads.

**Sources:** [Google's Street View imagery now covers 10 million miles (Gizmodo)](https://gizmodo.com/googles-covered-a-whopping-10-million-miles-in-street-v-1840426388)
