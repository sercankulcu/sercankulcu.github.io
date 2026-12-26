---
title: Apple Releases the iPhone SDK
excerpt: "How the March 2008 iPhone SDK and App Store replaced the web-apps-only plan, and why mandatory code signing and review made iOS a curated platform."
date: 2008-03-15
permalink: /posts/2008/03/apple-releases-the-iphone-sdk/
tags:
  - hardware
  - computing
  - history
---

Apple released the iPhone SDK on March 6, 2008, at a press event in Cupertino where Steve Jobs presented the software kit together with a new way to sell iPhone software: the App Store. Nine days later, the reactions are still coming in, and most of them are positive. On March 12 Apple said the beta SDK had been downloaded more than 100,000 times in its first four days. This is the announcement developers wanted in June 2007 and did not get.

## From web apps to native code

The original iPhone launched in June 2007 with no SDK. At WWDC 2007, Jobs told developers that the way to build iPhone applications was to write web apps for Safari. His argument was that the iPhone carried a full Safari browser, so a well-made web app could look and behave like a native one. Developers did not find this convincing. A web app had no access to the camera, the microphone, the accelerometer, the contacts or the phone itself, and it did not get an icon on the home screen. Meanwhile, people were already jailbreaking their phones to install native programs that Apple had never approved.

The SDK is Apple's answer. The beta is a free download for registered developers with a Mac. It bundles Xcode, Interface Builder and an iPhone simulator. Applications are written in Objective-C on top of Cocoa Touch, a touch-oriented relative of the Mac's Cocoa frameworks, and compiled to native ARM code for the phone's Samsung-made ARM1176JZF-S processor running at 412 MHz. For a Mac programmer the tools are familiar; for everyone else, Objective-C is the first hurdle. The simulator runs on the Mac, so the first steps need no phone at all, but testing on a real device requires a paid membership, which comes below.

The final software, iPhone 2.0, is scheduled for the end of June as a free update for all iPhone owners. Apple also used the event to add enterprise features that business customers had asked for: Microsoft Exchange ActiveSync for push email, contacts and calendars, remote wipe, Cisco IPsec VPN and WPA2 Enterprise.

## The business model

To put an app on a real device, a developer has to join the iPhone Developer Program: $99 a year for the Standard Program, $299 for the Enterprise Program. Code signing is mandatory. Only software signed with an Apple-issued certificate will install on a phone, and the only public way to reach users is the App Store. Apple sets the terms clearly: developers choose the price and keep 70 percent of the revenue, Apple keeps 30 percent and pays for hosting, payment and distribution. Free apps are distributed at no charge. Companies get a way to deliver private, in-house apps to their own employees. Money is also arriving from outside Apple: at the same event the venture firm Kleiner Perkins Caufield & Byers announced a $100 million iFund to invest in iPhone software start-ups.

Apple also made clear that it will review applications and refuse some kinds outright, for example malicious software or apps that use too much network bandwidth. How strict the review will be in practice, and how long it will take, is still unknown. Another open question is background processing: third-party apps will not be allowed to keep running after the user leaves them.

## My view

Compared with the carrier-controlled software menus on most phones today, this is a big step. A single developer can sell directly to every iPhone owner, and Apple handles the payment. The 70/30 split is generous by the standards of the mobile industry.

At the same time, the code signing rule is the part I find most important. It makes the iPhone a curated platform: Apple, and only Apple, decides what software runs on the device. That brings security and a consistent experience, but it also puts one company between every developer and every user. I think the SDK will be a success. Whether the review process stays fair as the store grows is the real test.

## Afterwards

The App Store opened on July 10, 2008, with about 500 applications, and by the end of 2008 more than 10,000 apps were available. Code signing stayed mandatory, and the App Store remained the only public way to install native apps for well over a decade, until new laws made Apple allow alternative app marketplaces in the European Union in 2024 and in Japan in December 2025.

**Sources:** [iPhone SDK Downloads Top 100,000 (Apple press release)](https://www.apple.com/newsroom/2008/03/12iPhone-SDK-Downloads-Top-100-000/), [Apple Announces iPhone 2.0 Software Beta (Apple press release)](https://www.apple.com/newsroom/2008/03/06Apple-Announces-iPhone-2-0-Software-Beta/), [iPhone to Support Third Party Web 2.0 Applications (Apple press release)](https://www.apple.com/newsroom/2007/06/11iPhone-to-Support-Third-Party-Web-2-0-Applications/), [Apple announces changes to iOS, Safari, and the App Store in the European Union](https://www.apple.com/newsroom/2024/01/apple-announces-changes-to-ios-safari-and-the-app-store-in-the-european-union/), [Apple announces changes to iOS in Japan](https://www.apple.com/newsroom/2025/12/apple-announces-changes-to-ios-in-japan/)
