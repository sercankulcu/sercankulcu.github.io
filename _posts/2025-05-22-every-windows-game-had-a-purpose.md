---
title: 'Every Windows Game Had a Purpose'
excerpt: "Windows 3.0 shipped 35 years ago with a card game that taught people to drag and drop. Solitaire, Minesweeper, Hearts, FreeCell and Pinball each had a job besides fun."
date: 2025-05-22
permalink: /posts/2025/05/every-windows-game-had-a-purpose/
tags:
  - computing-history
  - software
  - user-interfaces
---

Windows 3.0 was released on 22 May 1990, thirty-five years ago today. Most people remember it for the new look of Program Manager and for finally making Windows usable on ordinary PCs. Many also remember something smaller: a green table with a deck of cards on it.

There is a well-known story about the games that came with Windows. It says that none of them were there only for fun. Each one had a job. When you check the story game by game, most of it holds up, and it says something useful about how new technology reaches ordinary people.

## Solitaire: learning to drag and drop

In 1990 the mouse was still a strange object for many office workers. They knew how to type, but pointing at something, holding a button down and moving it across the screen was a new skill. Solitaire, written by a Microsoft intern named Wes Cherry, gave them a reason to practise it.

Moving a card from one pile to another is exactly the drag-and-drop action that file managers and word processors needed. Nobody had to read a manual for it. People learned it because they wanted to finish the game. The Windows 3.0 user guide itself presented the games as a way to practise the basic skills needed to use Windows.

## Minesweeper: learning to click with care

Minesweeper first appeared in a Microsoft Entertainment Pack in 1990 and became part of Windows with version 3.1 in 1992. Solitaire taught dragging. Minesweeper taught precise clicking on small targets, and it gave the right mouse button a clear meaning: left click to open a square, right click to plant a flag.

For many users this was the first program where the right button did something important. That habit later made context menus feel natural.

## Hearts: showing that computers can talk to each other

Windows for Workgroups 3.1, released in 1992, added networking to Windows. Explaining a network to people who have never used one is hard. Showing it is easier. Microsoft Hearts Network let several people on the same office network play one game of cards together.

Under the table, the game used NetDDE, the network version of the data exchange mechanism Windows programs already used to talk to each other on one machine. Every trick that passed from one PC to another was a small demonstration that the network worked. It was also a test: if Hearts ran smoothly across the office, the network was set up correctly.

## FreeCell: a test program in disguise

Windows 3.1 was a 16-bit system. Microsoft wanted developers to start writing 32-bit programs, so it released Win32s, an extension that let a subset of 32-bit Windows programs run on Windows 3.1. A layer like this, which translates calls between 16-bit and 32-bit code, is often called a thunking layer.

FreeCell, written by Jim Horne, was installed with Win32s as a 32-bit application. If FreeCell started, the 32-bit extensions were working. If it failed, something in the setup was wrong. Microsoft's own troubleshooting notes for Win32s mention FreeCell by name for this reason. A game made a good test case because people actually wanted to run it.

## Pinball: a game that found a bug

3D Pinball for Windows, with its Space Cadet table, came from Full Tilt! Pinball by Cinematronics. A version of it was included in Microsoft Plus! for Windows 95 and then in Windows NT 4.0 and later versions up to Windows XP.

Dave Plummer, the Microsoft engineer who ported it to Windows NT, has explained that his version had no frame-rate limit. On the slower machine he used it ran at a normal speed, but on later, faster processors it drew thousands of frames per second and kept one CPU core fully busy. A frame limiter fixed it later. The version of the story that circulates online also says Pinball was meant to show Sun's Scott McNealy that Windows could handle real-time work. I could not find a reliable source for that part, so I treat it as a joke rather than history.

## What the games teach about technology

The lesson I take from these games is simple: people learn a new tool fastest when they have a reason to use it that has nothing to do with the tool.

- **Practice hides inside play.** Nobody calls Solitaire a mouse tutorial, yet it trained millions of people.
- **A demo is stronger than an explanation.** Hearts showed a network working, which is more convincing than a diagram of one.
- **A good test is one people run willingly.** FreeCell checked an installation every time someone opened it.
- **Small programs reveal big assumptions.** Pinball's timing bug only appeared when hardware became faster than its author expected.

When I teach students how to use a computer for the first time, I still think about this. Exercises work better when the student wants the result, not only the skill. (Our [computer fundamentals course](/teaching/computer-and-introduction-to-programming/?lang=en) starts with these basic skills.)

**Sources:** [Wikipedia: Windows 3.0](https://en.wikipedia.org/wiki/Windows_3.0), [Wikipedia: List of games included with Windows](https://en.wikipedia.org/wiki/List_of_games_included_with_Windows), [Wikipedia: Microsoft Minesweeper](https://en.wikipedia.org/wiki/Microsoft_Minesweeper), [Wikipedia: Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell), [Wikipedia: Win32s](https://en.wikipedia.org/wiki/Win32s), [MIT mirror of Microsoft KB: How to Troubleshoot Win32s Installation Problems](https://web.mit.edu/cascon-project/microsoft/q106715.htm), [Wikipedia: Full Tilt! Pinball](https://en.wikipedia.org/wiki/Full_Tilt!_Pinball), [The Register: Pinball on Windows NT (2022)](https://www.theregister.com/2022/01/07/pinball/)
