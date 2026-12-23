---
title: "The Watchdog"
excerpt: "A watchdog timer restarts a computer that has stopped answering. It is one of the simplest parts of an embedded system, and it is easy to use badly."
date: 2010-03-08
permalink: /posts/2010/03/the-watchdog/
tags:
  - embedded-systems
  - hardware
  - software
  - engineering
---

When your computer freezes at home, you hold down the power button and start again. You are the safety system. But many computers have nobody sitting in front of them. They are inside an elevator, on the roof of a building, in an aircraft, or at the bottom of a well. If one of these stops, who presses the button?

The usual answer is a *watchdog*.

## How it works

A watchdog is a counter, normally a small piece of hardware that is separate from the program. It counts down from a value that you choose, let us say two seconds. When it reaches zero, it resets the processor.

A healthy program never lets that happen. Again and again it writes to a certain register, and the counter goes back to the beginning. Engineers call this feeding the dog, or, if they are less kind, kicking it. If the program gets stuck in an endless loop, the feeding stops. Two seconds later the dog bites, and the system starts again from a clean state.

```c
int main(void)
{
    init_hardware();
    watchdog_start(2000);      /* milliseconds */

    while (1) {
        read_sensors();
        update_outputs();
        watchdog_feed();
    }
}
```

A reset is not the only possible reaction. A watchdog can be another program that expects a message from each part of the system at regular intervals. If a message is late, it may restart only that part, switch the machine to a safe state, or write a record and warn somebody.

## How to use it badly

The code is so short that it seems impossible to get wrong. These are the common ways:

- **Feeding from a timer interrupt.** It is tempting, because then you never have to think about it again. But interrupts can go on working perfectly while the main program is dead. The dog is fed by a hand that has no idea what is happening in the rest of the house.
- **Feeding everywhere.** When a long function makes the watchdog bite, people add a feed in the middle of it, then in another one. After a while there is a feed inside the very loop that will get stuck one day.
- **Choosing the time by guessing.** If it is too short, the system resets while it is working normally. If it is too long, a motor can run without control for ten seconds before anybody reacts. Measure your longest normal loop and leave a sensible margin.
- **Forgetting why it bit.** Most microcontrollers can tell you after a reset whether the watchdog caused it. If you do not read this and record it, a serious bug may hide for years behind a device that "sometimes blinks."

If there are several tasks, a better way is to let each of them set a flag when it has finished its turn. One place in the program checks the flags, and it feeds the dog only when all of them are set. Then the feeding says something true, which is that everybody is alive.

## On Linux

Linux gives you the same thing as a file. When a program opens `/dev/watchdog`, the counter starts. Writing anything to the file feeds it, and if the program stops writing, the machine reboots. Many drivers have a nice precaution. If the program closes the file without first writing the letter `V`, the watchdog keeps running, because a program that has crashed also closes its files, and that is not a reason to relax.

## What it does not do

A watchdog does not repair the bug. It does not even know that there is one. It only knows that nobody has come to feed it. If the same error is waiting after the restart, the system will reset again and again, so somebody has to count the resets and decide when to stop trying.

It also cannot see a program that is running well and calculating nonsense. The dog barks when the house goes quiet. It has no opinion about what people inside are saying.
