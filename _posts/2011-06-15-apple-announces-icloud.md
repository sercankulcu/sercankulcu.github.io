---
title: Apple Announces iCloud
excerpt: "Apple's 2011 iCloud announcement: how it replaced MobileMe, moved the hub from the Mac to the cloud, and handled device sync, backup and iTunes Match."
date: 2011-06-15
permalink: /posts/2011/06/apple-announces-icloud/
tags:
  - cloud
  - software
  - distributed-systems
---

For ten years Apple's answer to "where do my files live?" was simple: on your Mac. At WWDC on June 6, 2011, Steve Jobs changed that answer. He announced iCloud and said Apple would "demote" the PC and the Mac to just another device. The hub, from now on, is Apple's servers.

## The Mac as hub, and why it had to go

In 2001 Jobs described the Mac as the "digital hub" of a person's life. Music, photos and calendars lived on the computer, and the iPod, and later the iPhone, synced with it over a USB cable. That model worked when people had one computer and one music player. It works badly when someone has an iPhone, an iPad and a laptop, and buys songs and apps on all three. Plugging each device into the same Mac to keep them in step is exactly the kind of chore Apple usually removes.

Apple already had a sync service, MobileMe, launched in 2008 for $99 a year. Its launch went badly, with outages and lost mail, and it never recovered its reputation. Jobs admitted on stage that MobileMe was "not our finest hour". iCloud replaces it, and the core services are free, with 5 GB of storage.

## What iCloud does

The service comes this autumn with iOS 5 and OS X Lion. The list of features is long, but it falls into three groups.

**Personal data.** Contacts, calendars and mail (including existing me.com addresses) are kept on Apple's servers and pushed to every device. Change a phone number on the iPhone and it changes on the Mac a few seconds later.

**Backup and documents.** iOS devices back themselves up to iCloud every day over Wi-Fi. Together with the new over-the-air updates in iOS 5, this means an iPhone or iPad no longer needs a computer at all. Documents in the Cloud lets Pages, Numbers and Keynote, and third-party apps that adopt the new storage APIs, keep a document in iCloud and open it on another device. Photo Stream sends each new photo to all your devices, keeps the last 1,000 on iPhones and iPads and stores them in the cloud for 30 days.

**Purchases and music.** iTunes in the Cloud lets you download songs, apps and books you have bought on any of your devices, and it is already live in the US in beta. Purchased items, apps, books and Photo Stream do not count against the free 5 GB. iTunes Match, coming in the autumn for $24.99 a year in the US, scans your music library, matches it against the more than 18 million songs in the iTunes Store, and gives you 256 kbps DRM-free AAC copies of the matches without uploading anything. Only the songs Apple cannot match are uploaded.

iTunes Match is the cleverest part. Uploading a 20 GB music library over a home connection would take days. Matching it takes minutes, because Apple already has the files. It also quietly turns old ripped and downloaded songs into clean copies, which the record labels must have agreed to.

## The engineering problem underneath

Syncing sounds easy until the same contact is edited on two devices while one of them is offline. Then the server must decide which change wins, or merge them, without losing anything. MobileMe's troubles were a public lesson in how hard that is at scale. Apple's answer is to make the server the master copy and to tell devices about changes with push notifications instead of letting each device ask repeatedly. That saves battery and makes changes appear quickly, but it also means everything depends on Apple's data centres staying up. Jobs showed photos of the new one in Maiden, North Carolina, where Apple says it has invested more than $500 million.

## My view

The interesting part is not any single feature. Dropbox already syncs files and Google already syncs mail and contacts. What is different is that iCloud is built into the operating system, so most users will never set it up; it will simply be there. That is good design, and it is also a strong reason to stay inside Apple's world. My main doubt is the 5 GB. It is enough for mail and documents, but a daily backup of a 32 GB iPhone full of photos and videos will fill it quickly, and Apple will be happy to sell more. I will believe "it just works" when it has survived its first year, given what happened to MobileMe.

## Afterwards

OS X Lion was released on July 20, 2011, and iCloud launched alongside iOS 5 on October 12, 2011. MobileMe transitioned to iCloud and was shut down on June 30, 2012. In 2014, iCloud Drive, which allowed arbitrary file storage in a filesystem view analogous to Dropbox, arrived with iOS 8 and OS X Yosemite. By early 2016, iCloud had more than 782 million users.

**Sources:** [Apple Introduces iCloud](https://www.apple.com/newsroom/2011/06/06Apple-Introduces-iCloud/), [Jobs unveils free iCloud sync, storage service (Computerworld)](https://www.computerworld.com/article/1438740/jobs-unveils-free-icloud-sync-storage-service.html)
