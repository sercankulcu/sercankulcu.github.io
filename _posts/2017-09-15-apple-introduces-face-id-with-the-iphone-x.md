---
title: Apple Introduces Face ID with the iPhone X
excerpt: "How the iPhone X's TrueDepth camera, A11 Bionic chip and Secure Enclave made Face ID work, and how losing the Home button changed iPhone gestures."
date: 2017-09-15
permalink: /posts/2017/09/apple-introduces-face-id-with-the-iphone-x/
tags:
  - hardware
  - software
  - technology-history
---

Every iPhone since 2007 has had a Home button. Since the iPhone 5s in 2013, it has also been the fingerprint reader. On September 12, 2017, at the first event in the Steve Jobs Theater on Apple's new campus in Cupertino, Apple announced a phone without one. The iPhone X (pronounced "ten") costs $999 for 64 GB and $1,149 for 256 GB, opens for pre-order on October 27 and ships on November 3. In place of Touch ID, it unlocks by looking at your face.

## Why remove the button

The reason is the screen. Without a chin and forehead, the 5.8-inch OLED display (2436×1125, 458 ppi) covers almost the whole front of the phone. Only a notch at the top remains, and it holds the sensors that make Face ID possible. It is Apple's first iPhone with an OLED panel after a decade of LCDs.

Apple could have moved the fingerprint reader to the back, as many Android phones do, or put it under the glass. It chose to replace it entirely, which is a much bigger bet.

## How the TrueDepth camera works

An ordinary front camera sees a flat picture, and a flat picture can be fooled by a photograph. The TrueDepth camera adds depth. A dot projector throws more than 30,000 invisible infrared dots onto the face. An infrared camera reads how the pattern bends over the nose, cheeks and eyes, and builds a 3D map. A flood illuminator lights the face with infrared light, so the system also works in the dark. Next to these sit the 7 MP selfie camera, a proximity sensor and an ambient light sensor.

Apple says the chance that a random person can unlock your phone with their face is about 1 in 1,000,000, compared with 1 in 50,000 for Touch ID. It also admitted a limit on stage: the odds are worse if you have a twin. Face ID also checks attention, so by default it will not unlock if your eyes are closed or you are looking away.

## The chip and the privacy model

The matching runs on the new A11 Bionic, built on a 10 nm process with two fast cores and four efficient ones. It includes what Apple calls a Neural Engine, a dedicated block for neural networks that Apple says performs up to 600 billion operations per second. Face ID uses it to compare the depth map with the enrolled face in real time, and Apple says the system adapts as your appearance changes, such as a growing beard or new glasses.

The face data is stored in the Secure Enclave, the same isolated part of the chip that holds Touch ID fingerprints, and Apple says it never leaves the phone or goes to Apple's servers. That design is important, because the obvious worry with face recognition is a central database. Still, people have questions. Senator Al Franken sent Apple a letter the day after the event, asking how the face data is stored and whether it could be used for other purposes.

The stage demo did not help. Craig Federighi's first unlock attempt failed and asked for the passcode. Apple later explained that staff had handled the phone before the demo and Face ID had failed for them, so it required the passcode as designed. It was a small moment, but it showed how much the launch depends on trust.

## New gestures

Without a button, the whole way of moving around the phone changes. Swiping up from the bottom edge goes Home. Swiping up and pausing opens the app switcher. Control Center moves to a swipe down from the top-right corner, and you tap the screen or raise the phone to wake it. For this to work, Face ID has to finish while you are already swiping, so that unlocking feels no slower than resting a finger on Touch ID.

The same depth camera powers Animoji: twelve animated characters, such as a fox, a robot and a unicorn, that copy your expressions using more than 50 tracked muscle movements. It is a playful demo, but it also shows developers what the sensor can do.

## My view

The hardware is impressive, and moving face data into the Secure Enclave is the right choice. My doubt is about everyday use. A fingerprint works at any angle, lying in bed or with the phone on a desk; a face reader needs to see you. We will know whether Apple made the right call only when millions of people use it for a few months.

**Sources:** [The future is here: iPhone X (Apple Newsroom)](https://www.apple.com/newsroom/2017/09/the-future-is-here-iphone-x/)
