---
title: 'Heartbleed And The Fragile Trust Behind The Lock Icon'
excerpt: "How the 2014 Heartbleed bug in OpenSSL leaked server memory, why patching was not enough, and what it says about trust in open-source infrastructure."
date: 2014-04-13
permalink: /posts/2014/04/heartbleed-and-the-fragile-trust-behind-the-lock-icon/
tags:
  - security
  - web
  - software
---

On April 7, 2014, a security bug called Heartbleed was publicly disclosed, making a library most people had never heard of suddenly important to millions of people. The bug — CVE-2014-0160 — affected OpenSSL, the open-source cryptographic library used by the majority of servers to provide HTTPS connections.

## The specific technical mistake

The TLS protocol includes a "heartbeat" extension: a way for a client to tell a server that the connection is still alive, by sending a small payload and requesting the same payload back. The extension sends a payload along with a field specifying the payload's length.

The bug: OpenSSL did not verify that the stated length actually matched the real payload length. An attacker could send a heartbeat message with a 1-byte payload but claim the payload was 64 kilobytes. OpenSSL would respond with 64 kilobytes of memory from the server process — whatever happened to be stored adjacent to the actual payload.

Those 64 kilobytes might contain nothing interesting. Or they might contain passwords, session tokens, private keys for the server's SSL certificate, or private messages. Because the attack is a normal heartbeat request from the server's perspective, it typically leaves no trace in server logs.

The bug was introduced in OpenSSL 1.0.1 (March 2012) and went undetected for approximately two years. Neel Mehta of Google Security and researchers at Codenomicon independently discovered it around the same time. An estimated 17% of all HTTPS-enabled servers were vulnerable at disclosure.

## What it requires to fix

Patching is necessary but not sufficient. Servers running affected OpenSSL versions need to update. But if a private SSL key was exposed before the patch — and there is no way to know whether it was — patching alone does not close the risk. The exposed key can still be used to impersonate the server or decrypt previously intercepted traffic. Affected servers need to generate new private keys, obtain new certificates, and revoke the old certificates.

Changing user passwords on a service is only useful after the server itself is patched and re-certificated; changing a password before that does not help and may transmit the new password through the same vulnerable channel.

## Why the lock icon cannot tell you

There is an uncomfortable detail in the advice to revoke old certificates. Revocation only helps if the browser checks it, and in practice browsers often do not. A browser can ask the certificate authority whether a certificate is still valid, using a revocation list or the OCSP protocol. But if that check fails or times out, most browsers simply continue and show the lock anyway, because blocking every site whose authority is slow would make the web unusable. An attacker who can intercept a victim's traffic, which is exactly the attacker who would want a stolen key, can usually also block the revocation check.

Google said this openly in February 2012, when Adam Langley explained that Chrome would stop doing online revocation checks in most cases. His argument was that these checks are slow and give little real protection. Instead, Chrome relies on a list of important revoked certificates that Google pushes to browsers itself.

So the situation after Heartbleed is strange. A server operator can do everything right: patch, create a new key, get a new certificate and revoke the old one. Yet if an attacker copied the old key before the patch, many browsers may still accept a fake site using the old certificate until it expires. The lock icon on the user's screen looks the same in both cases.

## A bug with a name and a logo

Heartbleed was also unusual in how it reached the public. Most vulnerabilities are known only by a CVE number. This one had a memorable name, chosen by Ossi Herrala, a system administrator at Codenomicon, because the bug "bleeds" information out of the server's memory through the heartbeat feature. It also had a red heart logo and its own website, heartbleed.com, with plain-language answers to common questions.

This branding worked. Newspapers and television covered a bug in a cryptographic library, and many administrators who do not follow security mailing lists heard about it within a day. The downside is that a name and a logo make every bug sound equally dramatic, and ordinary users received a flood of conflicting advice about which passwords to change and when. Trust depends on clear communication as much as on correct code.

## What this reveals about infrastructure

For most users, Heartbleed was confusing because we are taught that HTTPS and the lock icon mean a connection is protected. They do — but "protected" means the encryption algorithm is sound and the connection is authenticated. It does not mean the software implementing the encryption is free of bugs.

The OpenSSL Foundation, at the time of the disclosure, was maintained by a small number of people with minimal funding, despite being critical infrastructure for a significant portion of the internet's security. The source code was publicly available for inspection, but "open source" does not automatically mean "extensively reviewed." It means the source can be reviewed. Whether it is, and by whom, depends on resources, attention, and priority. Heartbleed was a two-year-old bug in one of the most security-sensitive libraries in wide use.

The numbers are striking. Steve Marquess of the OpenSSL Software Foundation wrote on April 12 that the project normally receives only about $2,000 a year in donations, and that only one person works on OpenSSL full time. He argued that there should be at least half a dozen. Thousands of companies build products on this library, and very few of them pay anything back. When we see the lock icon, we are trusting, in part, the limited time of a very small and underfunded team.

Security is not a feature added at the end. It is a chain of software, configuration, processes, and human decisions, and a failure at any link can propagate to every system that depends on the chain above it.

**Sources:** [The Heartbleed Bug](https://heartbleed.com/), [OpenSSL Security Advisory, 07 Apr 2014](https://openssl-library.org/news/secadv/20140407.txt), [ImperialViolet: Revocation checking and Chrome's CRL](https://www.imperialviolet.org/2012/02/05/crlsets.html), [NPR: Who should pay to keep the Internet's locks secure?](https://www.npr.org/sections/alltechconsidered/2014/04/21/304143259/who-should-pay-to-keep-the-internets-locks-secure), [Fast Company: Why the security bug Heartbleed has a catchy logo](https://www.fastcompany.com/3028982/why-the-security-bug-heartbleed-has-a-catchy-logo)
