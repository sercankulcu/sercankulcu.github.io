---
title: "A Bus from the Seventies"
excerpt: "MIL-STD-1553 has carried data inside aircraft since the 1970s at one megabit per second. Why it is so slow, and why nobody has been able to retire it."
date: 2010-02-20
permalink: /posts/2010/02/a-bus-from-the-seventies/
tags:
  - embedded-systems
  - hardware
  - engineering
  - computing-history
---

The computers in our offices are replaced every few years. Inside many military aircraft, the boxes talk to each other over a cable that was designed in the early 1970s. It is called MIL-STD-1553, it carries one megabit per second, and it has never become faster.

## The problem it solved

In older aircraft every device had its own wires to every other device that needed it. The radar had wires to the display, the display had wires to the weapon computer, and so on. Each new box meant more cable, more connectors and more weight, and weight is the one thing an aircraft cannot forgive.

The idea of a data bus is that everybody shares one cable. The American air force published the standard in 1973, and the F-16 was the first aircraft to use it. The version that is still used today, 1553B, is from 1978.

## Only one of them may speak first

There is one *bus controller* and up to 31 *remote terminals*. A terminal never starts a conversation. It waits until the controller gives it an order, such as "send me four words" or "take these ten words," and answers within a few microseconds.

This looks like a dictatorship, and that is its great advantage. Two devices never talk at the same time, so nothing collides and nothing has to be repeated because of a collision. The engineer writes a timetable, and he knows before the aircraft leaves the ground when each message will travel. If a terminal does not answer, the controller notices at once. There is usually a second cable, which follows a different route through the aircraft, and the controller can repeat the question there.

## Where the megabit goes

Every word on the cable takes 20 microseconds. Only 16 of its 20 bit positions are data. Three mark the beginning of the word, and one is a parity bit for catching errors. Then there are the command, the terminal's status answer, and small silences between them.

| Message | Time | Useful data rate |
|---|---|---|
| 32 data words | about 690 µs | about 0.74 Mbit/s |
| 1 data word | about 72 µs | about 0.22 Mbit/s |

For a speed, an altitude or the position of a switch, this is more than enough. For a picture it is hopeless. A photograph of five megabytes would keep the whole bus busy for nearly a minute, and during that minute nobody could ask the altimeter anything.

New sensors produce pictures, and a great many of them. Data links between aircraft and the ground already work at tens of megabits. It is a strange situation in which a message can cross the sky faster than it can cross the fuselage.

## Why it stays

New aircraft have faster roads. The F-35 uses Fibre Channel over optical cable, at about two gigabits per second, for the heavy work. But it has 1553 as well, because there are devices that speak only that language, and they are tested, certified and paid for.

That is one reason. The other is that the old bus is good at things that do not appear in the first line of a data sheet. It is predictable. It tolerates electrical noise. If one terminal fails, the others usually carry on. Every engineer in the field knows it, and so does every test instrument in the hangar.

In our work we often call something old when we mean that it is slow. This cable is slow, and it has been answering within twelve microseconds for more than thirty years. There are not many things on my desk about which I could say the same.

## Afterwards

The old bus did not go away. It went into space as well, in satellites and on the International Space Station, and engineers are still being trained on it.
