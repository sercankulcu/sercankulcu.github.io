---
title: The Kinect Sensor Reaches Consumers
excerpt: "How Kinect worked, from its structured-light depth camera to skeletal tracking by machine learning, and how researchers used it beyond games."
date: 2010-11-15
permalink: /posts/2010/11/the-kinect-sensor-reaches-consumers/
tags:
  - technology
  - computing-history
  - history
---

Microsoft released Kinect for the Xbox 360 on November 4, 2010 in North America, at $149.99 with the Kinect Adventures game, or $299 bundled with a 4 GB console as well. It sits under or above the TV and needs roughly six feet of free floor between the player and the sensor. Microsoft's pitch is "you are the controller": no buttons, no wand, just your body and your voice.

## Three sensors in one bar

Inside the black bar are three separate devices. There is an ordinary colour camera at 640×480 and 30 frames per second, a depth camera, and an array of four microphones that can tell which direction a voice comes from and filter out the sound of the TV.

The depth camera is the important part, and it is based on technology from PrimeSense, a small Israeli company. An infrared projector throws a fixed pattern of thousands of dots across the room. An infrared camera, a few centimetres away, looks at the pattern. A dot that lands on something close to the sensor appears shifted compared with where it would land on a far wall, and from that shift the hardware calculates distance. The result is a depth map, about 320×240 points thirty times per second, in which every pixel says how far away that part of the scene is. Because it uses its own light, it works in a dark living room as well.

On top of the depth map, Microsoft's software finds people and fits a skeleton of 20 joints to each body, again at 30 frames per second. It tracks two active players at a time. The method comes from machine learning: software trained on a huge collection of images of human poses works out which body part each piece of the depth map probably belongs to. Doing this in real time, on cheap hardware, in ordinary homes, is an impressive result.

## The open driver race

The most interesting story so far has not been about games. On launch day, the electronics company Adafruit offered a prize for the first open-source driver that could read Kinect's data on a normal PC. Microsoft's first reaction, given to CNET, was that it does not condone modifying its products and would work with law enforcement to keep Kinect tamper-resistant. Adafruit answered by raising the prize, finally to $3,000. On November 10, six days after launch, Hector Martin published a working driver, and the prize was his. Microsoft has since said that plugging the device into a PC is not really "hacking", because the hardware is not modified.

Within a week, videos of people drawing in 3D space and controlling software with their hands started to appear online.

## My view

I am not sure Kinect will change how most people play games; many of the launch titles are simple party games, and the lag is noticeable. But as a sensor it is remarkable. A depth camera used to be laboratory equipment costing thousands of dollars. Now one costs $150, is sold in supermarkets, and talks to a laptop over USB. For anyone who works on robotics, vision or interaction, that price drop matters far more than the games. I expect that the most important Kinect software will not come from Microsoft.

## Afterwards

In 2011 Microsoft's researchers published the tracking method: a random decision forest, trained on hundreds of thousands of mostly synthetic depth images, that labels every pixel with a body part. Universities and researchers went on to use Kinect for simultaneous localization and mapping (SLAM) in robotics, real-time 3D reconstruction, prosthetics control and rehabilitation monitoring. Within 60 days of launch, Microsoft said Kinect had sold 8 million units, which made it the fastest-selling consumer electronics device at the time. The Kinect SDK for Windows was released in June 2011, and Microsoft's own KinectFusion project for real-time 3D reconstruction appeared in 2011. Apple bought PrimeSense in November 2013 for about $345 million, and the technology later appeared in the iPhone X TrueDepth camera (2017) used for Face ID.

**Sources:** [Success! Kinect Sells Ten Million Worldwide (Microsoft)](https://learn.microsoft.com/en-us/archive/blogs/los_angeles/success-kinect-sells-ten-million-worldwide), [The bounty is now $3k (Adafruit, November 8, 2010)](https://blog.adafruit.com/2010/11/08/the-bounty-is-now-3k-software-giant-says-engineers-linking-of-camera-based-system-to-windows-7-pc-does-not-constitute-hacking/), [New Xbox 360, Kinect Sensor and Kinect Adventures (Microsoft, July 2010)](https://news.microsoft.com/source/2010/07/20/new-xbox-360-kinect-sensor-and-kinect-adventures-get-all-your-controller-free-entertainment-in-one-complete-package/)
