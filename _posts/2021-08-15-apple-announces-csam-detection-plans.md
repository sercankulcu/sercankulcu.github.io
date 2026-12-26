---
title: Apple Announces CSAM Detection Plans
excerpt: "Apple's 2021 plan to detect known CSAM on devices, why privacy researchers objected, and what the debate shows about safety, trust and client-side scanning."
date: 2021-08-15
permalink: /posts/2021/08/apple-announces-csam-detection-plans/
tags:
  - security
  - artificial-intelligence
  - computing-history
---

On August 5, Apple announced a set of child-safety features for iOS 15, iPadOS 15, watchOS 8 and macOS Monterey, due later this year in the United States. Ten days later, the argument about them has not calmed down. It has become one of the hardest privacy debates in consumer technology, partly because both sides are defending something real.

## Three features, often mixed up

Apple announced three separate things on the same page, and much of the confusion comes from that.

- **Communication safety in Messages.** For child accounts in Family Sharing, an on-device model can blur sexually explicit images and warn the child. For children under 13, parents can choose to be notified if the child views such an image anyway. Apple does not see the images.
- **Siri and Search.** These will give information and help when someone asks about reporting abuse, and will step in when someone searches for abuse material.
- **CSAM detection in iCloud Photos.** This is the part that caused the storm.

The third feature works like this. Apple's devices will carry a database of hashes of known child sexual abuse material, supplied by the National Center for Missing and Exploited Children (NCMEC) and other child-safety organisations. Before a photo is uploaded to iCloud Photos, the phone computes a "NeuralHash" of it. This is a perceptual hash: similar images, for example a resized or recompressed copy, should give the same value, while different images should not. The phone does not learn whether a photo matched. Instead it attaches an encrypted "safety voucher" to the upload, and a cryptographic technique called private set intersection means Apple's servers can only open the vouchers once an account passes a threshold of matches. Then a human reviewer at Apple checks the flagged images, and if they confirm the material, Apple disables the account and reports it to NCMEC.

Apple says the chance of wrongly flagging a given account is less than one in one trillion per year. On August 13, Craig Federighi told the Wall Street Journal that the threshold is around 30 matching images, a number Apple had not given before. The same day Apple published a threat-model document. It says only hashes that appear in the lists of at least two child-safety organisations in different jurisdictions will be used, and that the database will be the same on every device worldwide, so it can be audited. Federighi also admitted that announcing the Messages and iCloud features together had caused confusion. Scanning applies only to photos that are being uploaded to iCloud; turning iCloud Photos off turns it off.

## Why researchers objected

Other cloud services already scan uploaded photos for known CSAM, on their servers. Apple's argument is that its design is more private: it learns nothing about accounts below the threshold, and nothing about photos that do not match.

The critics' answer, from the EFF, many security researchers and an open letter signed by thousands of people, is that the place where the check happens matters. Once the matching runs on the phone, the only thing stopping it from looking for other content is a policy decision and a list of hashes that users cannot inspect. A government could ask Apple to add images of a banned political symbol or a protest. Apple says it will refuse such demands. But Apple also follows local law in every country where it sells phones, and that is exactly what worries people.

There are technical doubts too. A perceptual hash has to tolerate small changes, which also means two different images might produce the same hash. Researchers want to know how well NeuralHash resists deliberately made collisions, and the model itself has not been opened to outside review.

## What makes it difficult

Apple has spent years selling privacy as a feature: on-device processing, end-to-end encrypted iMessage, stricter app permissions, the "What happens on your iPhone stays on your iPhone" billboards. That is why this announcement surprised so many people. The design is clever, and as far as I can tell it was built carefully to reveal as little as possible. The problem is less about the cryptography than about the precedent.

My own view is that both concerns are legitimate, and that the critics have the stronger long-term point. Fighting the spread of abuse material is a serious goal. But a device that checks your files against a secret list before you share them is a new kind of thing, and once it exists, the pressure to use it for other lists will not go away. I would like to see Apple publish more, let independent researchers study NeuralHash, and slow down.

## Afterwards

In September 2021 Apple postponed the iCloud Photos scanning after the criticism, and in December 2022 it said it would not go ahead with it. Communication safety in Messages did ship, in iOS 15.2 in December 2021, but without the notifications to parents.

**Sources:** [Apple's Plan to Think Different About Encryption Opens a Backdoor to Your Private Life (EFF, 5 August 2021)](https://www.eff.org/deeplinks/2021/08/apples-plan-think-different-about-encryption-opens-backdoor-your-private-life), [Expanded Protections for Children: Technology Summary (Apple)](https://web.archive.org/web/20210805191923/https://www.apple.com/child-safety/pdf/Expanded_Protections_for_Children_Technology_Summary.pdf), [Apple Outlines Security and Privacy of CSAM Detection System in New Document (MacRumors, 13 August 2021)](https://www.macrumors.com/2021/08/13/apple-child-safety-features-new-details), [Apple Abandons Controversial Plans to Detect Known CSAM in iCloud Photos (MacRumors, 7 December 2022)](https://www.macrumors.com/2022/12/07/apple-abandons-icloud-csam-detection/)
