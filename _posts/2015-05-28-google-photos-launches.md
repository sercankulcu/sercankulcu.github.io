---
title: Google Photos Launches
excerpt: "Google Photos' 2015 launch with free unlimited storage, its computer-vision search, the end of the free tier in 2021, and the deep learning behind it."
date: 2015-05-28
permalink: /posts/2015/05/google-photos-launches/
tags:
  - technology
  - computing-history
  - history
---

Google announced Google Photos today at Google I/O, and it is available now on Android, iOS and the web. Until this morning, Google's photo service lived inside Google+, a social network that few people visit by choice. Now it stands on its own, and it comes with an offer that is hard to ignore.

### The offer

Google Photos stores an unlimited number of photos and videos for free, as long as you accept Google's "High quality" setting. Photos up to 16 megapixels and videos up to 1080p are kept, slightly compressed, without using any of your storage quota. If you want to keep the original files exactly as they are, they count against the 15 GB of free space you already share across Gmail and Drive.

Compare that with the competition. Apple's iCloud gives 5 GB free, and that space is also used by phone backups and mail. Dropbox gives 2 GB. Amazon's Prime Photos, launched last November, offers unlimited photo storage, but only to people who pay for Prime, and only 5 GB for video. For most people with a phone camera, 16 megapixels is more than their phone produces, so "High quality" is close enough to the original.

Why can Google afford this? Storage keeps getting cheaper, and Google runs some of the largest data centers in the world. I suspect there is a second reason: a huge library of real photos is valuable for improving Google's image recognition. Google has not said that, so treat it as my guess.

### Search without tags

The free storage gets the headlines, but the search is the clever part. Nobody needs to tag anything. Type "dog", "beach", "snow", "birthday cake" or "sunset" and the app finds matching pictures among thousands of untagged photos. It also groups photos by place and by what is in them.

This is computer vision at a consumer scale. The models behind it come from Google's research on deep convolutional neural networks. Last year, Google's Inception network (GoogLeNet) won the ImageNet image classification challenge with a top-5 error of 6.67 percent, a result that would have seemed impossible a few years ago. Google Photos puts that kind of research directly into the hands of anyone with a phone.

The app also groups photos of the same face, so you can find every picture of one person without naming anyone. Face grouping is not available everywhere, though. It is missing in Europe, where the rules on biometric data are stricter.

An "Assistant" feature works in the background. It builds animations from a burst of shots, collages from photos taken together, and stories from a trip, and offers them to the user. It is a small feature, but it shows the direction: the app does work you would never sit down and do yourself.

### My view

For an Android user, this is an easy choice. Turn on backup and stop worrying about losing photos when a phone breaks. I am more careful about "free and unlimited" as a promise. Free services are paid for somehow, and Google has closed popular products before. My advice is to use it, enjoy the search, but keep a copy of the originals somewhere you control.

## Afterwards

For developers, Google Photos launched an API in 2018, after several years without a public API, though it was more limited than the older Picasa Web Albums API it effectively replaced. The machine learning features kept growing: by 2020 the app could recognize famous places from their appearance, make text inside photos searchable, straighten horizons and stabilize shaky videos. Google Photos reached 1 billion users, and in November 2020 Google announced that free unlimited storage would end for new photos uploaded after June 1, 2021. From then on, new "High quality" uploads counted against the standard 15 GB free allowance, a change that reflected both the real cost of storing so many photos and Google's push toward paid Google One subscriptions.

**Sources:** [Google Photos storage changes (Google Blog)](https://blog.google/products-and-platforms/products/photos/storage-changes/)
