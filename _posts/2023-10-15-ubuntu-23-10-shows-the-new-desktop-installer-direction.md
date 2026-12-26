---
title: Ubuntu 23.10 Shows the New Desktop Installer Direction
excerpt: "Ubuntu 23.10 brought back guided ZFS installs, added experimental TPM-backed disk encryption and a Flutter App Center, building on the new installer from 23.04."
date: 2023-10-15
permalink: /posts/2023/10/ubuntu-23-10-shows-the-new-desktop-installer-direction/
tags:
  - software
  - programming
  - computing-history
---

Ubuntu 23.10 "Mantic Minotaur" was released on October 12, 2023. It is an interim release with nine months of support, ending in July 2024, and its main job is to prepare the ground for Ubuntu 24.04 LTS next April. Interim releases are where Canonical tries out technology before committing to it for five years of standard support, and up to ten with Extended Security Maintenance. This one says a lot about where the Ubuntu desktop is going, and one incident in its first days says something about software supply chains.

## A new installer, built like a server tool

For most of Ubuntu's history the desktop was installed with Ubiquity, a Python and GTK program from the mid-2000s. The server edition has used a different installer, Subiquity, since 18.04, and Ubuntu Core has its own tooling. Maintaining separate installers for the same distribution was costly, and Ubiquity was hard to extend.

The replacement arrived as the default in 23.04 last April: a desktop front end written in Dart with Google's Flutter toolkit, sitting on top of the Subiquity back end. The desktop and server now share the code that actually partitions disks and installs packages, and only the user interface differs. Flutter is an unusual choice for Linux, since most people know it from mobile apps, but Canonical has invested in it heavily and uses it for several of its own desktop tools.

In 23.10 the new installer fills some of its gaps. Guided installation on ZFS is back. There is an experimental option for full disk encryption with keys stored in the computer's TPM chip, so the disk stays locked if the boot chain has been tampered with; it needs TPM 2.0 and has limits on supported hardware. The default installation is now the old "minimal" one, with a smaller set of applications, and the full set is an option in the installer.

## Other desktop changes

The new App Center, also written in Flutter, replaces Ubuntu Software and handles both Snap and Deb packages. Firmware updates move to a separate small application, so the store no longer has to run in the background. The desktop is GNOME 45, released on September 20, with a new workspace indicator in the top bar. GNOME 45 also changed the way Shell extensions are loaded, so every existing extension had to be updated, which extension authors have complained about at almost every GNOME release. The kernel is Linux 6.5, which brings support for newer hardware and MIDI 2.0 devices.

## The translation incident

Shortly after release, users noticed that the Ukrainian translation in the installer displayed hate speech instead of the correct interface text. Canonical said the strings came from a malicious contributor through a third-party translation tool outside the Ubuntu Archive. It pulled the desktop ISO and said a new version would be available once the correct translations had been restored.

The incident is small in technical terms, but it points to a real weakness. Discussions of supply chain security usually focus on packages, build systems and signing keys. Translations, documentation and metadata flow through community processes too, often with lighter review, and they end up on the same installation media. A translation file cannot steal passwords, but it can do real harm to a project's reputation and to the people who see it. The choice of Ukrainian, during the war, made the content even more offensive.

## My view

The installer work is the kind of change users notice only when it goes wrong, and so far it has been done carefully: one back end, two front ends, and features restored step by step instead of all at once. The translation incident is the more useful lesson. Every file that reaches users is part of the product, and it needs the same level of review whether it contains code or not.

## Afterwards

Corrected Ubuntu 23.10 images were available for download by October 17, 2023. Ubuntu 24.04 LTS (Noble Numbat) was released on April 25, 2024, and the Flutter-based installer became the default for a long-term support release.

**Sources:** [Mantic Minotaur release notes (Ubuntu Discourse)](https://discourse.ubuntu.com/t/mantic-minotaur-release-notes/35534), [Ubuntu 23.10 installer translations hijack (OMG! Ubuntu)](https://www.omgubuntu.co.uk/2023/10/ubuntu-23-10-installer-translations-hijack), [Ubuntu 23.10 translations issue resolved (OMG! Ubuntu)](https://www.omgubuntu.co.uk/2023/10/ubuntu-23-10-translations-issue-resolved), [How we designed the new Ubuntu Desktop installer (Ubuntu Blog)](https://www.ubuntu.com/blog/how-we-designed-the-new-ubuntu-desktop-installer), [Ubuntu Desktop 23.10: Mantic Minotaur deep dive (Ubuntu Blog)](https://ubuntu.com/blog/ubuntu-desktop-23-10-mantic-minotaur-deep-dive)
