---
title: 'Raspberry Pi And The Joy Of Small Computers'
excerpt: "One year after launch, the $35 Raspberry Pi: why Cambridge researchers built it, why Python and GPIO pins suit learning, and what people made with it."
date: 2013-03-17
permalink: /posts/2013/03/raspberry-pi-and-the-joy-of-small-computers/
tags:
  - embedded-systems
  - hardware
  - programming
  - education
---

Connect a small red light and a resistor to a Raspberry Pi, type a few lines, and the light begins to blink:

```python
import time
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)
GPIO.setup(11, GPIO.OUT)

while True:
    GPIO.output(11, True)
    time.sleep(0.5)
    GPIO.output(11, False)
    time.sleep(0.5)
```

As a use of a computer this is ridiculous. The processor runs at 700 MHz, there are 512 megabytes of memory beside it, and together they do the work of a bicycle lamp. And yet this blinking light explains quite well why the Raspberry Pi, which is now one year old, exists at all.

## A computer that explains itself

The board is the size of a credit card and costs $35. It has a Broadcom BCM2835 chip with an ARM processor, HDMI and composite video, USB, an Ethernet port and an SD card in place of a disk. By the standards of 2013 none of this is impressive, and it was never meant to be.

The people behind it, Eben Upton, Rob Mullins, Jack Lang and Alan Mycroft, were researchers at Cambridge, and they had noticed something uncomfortable. Over the years, the students who arrived to study computer science knew less and less about computers than those who had come in the late 1980s and the 1990s. They had grown up with different machines.

A teenager with a BBC Micro had a computer that was simple enough to understand and cheap enough to play with. You could learn machine code on it and find out how the hardware worked, without much fear of doing damage. By the 2000s the family computer was better in every practical way, and also closed, expensive and needed by everybody else in the house. Hardly anything about it invited you to write a program.

The Raspberry Pi Foundation, a UK charity, was their attempt to bring the old situation back: a machine that a school can buy in quantity and a student can own without a family meeting, running Linux, which rewards curiosity.

## Half a second on, half a second off

The Foundation chose Python as the main language, and the program above shows why. Even somebody who has never programmed can guess most of it. Something is switched on, there is a pause of half a second, and something is switched off. You can also type the lines one by one into the interpreter and watch each of them take effect, so the distance between an idea and its result is about one press of the Enter key.

C would be closer to the machine, but a beginner would meet the compiler before the light. Scratch is easier still, but less of what you learn there can be carried into later work. Python lies between them, and from it a student can go on in either direction, down towards the system or up towards the web and data.

## The row of pins

The light itself is connected to the GPIO pins, a row of metal pins along one edge of the board. The letters stand for General Purpose Input/Output, and an ordinary PC has nothing like them within easy reach. A program can switch each pin on and off or ask whether something else has done so. With the right parts attached, it can read a button or a temperature sensor, drive a small motor or close a relay.

For learning, I think these pins are the most important thing on the board. A loop that prints numbers on a screen is an abstract affair. A loop that makes a light blink happens in the room, in front of you, at a speed that you have chosen. Change 0.5 to 0.1 and the light becomes nervous. And when it does not blink at all, the student has to ask whether the mistake is in the program or in the wire, which is a very good question to meet early. A teacher who asks for a temperature logger is asking for both halves of the answer.

Without the pins, the Pi would be a cheap and rather slow PC.

## A million of them

The Foundation planned a first production run of ten thousand boards. In the year since the launch in February 2012, about a million have been sold, and clearly not all of them to schools. People have put the Pi under the television as a media centre with XBMC, in a cupboard as a file server, and in weather stations that send their measurements to the internet. It runs small websites, and students have built it into robots for competitions.

These buyers are not the ones the founders had in mind, but they want the same thing. They want a Linux machine that they can leave running, or ruin, without regret. If you do something foolish to the computer that holds your work, you lose a day and perhaps more. If you do it to a Pi, you write the SD card again and start over. In the worst case, a wire in the wrong place costs you $35.

This is what the BBC Micro generation had, and what the family PC took away: a computer on which mistakes are allowed. Connecting strange wires, installing something unfamiliar, breaking it and starting again is not a distraction from learning. For many people it is how the learning starts, usually with a light that refuses to blink.
