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

Microsoft launched Kinect for Xbox 360 on November 4, 2010 in North America, priced at $149.99 standalone or $299 bundled with an Xbox 360 and Kinect Adventures. The device sat below or beside a TV and required approximately 6 feet of clearance between the player and the sensor.

The Kinect hardware combined three sensor units: a VGA RGB camera (640×480, 30 fps), a structured-light infrared depth camera (320×240, 30 fps), and a four-microphone array with beamforming. The depth system used PrimeSense's technology — an infrared projector casting a known dot pattern across the room, with the IR camera measuring dot displacement caused by surface depth (parallax effect) to compute a real-time depth map. The software stack converted raw depth data into a 20-joint skeletal model updated at 30 fps using a random decision forest classifier trained on millions of synthetic human pose images — a machine-learning approach that was novel for real-time embedded gesture recognition at consumer price points.

Within days of launch, Adafruit Industries had offered a $3,000 bounty for the first open-source driver (won by Hector Martin on November 10, 2010, six days after launch). Universities and researchers used Kinect for simultaneous localization and mapping (SLAM) in robotics, real-time 3D reconstruction, prosthetics control, and rehabilitation monitoring.

## Afterwards

Within 60 days of launch, Microsoft said Kinect had sold 8 million units, making it the fastest-selling consumer electronics device at the time, faster than the iPhone or iPad had sold in comparable launch windows. The Kinect SDK for Windows was released in June 2011, and Microsoft's own KinectFusion project for real-time 3D reconstruction appeared in 2011. PrimeSense, the Kinect depth camera maker, was acquired by Apple in November 2013 for approximately $345 million, and the technology later appeared in the iPhone X TrueDepth camera (2017) used for Face ID.

**Sources:** [Success! Kinect Sells Ten Million Worldwide (Microsoft)](https://learn.microsoft.com/en-us/archive/blogs/los_angeles/success-kinect-sells-ten-million-worldwide)
