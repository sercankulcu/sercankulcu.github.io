---
title: 'Software Bug Of Pathfinder'
excerpt: "How a priority inversion kept resetting Mars Pathfinder in 1997, why a disabled VxWorks setting caused it, and the patch engineers uploaded from Earth."
date: 2020-05-22
permalink: /posts/2020/05/software-bug-of-pathfinder/
tags:
  - software
  - debugging
  - embedded-systems
  - engineering
---

Mars Pathfinder landed successfully on July 4, 1997 — the first successful Mars landing since the Viking missions of 1976. The entry, descent, and landing were flawless. Within days, the spacecraft and its small rover Sojourner were returning data and images. Then the resets began.

The flight computer would restart itself from time to time. The data already collected survived, but the rest of that day's planned activities had to wait until the next day. The resets happened irregularly, which made diagnosis difficult. Fortunately, NASA's Jet Propulsion Laboratory engineers had designed Pathfinder to preserve its state across resets and to continue operating — so the spacecraft was not lost, but the problem needed to be found and corrected.

## The bug: priority inversion

Pathfinder ran VxWorks, a real-time operating system designed for embedded and spacecraft applications. VxWorks scheduled tasks based on priority: higher-priority tasks preempt lower-priority ones. The system worked correctly under most conditions. The problem emerged from a specific sequence of events involving three tasks of different priority levels.

The system had:
- A **high-priority task** responsible for distributing data from the information bus connecting the spacecraft's components — critical for coordination
- Several **medium-priority tasks** doing other spacecraft work
- A **low-priority task** collecting meteorological data

The low-priority meteorological task and the high-priority bus task shared a mutex — a mutual exclusion lock that allowed only one task at a time to access a shared data structure. It was hidden inside a VxWorks library function that both tasks used. During normal operation, the low-priority task would briefly hold the mutex, complete its work, and release it.

The problem occurred when medium-priority tasks became ready to run at exactly the moment the low-priority task held the mutex. They preempted the low-priority task — this is correct behavior in a priority-based scheduler. But they ran for long enough that the high-priority bus task eventually needed the mutex and could not acquire it, because the low-priority task still held it and was kept from running by the medium-priority tasks.

The high-priority task was effectively blocked by a lower-priority task — through the intermediary of the medium-priority tasks — for longer than the system allowed. The bus had a hard deadline eight times a second, and a second task checked that the work of each cycle was finished. When it was not, that check treated it as a serious fault and reset the computer.

This is the classic priority inversion problem. The system behaved consistently with its rules. The rules, in this configuration, produced an outcome nobody intended.

## The fix, sent from Earth

VxWorks included a mechanism called priority inheritance, which addresses exactly this problem. When a high-priority task waits for a mutex held by a lower-priority task, priority inheritance temporarily elevates the lower-priority task to match the waiting high-priority task. This prevents medium-priority tasks from running ahead of the lower-priority task and breaking the lock. Once the lock is released, priorities return to normal.

Priority inheritance had not been enabled for the shared mutex in question. VxWorks left it off by default in that library for performance — it adds overhead to mutex operations — and the JPL team had not noticed. On the ground, the reset had in fact appeared before the landing, but the engineers could not make it happen again, and the work on entry and landing came first.

The remarkable detail is that the fix was deployed remotely. JPL engineers ran the same activities over and over in the lab and reproduced the failure in less than 18 hours, with a trace that made the cause clear. They tested the fix on Earth and uploaded a patch to a spacecraft 190 million kilometers away. The resets stopped.

## What this incident demonstrates

The Pathfinder bug is cited in software engineering courses for several reasons.

It shows that correctness in concurrent systems is not just about whether code works in the normal case — it is about whether the scheduling and synchronization rules produce the right behavior under all possible interleavings. A system can behave correctly for months and fail only when a specific timing sequence occurs.

It shows that configuration is part of the software. The bug was not in an algorithm; it was in a single disabled setting. The VxWorks feature existed. A default chosen for defensible performance reasons, which nobody on the project had noticed, was the source of the problem. The [Operating Systems course](/teaching/operating-systems/?lang=en) covers scheduling, mutexes and priority inversion in more detail.

And it shows that a fix can be small relative to the work required to find it. The final change was one configuration value. Identifying which value, understanding why, and checking that the change would not disturb the rest of the system took far more careful engineering.

**Sources:** [Glenn Reeves, "What really happened on Mars? Authoritative Account" (1997)](https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder2.html)
