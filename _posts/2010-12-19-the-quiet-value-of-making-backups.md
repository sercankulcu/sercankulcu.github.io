---
title: 'The Quiet Value Of Making Backups'
excerpt: "Why one copy is not a backup, how the 3-2-1 rule works, why automation and test restores matter, and what backups teach about quiet preparation."
date: 2010-12-19
permalink: /posts/2010/12/the-quiet-value-of-making-backups/
tags:
  - computers
  - productivity
  - life
---

Backups are one of the least exciting parts of using a computer. When a backup works, nothing changes on the screen. No program gets faster and no feature appears. You only get another copy of something you already have, which is probably why most people take backups seriously only after losing data.

## What actually fails

The causes of data loss are ordinary. Hard drives wear out. A dropped laptop can kill its drive in a second. A power surge can corrupt a file system. A thief takes the computer and everything on it. A file deleted by mistake, by you or by malware, is gone unless another copy exists.

The best numbers I know on drive failure come from Google. In 2007 its engineers published a study of more than one hundred thousand consumer-grade disks in Google's data centres. The annual failure rate was 1.7% for drives in their first year and over 8.6% for three-year-old drives. That sounds small until you count the drives in a normal home: a desktop, a laptop and an external disk, all kept for several years.

The finding that worried me more was about warnings. Disks report their health through a system called SMART, and many people trust it to tell them when a disk is dying. In the study, more than a third of the drives that failed had shown no warning sign in any of the SMART values the authors examined. A disk can work on Friday and be dead on Monday.

## One copy is not a backup

The most common mistake is to treat a single extra copy as enough. A document that exists only on a laptop is not backed up. A document on the laptop and on a USB stick kept in the same bag is only a little better, because a thief takes both and a fire burns both.

A useful rule of thumb is often called 3-2-1: keep three copies of important data, on at least two different kinds of storage, with one copy in another place. With three copies, one restore can fail and you still have a way back. Two kinds of storage matter because the same event, such as a power surge, can damage a computer and the external disk attached to it. The off-site copy is for fire, flood and theft.

In December 2010 the practical choices for a home user look like this:

- An external hard disk for a second local copy. Windows 7 has Backup and Restore built in, and Time Machine on a Mac keeps hourly backups for the last day, daily ones for the last month and weekly ones until the disk is full.
- An online backup service such as Mozy or Carbonite, which uploads changed files in the background. The weak point is upload speed: on a home connection the first backup of a large disk can take weeks. Sending private files to a company's servers is also a real decision, not a detail.
- A second computer at another address, such as a relative's house, that receives copies on a schedule.

Dropbox is excellent for keeping files the same on two machines, but sync is not backup. If you delete or damage a file on one computer, Dropbox deletes or damages it on the others too. It keeps old versions for a limited time, which helps, but a real backup should let you go back months.

## Automation beats good intentions

A plan that depends on remembering will fail. People follow a manual routine for a few weeks, skip it during a busy week, then skip it again. I know this from my own habits more than from any study. Time Machine and the online services avoid this because once they are set up they run without you. The setup takes an evening; after that the copies keep coming.

## Testing the restore

The step most people skip is checking that the backup can be read back. Backup software can report success after writing to a disk that has started to develop read errors, and nobody notices until the day the copy is needed. Once or twice a year, pick an old photo folder, restore it to a different location and open some of the files. It takes about twenty minutes. Until you have done it, you do not really know whether you have a backup.

I find this the most useful habit of the whole topic, and it applies far beyond home computers. A server backup, a spare part on a shelf, or an emergency procedure written in a binder are all claims until somebody tries them. They feel like wasted effort on every normal day, and on the one bad day there is no time left to set them up.

**Sources:** [Failure Trends in a Large Disk Drive Population (Pinheiro, Weber and Barroso, USENIX FAST 2007)](https://www.usenix.org/legacy/events/fast07/tech/full_papers/pinheiro/pinheiro_html/)
