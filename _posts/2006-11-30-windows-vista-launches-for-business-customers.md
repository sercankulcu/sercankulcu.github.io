---
title: Windows Vista Launches for Business Customers
excerpt: "Windows Vista reached business customers on November 30, 2006: image-based deployment, volume activation, UAC and BitLocker, and the testing bill IT departments now face."
date: 2006-11-30
permalink: /posts/2006/11/windows-vista-launches-for-business-customers/
tags:
  - software
  - programming
  - computing-history
---

Microsoft made Windows Vista available to business customers with volume licences today, November 30, 2006. At an event in New York, Steve Ballmer launched it together with Office 2007 and Exchange Server 2007. Home users will have to wait until January 30, 2007 for the retail launch, but companies can start testing now. The final build, 6000.16386, was signed off at the beginning of November.

Vista has taken more than five years since Windows XP, mostly because the "Longhorn" project was restarted in 2004. For an IT department, though, the history matters less than a simpler question: what does it cost to move a few thousand desks to this system, and what do we get back?

## Deployment: one image for many machines

The change I find most useful for administrators is barely visible to users. Vista is installed from a file-based disk image in the new Windows Imaging Format (WIM), and Microsoft gives companies a tool called ImageX to create and edit such images. Under XP, many companies kept a separate disk image for each hardware model because the image depended on the machine's HAL. With Vista one image can, in principle, serve many different PCs, and drivers or updates can be added to the image without rebuilding it. The setup environment is also new: it runs on Windows PE 2.0, a small Windows that boots from CD or the network.

## Activation reaches the corporate network

Volume licence customers did not have to activate Windows XP. With Vista this changes. Microsoft calls the new scheme Volume Activation 2.0, and it offers two options. A company can run a Key Management Service (KMS) on its own network; client PCs activate against it and must check in again every 180 days, and the service only starts working once at least 25 Vista machines have contacted it. Smaller companies, or PCs that rarely see the office network, can use a Multiple Activation Key (MAK), which activates each machine once with Microsoft. The aim is to stop leaked corporate keys, which spread widely in the XP years. For administrators it is one more server to run and one more thing to explain when a laptop has been away for six months.

## Security as a management problem

User Account Control (UAC) is the feature that will create the most help desk calls. Even administrators now run with standard rights and must approve tasks that need more. For older programs that write to protected folders or registry keys, Vista quietly redirects those writes into a per-user location, so many of them keep working without changes. That "virtualization" is a temporary bridge, not a fix, and every internal application still has to be tested.

BitLocker, in the Enterprise and Ultimate editions, encrypts the whole system disk and can keep the key in a TPM chip on the motherboard. For companies whose laptops carry customer data, this is the strongest argument for Vista I have seen. Group Policy also gains many new settings, including control over which devices users may install (for example, blocking USB memory sticks) and central power management settings, something administrators previously needed third-party tools for.

## The bill

Many business applications were written in the XP era with the assumption that the user is an administrator. Printers, scanners and special hardware need new drivers, because Vista uses new driver models for graphics and sound, and many vendors are not ready. Hardware is a question too. Microsoft says a "Vista Capable" PC needs at least 512 MB of RAM, while a "Premium Ready" machine for the Aero interface needs 1 GB and a modern graphics card. Many office PCs bought two or three years ago do not meet the second level.

Microsoft offers the Business edition through normal volume channels, while Enterprise, with BitLocker and support for several interface languages in one image, is available only to companies with a Software Assurance agreement. Office 2007, launched on the same day, brings its own retraining cost with the new ribbon interface.

## My view

Technically, I think Vista is a better system to manage than XP. Image-based deployment, BitLocker and the privilege separation fix real problems that XP could not fix without breaking things. But "better foundation" is a hard thing to sell to a company whose XP machines work fine today. I expect most businesses to wait for the first service pack and buy Vista with new hardware rather than upgrade existing PCs. The companies that move early will probably be those with many laptops and strict data rules, where BitLocker alone pays for the testing.

## Afterwards

Business deployments were slower than Microsoft had projected. Many companies kept Windows XP on their existing PCs, and PC makers sold new machines with XP "downgrade rights" well into 2008. The difficult rollout shaped Windows 7, which kept Vista's driver model so that existing drivers continued to work, rather than adding new architectural changes.

**Sources:** [WDDM Overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/windows-vista-display-driver-model-design-guide)
