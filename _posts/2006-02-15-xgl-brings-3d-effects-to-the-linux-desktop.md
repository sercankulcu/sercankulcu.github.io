---
title: XGL Brings 3D Effects to the Linux Desktop
excerpt: "How Xgl and Compiz brought GPU-composited 3D desktop effects to Linux in 2006, why AIGLX won out, and how that led to Compiz Fusion and Wayland."
date: 2006-02-15
permalink: /posts/2006/02/xgl-brings-3d-effects-to-the-linux-desktop/
tags:
  - software
  - programming
  - computing-history
---

For years the Linux desktop has been described as "almost ready". This month a few videos made it look, for once, ahead of the competition. Novell engineer David Reveman has released Xgl, a new X server, together with Compiz, a compositing window manager, and the demos are everywhere on Linux news sites and video pages.

The effects are easy to describe. Windows wobble like jelly when you drag them. The four virtual desktops sit on the faces of a cube that rotates when you switch. Window borders can be transparent, and minimized windows shrink smoothly into the panel. Nothing like this ships with Windows XP, and Apple's Exposé is the closest comparison on any mainstream desktop.

## What Xgl actually does

The interesting part is underneath. The X Window System was designed in the 1980s around 2D drawing: rectangles, lines, text and bitmaps. Transparency and compositing were added much later through extensions, and the classic X server still draws most things in software or with simple 2D acceleration.

Xgl takes another route. It is an X server that uses OpenGL for all of its drawing. Every window is rendered into off-screen memory and then handed to the compositing manager as an OpenGL texture. Compiz can then transform, blend and animate those textures with the graphics card. For a GPU, drawing a rotating cube with six textures is a trivial job, the same kind of work it does in every 3D game, so the effects run smoothly while the CPU stays mostly idle.

There is a catch. In its current form Xgl runs on top of an ordinary X server, which still talks to the hardware. That means two X servers, extra memory use, and some rough edges: video playback, direct 3D rendering for games and some input devices do not always behave. It also works best with the proprietary NVIDIA and ATI drivers, which many Linux users would rather avoid. Novell has said it plans to ship the effects in its next enterprise desktop, so it is clearly betting that these problems can be fixed.

## The competing idea

Red Hat and developers around the X.Org project are working on a different approach, accelerated indirect GLX. Instead of replacing the X server, it extends the existing one so that a compositing manager can use OpenGL through it. It needs fewer architectural changes, keeps the normal X server talking to the hardware, and fits better into how distributions already work. Compiz itself is not tied to Xgl, so in principle the same effects can run on either base.

## Why it matters

It is easy to call all this eye candy, and partly it is. Still, I think the demos matter for two reasons. First, they show that the 2D model of X is the real bottleneck, and that moving the whole desktop onto the GPU is possible on hardware people already own. Second, they give desktop Linux something it has rarely had: a feature that makes Windows users stop and ask what they are looking at.

My guess is that the specific code will change a lot before it reaches ordinary users, and that the accelerated GLX approach may be easier for distributions to adopt. But the idea of a fully composited desktop is not going away.

## Afterwards

The accelerated GLX approach, presented under the name AIGLX later in February 2006, won technically. It was adopted in Fedora Core 6 in October 2006 and in Ubuntu 7.04 in April 2007, which offered Compiz only as an optional Desktop Effects feature. In 2007, Compiz merged with its community fork Beryl to become Compiz Fusion, and Ubuntu 7.10 (October 2007) turned Compiz effects on by default on hardware with supported drivers. The compositing model that Xgl demonstrated became the normal Linux desktop architecture. Wayland, started in 2008, redesigned the display server from scratch around GPU compositing; Fedora 25 made it the default GNOME session in 2016, and Ubuntu, after a first try in 17.10, followed with 21.04 in 2021.

**Sources:** [Fedora Project: AIGLX](https://fedoraproject.org/wiki/RenderingProject/aiglx), [TechRadar: Ubuntu 7.10, adding some bling to Linux](https://www.techradar.com/news/software/operating-systems/ubuntu-7-10-adding-some-bling-to-linux-140884)
