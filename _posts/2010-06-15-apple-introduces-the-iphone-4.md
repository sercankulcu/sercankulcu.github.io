---
title: Apple Introduces the iPhone 4
excerpt: "The iPhone 4 on the day pre-orders opened: the Retina Display and what it means for app developers, the A4 chip, FaceTime, and AT&T's new capped data plans."
date: 2010-06-15
permalink: /posts/2010/06/apple-introduces-the-iphone-4/
tags:
  - hardware
  - software
  - computing-history
---

Pre-orders for the iPhone 4 opened today, a week after Steve Jobs presented it at WWDC on June 7. It goes on sale in the United States on June 24, at $199 for 16 GB and $299 for 32 GB on a two-year contract, and the older iPhone 3GS drops to $99. Few product launches have had less surprise left in them. In April, Gizmodo published photos of a prototype that an Apple engineer had lost in a bar, so most of us knew what it looked like long before the keynote. Even so, the details turned out to be more interesting than the leak.

## A new design

The iPhone 4 drops the curved plastic back of the 3GS. It is a flat sandwich of chemically strengthened glass on the front and back, held by a stainless-steel band around the edge. At 9.3 mm thick, Apple calls it the thinnest smartphone in the world. The steel band is not only decoration: it is split into sections that act as the phone's antennas, one for Wi-Fi, Bluetooth and GPS and one for the mobile network. It is a clever way to save space inside the case. Whether it works well when a hand covers it is something we will only learn when people start using the phone.

Inside is the A4, the same Apple-designed system-on-chip that powers the iPad. Teardowns of the iPad show an ARM Cortex-A8 CPU and a PowerVR SGX535 graphics core, so the parts are licensed, but the chip is Apple's own. This is the result of Apple buying the chip design company P.A. Semi in 2008. Designing its own processors lets Apple tune power use for its software instead of choosing from the same catalogue as every other phone maker, and I think this will matter more over the years than any single feature of this phone. Apple also promises better battery life, with up to seven hours of 3G talk time, and has added a three-axis gyroscope for games and motion control. The phone uses the smaller micro-SIM card.

## The Retina Display

The screen is the headline. It keeps the 3.5-inch size but has four times as many pixels as before: 960 × 640, or 326 pixels per inch, on an IPS panel with wide viewing angles. Jobs argued that at about 300 ppi, held 10 to 12 inches from the eye, individual pixels can no longer be seen, so text looks as sharp as print. Hence the name "Retina".

From the early hands-on reports I have read, the effect is real; small text is visibly cleaner. For comparison, Samsung's Galaxy S, announced in March and due this summer, has a larger 4-inch Super AMOLED screen at 800 × 480. It has fewer pixels per inch but deeper blacks and stronger contrast, because each OLED pixel makes its own light.

## What the screen means for developers

The Retina Display is also a software story. Apple solved the problem of old apps in a simple way: the screen is exactly twice as wide and twice as tall in pixels, so iOS keeps describing the screen as 320 by 480 "points" and draws each point with four pixels. An app written for the 3GS runs unchanged and fills the screen. Text and standard controls drawn by the system become sharp automatically, while bitmap images are scaled up and look soft next to them.

To look right, an app needs a second set of images at double resolution, which iOS picks up through a naming convention: a file called icon@2x.png is used instead of icon.png on the new screen. That is easy for a small app and a real amount of work for a game with hundreds of graphics. It also makes the download bigger, because the app carries both sets and each large image has four times as many pixels. Compared with Android, where developers already deal with many screen sizes and densities, Apple's choice of one clean factor of two is much easier to live with.

## Cameras and FaceTime

The main camera moves to 5 megapixels with an LED flash and records 720p HD video. A new front camera enables FaceTime, Apple's video calling. At launch it works only between two iPhone 4s and only over Wi-Fi, and Apple says it will publish FaceTime as an open standard. The live demo at WWDC had its own trouble: the hall's Wi-Fi was overloaded, and Jobs had to ask the audience to switch off their laptops and phones.

The phone ships with iOS 4, the new name for iPhone OS, which arrives for older models on June 21 and finally adds a limited form of multitasking.

## The cost of owning one

The price on the box is only part of it. On June 7, the same day as the keynote, AT&T ended its unlimited data plan for new customers. New iPhone buyers in the US now choose between 200 MB a month for $15 and 2 GB for $25, and tethering, which iOS 4 supports, costs $20 more. Existing customers can keep their unlimited plans. A phone that is better at video, maps and FaceTime arrives together with a data cap, and I suspect many users will learn what a gigabyte is this summer.

Pre-orders started badly. This morning the AT&T and Apple online stores struggled under the load, and many people could not finish their orders or check whether they were eligible for an upgrade.

## My view

This is the biggest hardware jump since the original iPhone. The screen alone sets a new standard, and I expect other makers will have to follow it. My doubts are practical ones. Glass on both sides sounds fragile for something people drop. FaceTime over Wi-Fi only is a demo more than a habit for now, and contracts in many countries make the price less attractive than it looks. Still, Apple has managed to make the competition look a little old again, only a few months after Android phones seemed to be catching up.

## Afterwards

Apple sold 1.7 million iPhone 4s in the first three days. The antenna design soon caused "Antennagate": holding the phone so that a hand covered the gap in the lower-left corner of the steel band could weaken the signal and drop calls. Consumer Reports said it could not recommend the iPhone 4, and on July 16, 2010, Apple held a press conference at which Jobs announced free bumper cases for all iPhone 4 owners. Apple argued that all smartphones lose signal when held, which was true but did not answer critics of this particular design. Despite the controversy, the iPhone 4 defined the iPhone's look through the iPhone 4S in 2011, and the Retina Display set a pixel-density standard that competitors reached over the following year and a half.

**Sources:** [Apple Presents iPhone 4 (Apple Newsroom)](https://www.apple.com/newsroom/2010/06/07Apple-Presents-iPhone-4/), [AT&T Ends Unlimited iPhone and iPad Data Plans (TidBITS)](https://tidbits.com/2010/06/02/att-ends-unlimited-iphone-and-ipad-data-plans/)
