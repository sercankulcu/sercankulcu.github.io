---
title: Ubuntu 25.10 Advances the Linux Desktop
excerpt: "What Ubuntu 25.10 'Questing Quokka' shipped: GNOME 49, Linux 6.17, PipeWire, Snap, new GPU drivers, and how it prepares the 26.04 LTS."
date: 2025-10-23
permalink: /posts/2025/10/ubuntu-25-10-advances-the-linux-desktop/
tags:
  - software
  - programming
  - computing-history
---

Ubuntu 25.10 "Questing Quokka" came out on October 9, 2025. Interim releases usually get less attention than the LTS versions, and they are supported for only nine months (this one until July 2026). But 25.10 is the last interim release before Ubuntu 26.04 LTS, due in April 2026, and it is the place where Canonical tries out the changes it wants to freeze for the next five years. Read that way, it is one of the more important Ubuntu releases in a while.

## The headline pieces

The basics are a new desktop and a new kernel: GNOME 49 and Linux 6.17. The release images actually shipped with a 6.17 release candidate, with the final kernel delivered as an update the week after.

The bigger change is that the Ubuntu desktop session is now Wayland only. GNOME Shell can no longer run as an X.org session, so the "Ubuntu on Xorg" option at the login screen is gone. Old X11 applications still run through XWayland, and most users will not notice anything. People with unusual setups, such as some remote-desktop tools, older screen recorders, or NVIDIA cards (the release notes still list Wayland performance on NVIDIA as weak), will notice.

## Rust in the base system

The change that interests me most is in the plumbing. Ubuntu 25.10 makes **sudo-rs** the default `sudo` and uses the Rust **uutils coreutils** for commands like `ls`, `cat` and `head`. The original GNU versions are still installed next to them, and you can switch back.

This is a bold move. `sudo` runs as root on almost every Linux machine, and memory-safety bugs in it have been serious in the past. Rewriting it in Rust removes a whole class of those bugs. The coreutils change is less about security and more about testing whether a rewrite can match decades of GNU behaviour, including all the small edge cases that shell scripts silently depend on. An interim release is exactly the right place to find those problems before they reach an LTS.

## Other changes worth knowing

- **TPM-backed full-disk encryption** got passphrase support, recovery key regeneration and management from the Security Center. It is still experimental, and some hardware (for example NVMe RAID setups) is not supported.
- **Dracut** replaces initramfs-tools for building the initial ramdisk on the desktop.
- **Chrony** replaces systemd-timesyncd as the time service and uses NTS (authenticated time) servers by default.
- **Ptyxis** becomes the default terminal and **Loupe** the default image viewer.
- **NVIDIA:** the proprietary driver now enables suspend and resume support, which should reduce freezes and screen corruption on wake.
- **PipeWire** stays the single audio and video server, as it has been since Ubuntu 22.10. It covers both everyday audio (Bluetooth headsets, USB speakers) and low-latency JACK applications such as Ardour, so the old PulseAudio/JACK split is no longer something users have to manage.
- **Snap and APT** keep their usual roles: Firefox and many desktop applications come as snaps, while toolchains, libraries and server software come as .deb packages.

## Who should install it

For a developer's laptop, 25.10 makes sense if you want a current kernel and toolchain and you are happy to upgrade again in April. For a server or a machine you do not want to touch often, 24.04 LTS is still the better choice, and Canonical's own release notes recommend it.

## My view

I like that Canonical is using the interim release for what it is meant for: taking risks early. Wayland-only sessions and Rust core utilities will certainly break a few scripts and workflows. I would rather those problems appear now, on machines owned by enthusiasts, than in 2026 on servers that have to run for five years. If you depend on an X11-only tool or an unusual `sudo` configuration, 25.10 is a good place to test it before 26.04 arrives.

**Sources:** [Ubuntu 25.10 (Questing Quokka) release notes](https://documentation.ubuntu.com/release-notes/25.10/), [Canonical releases Ubuntu 25.10 Questing Quokka](https://canonical.com/blog/canonical-releases-ubuntu-25-10-questing-quokka)
