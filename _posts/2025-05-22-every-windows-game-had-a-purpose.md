---
title: 'Every Windows Game Had a Purpose'
excerpt: "Windows 3.0 shipped 35 years ago with a card game that taught people to drag and drop. Solitaire, Minesweeper, Hearts and FreeCell each had a job besides fun."
date: 2025-05-22
permalink: /posts/2025/05/every-windows-game-had-a-purpose/
tags:
  - computing-history
  - software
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

FreeCell, written by Jim Horne, had already appeared in a Microsoft Entertainment Pack. It was then installed with Win32s as a 32-bit application. If FreeCell started, the 32-bit extensions were working. If it failed, something in the setup was wrong. Microsoft's own troubleshooting notes for Win32s mention FreeCell by name for this reason. A game made a good test case because people actually wanted to run it.

## Pinball: a game that found a bug

3D Pinball for Windows, with its Space Cadet table, came from Full Tilt! Pinball by Cinematronics. A version of it was included in Microsoft Plus! for Windows 95 and then in Windows NT 4.0 and later versions up to Windows XP.

Raymond Chen of Microsoft told the story of its bug on his blog in 2005. The program had been written for Windows 95, with a loop that simply painted frames as fast as possible. When he looked at it for Windows XP, it was drawing more than a million frames per second on the hardware of the day and using 100% of the CPU. He added a limit of 120 frames per second, and the CPU use dropped to 1%.

## What the games teach about technology

The lesson I take from these games is simple: people learn a new tool fastest when they have a reason to use it that has nothing to do with the tool.

- **Practice hides inside play.** Nobody calls Solitaire a mouse tutorial, yet it trained millions of people.
- **A demo is stronger than an explanation.** Hearts showed a network working, which is more convincing than a diagram of one.
- **A good test is one people run willingly.** FreeCell checked an installation every time someone opened it.
- **Small programs reveal big assumptions.** Pinball drew as fast as it could, and on the faster hardware of a few years later that meant a million frames per second.

When I teach students how to use a computer for the first time, I still think about this. Exercises work better when the student wants the result, not only the skill. (Our [computer fundamentals course](/teaching/computer-and-introduction-to-programming/?lang=en) starts with these basic skills.)

## Afterwards

In September 2025 Dave Plummer, the engineer who ported Pinball to Windows NT, said that the bug was in his own game engine: it ran at 60 to 90 frames per second on the MIPS machine he used, and at about 5,000 on much faster computers years later. In December 2026 he also said that Pinball was meant to show Sun's Scott McNealy that Windows could handle real-time work. That is his own recollection.

**Sources:** [Wikipedia: Windows 3.0](https://en.wikipedia.org/wiki/Windows_3.0), [Wikipedia: List of games included with Windows](https://en.wikipedia.org/wiki/List_of_games_included_with_Windows), [Wikipedia: Microsoft Minesweeper](https://en.wikipedia.org/wiki/Microsoft_Minesweeper), [Wikipedia: Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell), [Wikipedia: Win32s](https://en.wikipedia.org/wiki/Win32s), [MIT mirror of Microsoft KB: How to Troubleshoot Win32s Installation Problems](https://web.mit.edu/cascon-project/microsoft/q106715.htm), [Wikipedia: Full Tilt! Pinball](https://en.wikipedia.org/wiki/Full_Tilt!_Pinball), [Raymond Chen: What one Windows XP feature am I most proud of? (2005)](https://devblogs.microsoft.com/oldnewthing/20051201-09/?p=33133), [The Register: Pinball on Windows NT (2022)](https://www.theregister.com/offbeat/2022/01/07/notes-on-the-untimely-demise-of-3d-pinball-for-windows/1108520), [The Register: Dave Plummer's worst Windows bug (2025)](https://www.theregister.com/2025/09/09/dave_plummers_worst_windows_bug), [Windows Latest: the hidden jobs of the Windows games (2026)](https://www.windowslatest.com/2026/12/10/teaching-your-mom-how-to-right-click-an-ex-microsoft-engineer-reveals-solitaire-minesweeper-and-pinball-each-had-a-hidden-job-in-windows-and-now-solitaire-just-shows-you-ads/)
