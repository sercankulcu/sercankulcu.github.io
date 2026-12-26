---
title: 'The Return Of Small Software'
excerpt: "The case for small, single-purpose software: tools that open instantly, need no account, keep your files local and do one job well."
date: 2026-02-08
permalink: /posts/2026/02/the-return-of-small-software/
tags:
  - software
  - web
  - projects
---

You have a photograph 4,000 pixels wide, and a form that accepts nothing wider than 1,200. This should take thirty seconds. You search for a tool, choose the first result, and find that it wants to know your email address. You accept the terms of service, upload the picture, wait, close a window about the professional plan, and at last download a smaller copy of a photograph that was on your own computer the whole time.

Software has become incredibly capable, and the capability has brought weight with it. In 2026, while AI-powered tools compete to automate everything at once, I find myself returning to small software with new appreciation. It is easier to build, of course, but that is not my reason. For a job like this one it is simply better for the person who has the photograph.

## One job and no account

By small software I mean a program that does one job and has no platform around it. It does not ask who you are, it has no subscription, and nobody receives a report about which button you pressed.

The jobs are ordinary ones, and that is where the extra weight feels most out of proportion. Making a picture smaller is a good example. So is merging two PDF files, turning a CSV file into JSON, or checking whether grey text on a white background has enough contrast to be read. None of them needs a product team or a growth strategy. A few dozen lines of code will do for some, a few hundred for others, together with an interface that can be understood at a glance.

## The photograph stays at home

What makes such tools practical today is the browser. Think of the photograph again. A single HTML file can show a button for choosing the picture and a box for the new width. When you choose a file, the browser lets the page read that file and no other. The page draws the picture on a canvas 1,200 pixels wide and offers the result as a download. That is the entire program. You open it, use it and close the tab, and there is nothing to install or update.

Heavier work is possible in the same way. A library such as pdf-lib can merge documents inside the page. OffscreenCanvas moves image processing to a background thread, so the page does not freeze while it works through a whole folder. WebAssembly runs compression or format conversion at close to native speed, and in Chromium-based browsers the File System Access API can save the result back to the original file, if you allow it.

In all of this the picture never travels anywhere. We usually discuss privacy as something that a company promises and then has to protect with policies, passwords and audits. Here there is nothing to promise, because nobody else ever had the file. Sending a photograph to a server in order to make it smaller is a decision that somebody made about the architecture. The task itself never needed it.

## The pleasure of being finished

There is also something in it for the person who writes the program: you can finish it.

A large project has no last day. There is always another feature, another complaint about speed, another request from a user, and this is natural for something that many people use and that has to change with them. The resizer is different. It accepts the picture, keeps the proportions, and says something sensible when you give it a text file by mistake. After that, almost anything you add will make it worse. Filters would be nice, and so would frames and a gallery, and a year later it would ask for your email address.

So you stop, and the thing is done. I find a satisfaction in this that looking after a platform cannot give.

## An afternoon instead of a weekend

These tools have also become much quicker to make. With an AI assistant, a utility that used to cost a weekend can be working by the end of an afternoon. You still have to know what you want, and you have to try the result with a few awkward files. But the tool that fits your own problem exactly, the one no company will ever make because it has a market of one person, is now within reach.

The same assistant will be just as happy to add the accounts, the settings page and the database. Here the old temptation returns, since we programmers like to prove that we are serious by adding architecture, services and dependencies. Sometimes the problem really needs them. When it is a photograph that is too wide, the professional decision is to stop while the tool is still smaller than the problem.
