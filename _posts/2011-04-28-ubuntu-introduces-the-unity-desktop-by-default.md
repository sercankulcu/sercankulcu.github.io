---
title: Ubuntu Introduces the Unity Desktop by Default
excerpt: "Why Ubuntu made the Unity desktop its default in 2011, how the community reacted, and what the episode taught about redesigning mature workflows."
date: 2011-04-28
permalink: /posts/2011/04/ubuntu-introduces-the-unity-desktop-by-default/
tags:
  - software
  - programming
  - computing-history
---

Ubuntu 11.04, code-named Natty Narwhal, came out today, and it is the first Ubuntu release where the default desktop is Unity instead of the familiar GNOME 2 panels. Since 2004 Ubuntu has looked, more or less, like a lightly themed GNOME: a menu bar at the top, a task list at the bottom, Applications, Places and System menus. If you upgrade today, most of that is gone.

## What Unity actually is

Unity is Canonical's own shell, built on top of the GNOME libraries and the Compiz window manager. It is not a new desktop environment from scratch; the applications, the file manager and the settings are still GNOME programs. What changes is the layer you touch every few seconds:

- **The launcher**, a vertical bar of large icons on the left edge of the screen. It holds favourite applications and shows which ones are running.
- **The Dash**, a large search panel. You press the Super key, type part of a name, and get applications or files. Browsing through nested menus is now the second option, not the first.
- **The global menu**. An application's menu bar no longer sits inside its window. It moves to the top panel, as on a Mac, and appears only when you move the mouse there.
- Window buttons stay on the left, where Ubuntu moved them a year ago in 10.04.

Unity first appeared in October 2010, in Ubuntu 10.10 Netbook Edition. A few weeks later Mark Shuttleworth announced that it would become the default for desktops too. So 11.04 is the moment a netbook interface becomes the main interface for everyone. Machines whose graphics cannot run it fall back to the classic GNOME desktop, which anyone can also choose at the login screen. There is a Unity 2D that does not need 3D acceleration, but on an ordinary PC you have to install it yourself.

## Why Canonical did it

The reasons are easy to see if you look at the market in early 2011. Netbooks with small, wide screens sold well, the iPad was a year old, and everyone was talking about touch. On a 1024×600 screen, a vertical launcher saves height, and a global menu removes one bar from every window. A search-first launcher is also friendlier to people who do not want to learn where things live in a menu tree.

There is a second reason. GNOME itself was changing. GNOME 3, with its new GNOME Shell, was released only three weeks ago, and Canonical decided not to ship it as the default. Canonical wanted control over the design of its own product rather than waiting for upstream decisions it might not agree with. Unity gives Ubuntu a recognisable identity, the way Mac OS X and Windows 7 have one.

## The reaction

The reaction has been loud. Desktop habits are personal. People build muscle memory around panels, applets, keyboard shortcuts and where the close button lives. Unity removes many of the things power users customised: you cannot easily move the launcher, add panel applets, or rearrange the top bar. Early versions also have rough edges in multi-monitor setups and in performance on older graphics cards.

Underneath the complaints there is a real question about open-source desktops. A company-backed distribution wants a clear product direction. A community values choice, continuity and consensus. Unity puts these two in conflict. Some users will stay with the classic session for now, some will try GNOME Shell, and others will move to KDE, Xfce or Linux Mint, which keeps a traditional GNOME 2 layout.

## My view

I think the ideas behind Unity are mostly good. Search-first launching is faster once you get used to it, and saving vertical space matters on a laptop. My problem is the timing. Making an unfinished shell the default in a release used by millions of people turns every bug into an argument against the whole design. A release or two as an option, with the classic desktop as default, would have earned more trust. Still, I would rather see a Linux distribution try an opinionated design than copy what others do. Interface design is never just cosmetic, and Ubuntu has just taken a large bet on it.

## Afterwards

Ubuntu later moved away from Unity as its default desktop.

**Sources:** [Canonical Releases Ubuntu 11.04 Natty Narwhal (Linux.com)](https://www.linux.com/news/canonical-releases-ubuntu-1104-natty-narwhal/), [Ubuntu 11.04 release notes](https://documentation.ubuntu.com/release-notes/11.04/), [Unity 2D and the fallback in Natty (LWN)](https://lwn.net/Articles/427233/)
