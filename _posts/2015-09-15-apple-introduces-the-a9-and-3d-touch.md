---
title: Apple Introduces the A9 and 3D Touch
excerpt: "The iPhone 6s brings the A9 chip and 3D Touch with Peek and Pop: what Apple's speed claims do and do not tell us, and why a pressure gesture may be hard to discover."
date: 2015-09-15
permalink: /posts/2015/09/apple-introduces-the-a9-and-3d-touch/
tags:
  - hardware
  - computing
  - history
---

Apple announced the iPhone 6s and 6s Plus on September 9, 2015. Pre-orders opened on September 12, and the phones reach stores on September 25, at the same starting prices as last year: $649 and $749. From the outside, an "s" year changes little. Inside, this one brings two things worth talking about: a new processor, the A9, and a new way to touch the screen, 3D Touch.

### The A9

Apple says the A9 has up to 70 percent faster CPU performance and up to 90 percent faster graphics than last year's A8. Those are large numbers for one year. When Apple introduced the A8 in 2014, it claimed 25 percent more CPU speed and 50 percent more graphics speed than the A7, so this year's jump is roughly three times bigger on the CPU side.

What Apple did not say matters as much. There were no clock speeds, no core counts, no amount of memory and no manufacturing process on stage. A claim of "up to 70 percent" also does not say which test was used. A short benchmark that runs before the chip warms up gives a different answer from twenty minutes of gaming, when the phone has to slow down to stay cool. Until independent reviewers test the phones after September 25, the only honest summary is that Apple expects a big step.

There are some clues. Samsung has already shipped a 14-nanometre FinFET chip, the Exynos 7420, in the Galaxy S6 this spring, so a move to a FinFET process of that class would be the obvious way for Apple to get such a jump without hurting battery life. The same event also showed the A9X, a larger version for the new iPad Pro. Apple claims the A9X has 1.8 times the CPU speed and twice the graphics speed of the A8X, and that the iPad Pro is faster than 80 percent of the portable PCs shipped in the past year. If even part of that holds up, the gap between phone chips and laptop chips is closing faster than most people expected.

The one part Apple did explain is the M9 motion coprocessor, which is now built into the A9 itself. Because it is always on and uses very little power, the phone can listen for "Hey Siri" even when it is not plugged in. It is a small feature, but it shows the direction: more of the chip is used for low-power work that runs all day, not only for raw speed.

The rest of the hardware list is solid: a 12-megapixel rear camera that records 4K video, a 5-megapixel front camera, a faster second-generation Touch ID sensor, and a case made from stronger 7000 series aluminum, after last year's complaints about bent iPhone 6 Plus phones. There is also a new rose gold colour.

### How 3D Touch works

3D Touch is the real headline. The display can now tell how hard you press, not only where. Apple has built capacitive sensors into the backlight that measure tiny changes in the distance between the cover glass and the backlight. Software combines these readings with the touch sensor to estimate the force of each press.

Pressure alone would feel strange, so Apple pairs it with the Taptic Engine, a linear actuator that gives short, precise taps instead of the buzz of a normal vibration motor. When you press harder, the phone answers with a small "click" under your finger.

This is not entirely new for Apple. The Apple Watch, released in April, and the new MacBook trackpads already use "Force Touch", a simpler form of pressure sensing. The iPhone version has more levels of pressure and a much bigger role in the software.

### Peek, Pop and Quick Actions

Apple defines two main gestures. **Peek** is a lighter press that shows a preview of an email, a link or a photo without leaving the current screen. **Pop** is a deeper press that opens the item fully. On the home screen, pressing an app icon shows **Quick Actions**: the Camera icon, for example, offers shortcuts to take a selfie, record a video or a slow-motion clip, or take a photo. The new Live Photos, short moving clips recorded around each still picture, come alive with a press as well.

Developers get these tools in iOS 9. They can add Peek and Pop to their own screens with the UIViewControllerPreviewingDelegate API and add Quick Actions to their icons with UIApplicationShortcutItem.

### My view

The engineering is impressive, and the Taptic Engine makes it feel physical rather than gimmicky. My doubt is about discovery. Nothing on the screen tells you that an item reacts to pressure. Unless you watched the keynote or someone shows you, you may use the phone for months without ever pressing hard. A gesture that people cannot see has to be used everywhere, in every app, before it becomes a habit. Apple can make that happen in its own apps. Whether thousands of other developers follow is the open question.

## Afterwards

After the release, teardowns showed that the A9 was made by two foundries, TSMC (16 nm FinFET) and Samsung (14 nm FinFET), an unusual dual-source arrangement, and later tests found two CPU cores at 1.85 GHz and a six-cluster PowerVR GT7600 GPU. The dual sourcing caused public concern about battery life differences between the two versions, though Apple stated that the real-world gap was within a few percent. 3D Touch was praised for its engineering but never became a widely understood interaction pattern. Discoverability remained the core problem, because there was no visual sign of which elements responded to pressure, and many owners never found most of its features. Apple removed the 3D Touch hardware with the iPhone XR in 2018 and replaced it across the whole lineup from 2019 with Haptic Touch, a long press that triggers the same actions in software. iOS 13 brought the long-press behavior to older iPhones as well. The Taptic Engine survived and improved in later models; the pressure-sensing layer did not.

**Sources:** [Apple introduces iPhone 6s and iPhone 6s Plus](https://www.apple.com/newsroom/2015/09/09Apple-Introduces-iPhone-6s-iPhone-6s-Plus/), [Apple A9X (Notebookcheck)](https://www.notebookcheck.com/Apple-A9X-Tablet-SoC.150527.0.html)
