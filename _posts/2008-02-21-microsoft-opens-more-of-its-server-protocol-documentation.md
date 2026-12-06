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

Microsoft announced a set of "interoperability principles" today, February 21, 2008. The most concrete part is documentation: more than 30,000 pages describing the protocols that Windows clients and servers use to talk to each other are now published on MSDN, free to read, with no licence or royalty needed just to access them. Until today, the same documents were available only under a trade-secret licence through Microsoft's protocol licensing programmes.

## What is covered

The promise covers protocols and interfaces in Windows Vista (including the .NET Framework), Windows Server 2008, SQL Server 2008, Office 2007, Exchange Server 2007 and Office SharePoint Server 2007, and future versions of these products.

For network engineers, the important part is the Windows networking stack: SMB for file and printer sharing, Microsoft's extensions to remote procedure calls, its versions of NTLM and Kerberos authentication, Active Directory replication, Group Policy formats and the protocols Outlook uses to talk to Exchange. Together these decide how a Windows PC logs on to a company network, opens a shared folder, finds a printer and reads its email. Anyone who wants to build a product that takes part in this conversation, for example a Linux file server in an office full of Windows PCs, needs to know exactly how these protocols behave.

## Why now

The background is the long antitrust case in Europe. In 2004 the European Commission decided that Microsoft had abused its dominant position and ordered it to provide complete and accurate interoperability information for its work group server protocols, so that competing servers could work properly with Windows. Microsoft was slow, and in July 2006 the Commission fined it €280.5 million for not complying. In September 2007 Microsoft lost its appeal at the Court of First Instance.

The Commission's first reaction to today's news was cautious. It said that the announcement does not answer the question of whether Microsoft complied in the past, and noted that Microsoft had made at least four similar statements about interoperability before. It will judge by what actually happens.

## The patent question

Open documentation is not the same as freedom to implement. Microsoft says it will not sue open source developers for developing or distributing their implementations of these protocols non-commercially. Commercial distributors, however, will need a patent licence, which Microsoft promises at "reasonable" and low royalty rates. For projects that are free software but also sold by companies such as Red Hat or Novell, this distinction may be difficult in practice.

## What it means for Samba

The project that has the most at stake is Samba. Andrew Tridgell started it in the early 1990s to make Unix machines talk SMB, without any help from Microsoft. Most of what Samba knows about Windows networking was learned by reverse engineering: watching network traffic, guessing what each field meant, and testing against real Windows machines. Samba 3 can serve files to Windows clients and join a Windows domain as a member server, but replacing a Windows Active Directory domain controller is much harder, because a small misunderstanding in a protocol can break log-ons for a whole office.

Samba already took a step in December 2007, when the Protocol Freedom Information Foundation signed an agreement with Microsoft, under the European decision, to receive the work group server protocol documentation for a one-time fee of €10,000. Today's publication goes further, because the documents are public rather than confidential.

## My view

I welcome this, with some caution. Reverse engineering a protocol is slow and fragile, and good specifications can save years of work. But a promise to be open is easy to make, and the value depends on how accurate and complete the documents are, and on how the patent terms are applied. I think the real test will be in a few years: whether a Linux server can sit in a Windows network as an equal, not as a guest that is tolerated.

## Afterwards

On February 27, 2008, days after the announcement, the Commission fined Microsoft a further €899 million for not complying with the 2004 decision, one of the largest EU antitrust penalties at the time. The published specifications helped Samba's work on an Active Directory domain controller. Samba 4.0 was released on December 11, 2012, with a full Active Directory-compatible domain controller, which let organisations run Windows domain log-on services on Linux without Windows Server licences.

**Sources:** [Microsoft Makes Strategic Changes in Technology and Business Practices to Expand Interoperability](https://news.microsoft.com/source/2008/02/21/microsoft-makes-strategic-changes-in-technology-and-business-practices-to-expand-interoperability/), [Samba 4.0.0 release notes](https://www.samba.org/samba/history/samba-4.0.0.html), [Europe Has Mixed Reaction to Microsoft Openness (eWeek)](https://www.eweek.com/enterprise-apps/europe-has-mixed-reaction-to-microsoft-openness/), [PFIF agreement (Samba)](https://www.samba.org/samba/PFIF/)
