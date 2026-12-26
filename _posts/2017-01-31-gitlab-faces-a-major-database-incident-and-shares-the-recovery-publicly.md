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

On January 31, 2017 at approximately 11:30 PM UTC, a GitLab database administrator accidentally deleted 300 GB of production PostgreSQL data from db1.cluster.gitlab.com while attempting to wipe the secondary database server. The error occurred while manually remediating a replication lag incident under time pressure: the administrator ran `rm -rf` targeting a directory path but was connected to the primary server rather than the secondary. GitLab's CEO Sid Sijbrandij and the engineering team made an unusual decision: they live-streamed the recovery effort on YouTube, opened a public Google Doc tracking the incident state, and posted updates in real time to Twitter — narrating the disaster as it unfolded rather than waiting until service was restored.

The deletion exposed backups that could not be used. According to GitLab's public notes, of five backup and replication techniques none was working reliably or had been set up in the first place. The pg_dump backups to S3 had been failing because of a version mismatch (pg_dump 9.2 against PostgreSQL 9.6), and the S3 bucket was empty. Replication to the secondary was unusable: it had broken earlier, and the secondary had been wiped as part of rebuilding it. Azure disk snapshots had not been enabled for the database servers. LVM snapshots were taken only once every 24 hours, but an engineer had happened to take one manually about six hours earlier, and that snapshot is the only good recovery option. The team is restoring the service by copying its data back from staging, so the database changes made after 5:20 PM UTC will be lost.

The lessons are old ones. Replication is not backup, because it does not protect against a wrong command on the wrong server. And a backup job that seems to run is not the same as a backup that can be restored.

## Afterwards

GitLab.com came back on the evening of February 1, 2017 (UTC). The detailed postmortem of February 10 put the loss at no fewer than 5,000 projects, 5,000 comments and roughly 700 user accounts, and explained why nobody had noticed the failing pg_dump backups: the failure alert emails had been rejected. GitLab planned hourly LVM snapshots, automated tests of restoring its backups and public monitoring of them. The incident became a familiar example in DevOps teaching, and the livestreamed recovery was widely discussed as crisis communication.

**Sources:** [Postmortem of database outage of January 31 (GitLab)](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/), [GitLab.com database incident (GitLab, February 1, 2017)](https://about.gitlab.com/blog/gitlab-dot-com-database-incident/)
