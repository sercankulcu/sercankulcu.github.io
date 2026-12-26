---
title: '6TiSCH Protocol'
excerpt: "6TiSCH explained: how time-slotted channel hopping, 6LoWPAN, IPv6 and RPL let battery-powered sensors join IP networks, and the trade-offs involved."
date: 2019-04-22
permalink: /posts/2019/04/six-tisch-protocol/
tags:
  - career
  - software
---

Give a small wireless sensor two AA batteries with about 2,500 mAh, and suppose that its radio draws 20 mA when it is switched on. If the radio is always on, the batteries last a little over five days. If it is on for only 5 milliseconds in every second, they last almost three years, counting the radio alone. So the sensor must be deaf for 99.5 percent of the time and still not miss a message, which sounds impossible for a member of a network.

People solve this problem with an appointment. So does 6TiSCH.

## A timetable for radios

The second half of the name is TSCH, Time-Slotted Channel Hopping, which comes from the IEEE 802.15.4e standard. Time is divided into slots, typically of 10 milliseconds. That is enough to send one frame of at most 127 bytes, which takes about 4 milliseconds, and to receive a short confirmation. A group of slots forms a slotframe, which repeats for ever like a weekly timetable. If the schedule says that sensor A sends to sensor B in slot 7, both wake up for slot 7, and they sleep through the rest unless they have other appointments.

The hopping is a second precaution. In a factory, a certain frequency may be disturbed for hours by a machine or by somebody's Wi-Fi. In TSCH the network counts all slots since it was started, and a sensor finds its channel by adding its own offset to this number and taking the remainder after division by the number of channels, 16 in the 2.4 GHz band.

Let the slotframe have 101 slots and our sensor have offset 0. Its slot 7 comes round as number 7, then 108, then 209, and the remainders are 7, 12 and 1. It has the same appointment each time but on a different channel, so if one message is lost to interference, the repetition will probably get through. The odd length is deliberate. With 96 slots, a multiple of 16, the remainder would be 7 every time, and the sensor would never hop at all.

## The 6 in front

The first half of the name stands for IPv6. Every sensor has a normal Internet address, even one with a coin cell.

That needs some help, because an IPv6 header alone takes 40 bytes, and the whole radio frame has 127. A layer called 6LoWPAN compresses the headers and cuts long packets into pieces. A routing protocol called RPL, made for weak and unreliable links, arranges the sensors into a kind of tree that leads to the gateway. Both existed before, and 6TiSCH puts the timetable underneath them.

Think of a motor on a factory floor in 2019. A cable would be too expensive or in the way, so a battery sensor reports the temperature. When the motor overheats, the alarm must arrive within a time you can name in advance. With a schedule you can count the slots from the sensor to the gateway. When everybody talks whenever they like, you can only hope.

## Keeping the appointment

The appointment works only if all the clocks agree, and cheap clocks do not. If two of them drift apart by 10 parts in a million, they are a full millisecond apart after 100 seconds. For this reason the receiver starts listening a little early, and neighbours correct their clocks whenever they exchange a message. If they have nothing to say for a while, they must send an empty message just for the time. Some of the saved energy is spent on being punctual.

Making the timetable is harder still. If a sensor has few slots, the battery lasts, but an alarm may wait for a whole round at every hop. If it has many, the alarm travels fast, and the sensor wakes up again and again to hear nothing. The right number depends on the traffic, the shape of the network and how long an overheating motor can wait.

What I find compelling about 6TiSCH is how far the influence of the battery reaches. Network layers are usually drawn as separate floors of a building, each minding its own business. Here two AA cells in the basement decide how time is divided, which channel is used, how an address is written and which way a message goes.

**Sources:** [RFC 7554: Using IEEE 802.15.4e TSCH in the Internet of Things (RFC Editor)](https://www.rfc-editor.org/rfc/rfc7554.txt), [RFC 4944: Transmission of IPv6 Packets over IEEE 802.15.4 Networks (RFC Editor)](https://www.rfc-editor.org/rfc/rfc4944.html)
