---
title: Microsoft Releases Windows Terminal 1.0
excerpt: "Windows Terminal 1.0 adds GPU text rendering, tabs, panes and WSL profiles on top of the old console system, reflecting Windows' turn toward Linux tools."
date: 2020-05-19
permalink: /posts/2020/05/microsoft-releases-windows-terminal-1-0/
tags:
  - software
  - programming
  - computing-history
---

Microsoft released Windows Terminal 1.0 today, May 19, 2020, during its Build conference, which is online this year. The project was first shown at Build 2019, and a preview has been available in the Microsoft Store since last summer. Version 1.0 is the point where Microsoft calls it stable and ready for everyday use. It can be installed from the Microsoft Store or from GitHub, and a separate Preview channel will receive new features first, with monthly updates.

## What was wrong with the old console

Anyone who has used a terminal on Linux or macOS and then opened Command Prompt on Windows knows the feeling. The Windows console window has hardly changed in twenty years. It has no tabs. Selecting and resizing text is awkward. Many Unicode characters, including most emoji, do not display correctly, and Chinese, Japanese and Korean text often needs a change of font.

The reason is history. The Windows console subsystem goes back to Windows NT, and since Windows 7 the window itself has been drawn by a process called conhost.exe. Huge numbers of scripts and tools depend on its exact behaviour, so Microsoft could not change it much without breaking something. The console team spent several years improving it carefully, for example by adding support for the VT escape sequences that Linux programs use for colours and cursor movement.

The key step came in the Windows 10 October 2018 Update with ConPTY, a "pseudo console" API. It lets a separate application act as the terminal window while command-line programs keep talking to the familiar console underneath. Windows Terminal is built on top of it. In other words, the old engine stays for compatibility, but the window you look at is new.

## What 1.0 offers

- **Tabs and panes.** Several shells can run in tabs, or side by side in split panes in the same window.
- **Profiles.** PowerShell, Command Prompt and Azure Cloud Shell each get a profile, and every installed WSL distribution gets one automatically.
- **Better text.** Text is drawn with DirectWrite and DirectX on the GPU, with full Unicode and UTF-8 support. It ships with Cascadia Code, a new open-source monospaced font released last year.
- **Customization.** Colour schemes, fonts, background images, transparency and key bindings are all configurable. Even a retro CRT effect, contributed by a community member, is included.

All settings live in a JSON file. There is no settings window yet, which many users will notice. Editing JSON is fine for developers, but it is not what most Windows users expect.

## Open source from the start

The code has been on GitHub, under the MIT licence, since the first announcement. Microsoft's blog post credits hundreds of contributors, and some visible features came from people outside the company. Five years ago it would have been hard to imagine a core piece of Windows being developed in public like this.

The release also fits the other news from this Build. WSL 2, which runs a real Linux kernel in a lightweight virtual machine, is coming with the Windows 10 May 2020 Update. Together, a modern terminal and a real Linux environment make Windows a much more reasonable machine for developers who work with Linux servers, containers and SSH every day.

## My view

For me this is the more important part of the story. Under Satya Nadella, Microsoft seems to have accepted that many developers live in Linux tools, and that the best thing Windows can do is host those tools well, not replace them. A terminal sounds like a small thing, but it is the window a developer looks at all day. Until now that window was one of the weakest parts of Windows, and it is good to see it finally fixed.

**Sources:** [Windows Terminal 1.0 (Windows Command Line blog)](https://devblogs.microsoft.com/commandline/windows-terminal-1-0/), [WSL 2 will be generally available in Windows 10, version 2004 (Windows Command Line blog)](https://devblogs.microsoft.com/commandline/wsl2-will-be-generally-available-in-windows-10-version-2004/)
