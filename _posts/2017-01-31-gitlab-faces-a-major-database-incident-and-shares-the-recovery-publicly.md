---
title: GitLab Faces a Major Database Incident and Shares the Recovery Publicly
excerpt: "GitLab's January 2017 accidental deletion of production data, five failed backups, the public livestreamed recovery, and the lessons about restorable backups."
date: 2017-01-31
permalink: /posts/2017/01/gitlab-faces-a-major-database-incident-and-shares-the-recovery-publicly/
tags:
  - technology
  - computing-history
  - history
---

Late on January 31, an engineer at GitLab was trying to repair a copy of the database. The secondary server had fallen so far behind the primary that replication had stopped. After several failed attempts to start it again, he decided to empty the data directory on the secondary and begin afresh. He ran `rm -rf`. He was connected to db1, the primary.

He noticed and stopped the command at about 11:30 PM UTC. Of roughly 300 GB of production data, about 4.5 GB was left.

## Five safety nets

GitLab had five ways of making copies, and its public notes go through them one after the other.

The daily dumps with pg_dump had been failing without anyone noticing, because version 9.2 of the program was being run against PostgreSQL 9.6. The S3 bucket where they should have been was empty. Snapshots of the Azure disks had never been enabled for the database servers. Replication was the thing that had broken in the first place, and the secondary had already been wiped. None of the five, the notes say, was working reliably or had been set up at all.

What remains is luck. LVM snapshots are made once every 24 hours, but an engineer had happened to take one by hand about six hours before the accident, for a different job. The team is now copying that data back from the staging server. Whatever was changed in the database after 5:20 PM UTC will be lost.

## With the door open

Most companies would explain such a night later, or never. GitLab, led by its CEO Sid Sijbrandij, has opened its working notes to everybody in a Google Doc, reports its progress on Twitter and is showing the recovery live on YouTube. It is an odd thing to broadcast, but users can see what is gone and that somebody is working on it.

The accident itself could happen to anyone who has two similar terminal windows open late in the evening. The five safety nets are the part worth remembering. Replication would not have helped even in good health, since it copies a wrong command as faithfully as a right one. The other methods existed on a list. Until somebody has restored a database from it, a backup is only a hope.

## Afterwards

GitLab.com came back on the evening of February 1, 2017 (UTC). The detailed postmortem of February 10 put the loss at no fewer than 5,000 projects, 5,000 comments and roughly 700 user accounts. It also explained why nobody had noticed the failing pg_dump backups: the emails that should have reported the failure had been rejected. GitLab planned hourly LVM snapshots, automated tests of restoring its backups and public monitoring of them. The incident became a familiar example in DevOps teaching, and the livestreamed recovery was widely discussed as crisis communication.

**Sources:** [Postmortem of database outage of January 31 (GitLab)](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/), [GitLab.com database incident (GitLab, February 1, 2017)](https://about.gitlab.com/blog/gitlab-dot-com-database-incident/)
