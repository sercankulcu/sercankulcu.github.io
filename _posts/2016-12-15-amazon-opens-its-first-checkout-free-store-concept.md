---
title: Amazon Opens Its First Checkout-Free Store Concept
excerpt: "Amazon Go's 2016 checkout-free store: how cameras, shelf weight sensors and computer vision track shoppers, and why the rollout was limited."
date: 2016-12-15
permalink: /posts/2016/12/amazon-opens-its-first-checkout-free-store-concept/
tags:
  - technology
  - computing-history
  - history
---

On December 5, 2016, Amazon published a short video introducing Amazon Go, a convenience store with no checkout. You open the Amazon Go app, scan a code at a gate as you enter, take what you want from the shelves and walk out. A few minutes later the app shows a receipt and your Amazon account is charged. There are no cashiers and no queues. Amazon calls the system "Just Walk Out".

The first store is a 1,800 square-foot shop at 2131 7th Avenue in Seattle, on the ground floor of an Amazon building in South Lake Union. It sells sandwiches, salads and ready-made meals prepared on site, plus basic groceries. For now it is open only to Amazon employees in a beta test; Amazon says the public should be able to shop there in early 2017. So the store has not really opened yet, and the title of this post is more accurate for employees than for anyone else.

## What Amazon has said about the technology

Amazon's description is short: computer vision, sensor fusion and deep learning, "the same types of technologies used in self-driving cars". The system detects when a product is taken from or returned to a shelf and keeps a virtual cart for each shopper.

Amazon has not published technical details, but its patent applications, published in 2015, describe cameras watching the shelves and the shoppers' hands, along with weight and pressure sensors in the shelves. Many commentators assumed the products carry RFID tags, but nothing in Amazon's own description mentions them, and tagging every yogurt cup would be expensive. A reasonable guess is that cameras do most of the work and shelf sensors help when the picture is unclear.

## Where the hard problem is

Recognising a product in a clean image is largely solved; deep learning models have been good at that for a few years. The hard part is attribution: knowing which person took which item.

A small store at lunchtime might have twenty or thirty people in it. They cross paths, block each other from the cameras, reach into the same shelf at the same moment, pick something up, change their mind and put it back in the wrong place. Each of these events has to be assigned to the right account, and a mistake means either charging a customer for something they did not take or giving away goods for free. Combining the cameras with shelf sensors helps: if a shelf becomes 300 grams lighter at the moment a hand is seen there, the system has two independent signals that agree. When the signals disagree, it has to decide whom to trust.

This is a multi-target tracking problem under occlusion, and it is the same family of problem that self-driving cars and surveillance systems face. Doing it reliably enough to charge real money is a high bar.

## Why Amazon wants this

The obvious reading is labour cost: no cashiers. But cashiers are not the only cost of a checkout. Queues lose sales, especially at lunchtime when people have ten minutes. If shopping takes two minutes instead of ten, the same store can serve more people. Amazon also gets something it has online but not in physical shops: an exact record of what each person picked up, put back and bought.

There are questions too. A store that only works with an Amazon account and a smartphone excludes people who pay in cash. The number of cameras needed is unknown, and so is the cost of installing them in a larger store. And being watched in such detail while shopping will bother some customers, even if the data is used only for billing.

My view: this is one of the most interesting applied computer vision projects I have seen from a large company, because the error has a price on every single transaction. If it works in a busy store, it will be copied. If it only works with a few employees who know they are being tested, it will remain a nice video.

## Afterwards

The public launch was delayed over a year to January 22, 2018, reportedly due to technical difficulties tracking large crowds (more than 20 shoppers at once in early tests created tracking accuracy problems). Amazon Go expanded beyond Seattle in 2018 with stores in Chicago and San Francisco, and the first New York City location opened in 2019. Amazon Go Grocery, a larger grocery format, debuted in Seattle in February 2020, and Amazon began licensing "Just Walk Out" to other retailers, airport shops and sports venues in 2020. Whole Foods, which Amazon bought in 2017 for $13.7 billion, received Just Walk Out at selected stores from 2022. The cost of installing so many cameras and sensors kept the system mostly in busy, high-revenue locations.

**Sources:** [Amazon Go: Amazon reveals a checkout-free convenience store (Fortune)](https://fortune.com/2016/12/05/amazon-go-store/)
