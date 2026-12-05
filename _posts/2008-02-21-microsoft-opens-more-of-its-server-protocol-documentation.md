---
title: Microsoft Opens More of Its Server Protocol Documentation
excerpt: "Microsoft's February 2008 pledge to publish protocol documentation after EU fines, and how it helped Samba reach an Active Directory domain controller."
date: 2008-02-21
permalink: /posts/2008/02/microsoft-opens-more-of-its-server-protocol-documentation/
tags:
  - cloud
  - software
  - distributed-systems
---

On February 21, 2008, Microsoft announced that it would publish technical specifications for more than 30,000 pages of Windows client and server protocol documentation, committing to make these specifications freely available online. The announcement directly responded to the European Commission's 2004 antitrust ruling, which had ordered Microsoft to provide "complete and accurate" interoperability documentation for its server protocols to allow competing server and workgroup software to interoperate with Windows clients. Microsoft had been slow to comply: the Commission fined Microsoft €280.5 million in July 2006 for insufficient compliance.

The protocols covered the core Windows networking stack: MS-SMB (Server Message Block, used for file and printer sharing), MS-RPCE (Remote Procedure Call extensions), NTLM and Kerberos authentication protocol extensions, Active Directory replication protocols, Group Policy object formats, and Exchange Server's MAPI communications. Together these protocols defined how Windows clients communicated with Windows servers for authentication, file access, directory services, and email — the foundation of corporate Windows networks since Windows NT 4.0 in 1996. Without accurate specifications, competing products had to reverse-engineer behavior from network captures, a laborious process prone to subtle incompatibilities that caused enterprise interoperability failures.

The most significant beneficiary was the Samba project, created by Andrew Tridgell in 1992 to implement SMB on Unix without access to Microsoft's specifications. Samba 3.x had achieved reliable Windows client file access and could join a Windows domain as a member server, but Active Directory domain controller functionality (allowing Linux to replace a Windows Server in a Windows network) required detailed protocol understanding that reverse engineering alone struggled to provide. Microsoft's 2008 specification publication came with the Open Specification Promise (a patent non-assertion commitment covering implementations of published protocols).

## Afterwards

In February 2008, days after the documentation commitment, the Commission fined Microsoft €899 million for insufficient compliance, one of the largest EU antitrust penalties at the time. The specification publication, combined with the Open Specification Promise, accelerated Samba 4's Active Directory domain controller implementation. Samba 4.0 shipped on December 11, 2012, fully implementing an Active Directory-compatible domain controller for the first time on Linux. This enabled enterprises to host Windows domain authentication services on Linux hardware without Windows Server licenses.

**Sources:** [Microsoft Makes Strategic Changes in Technology and Business Practices to Expand Interoperability](https://news.microsoft.com/source/2008/02/21/microsoft-makes-strategic-changes-in-technology-and-business-practices-to-expand-interoperability/), [Samba 4.0.0 release notes](https://www.samba.org/samba/history/samba-4.0.0.html)
