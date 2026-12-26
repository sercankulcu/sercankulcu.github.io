---
title: "HTTPS Is Becoming Everyone's Problem"
excerpt: "Why even simple sites should use HTTPS in 2015: what encryption protects, how Let's Encrypt automates certificates, and what the padlock does not guarantee."
date: 2015-12-13
permalink: /posts/2015/12/https-is-becoming-everyones-problem/
tags:
  - security
  - web
---

For years, HTTPS was associated mainly with banks, shopping carts, and login pages — places where passwords and credit card numbers obviously needed protection. A simple personal website or blog routinely stayed on plain HTTP. Certificates cost money, expired annually, required configuration, and for a blog about recipes or software notes, the effort seemed disproportionate.

That reasoning is becoming harder to sustain in December 2015.

## What HTTPS actually protects

HTTPS does more than protect passwords in transit. It encrypts the entire connection between a browser and a server, preventing network observers — whether that is a coffee shop owner, an ISP, or a government — from reading the content of any page or modifying it before it reaches the browser. Even a page containing only publicly readable text is meaningful to protect: the pattern of pages a person reads reveals interests, political views, health questions, and relationships that the person may not want disclosed.

The other function of HTTPS is authentication: the certificate proves to the browser that the server it is talking to is the server at the claimed domain, not a server that has inserted itself into the path. Without this, a network between you and the destination can serve different content than what the destination intended.

Two decisions from Google are accelerating the shift. In August 2014, Google announced HTTPS as a ranking signal — HTTPS sites receive a small ranking boost in search results. In December 2014, the Chrome team proposed marking all HTTP pages as non-secure. The signal is subtle now; the direction is clear.

HTTP/2, standardized in May 2015, provides significant performance improvements over HTTP/1.1 — multiplexed connections, header compression, server push. In practice, browsers only implement HTTP/2 over TLS, meaning switching to HTTPS is effectively required to benefit from the new protocol's performance gains.

## Let's Encrypt and the automation problem

One practical barrier to HTTPS adoption was always certificates. Domain validation certificates cost $10–100 per year from commercial CAs, expire annually, and require configuration steps that are easy to get wrong.

Let's Encrypt began its public beta on December 3, 2015 — ten days before this post. Backed by the EFF, Mozilla, Cisco, Akamai, and others, it provides free domain validation certificates through an automated protocol (ACME) that can handle issuance and renewal without manual steps. The official Let's Encrypt client can run on a server, verify domain ownership, and on some servers install the certificate, and renewal can be put in a scheduled script — a process that previously required reading documentation and managing calendar reminders.

Automation is the real change. Security practices that require manual steps, even simple ones, tend to be deferred until something breaks. A process that runs automatically once configured eliminates the category of failures that come from forgetting.

## What switching actually involves

For the owner of a small site, getting a certificate is only the first step. The work that follows is less visible but decides whether the move goes smoothly.

The first issue is certificate lifetime. Let's Encrypt certificates are valid for ninety days, not one or two years. In a November 2015 post the project explained the choice: a short lifetime limits the damage if a private key is stolen or a certificate is issued by mistake, and it pushes people to automate renewal. The project recommends renewing every sixty days. In other words, the short lifetime is meant to make manual renewal uncomfortable enough that nobody relies on it.

The second issue is mixed content. A page loaded over HTTPS that pulls a script, a stylesheet, or an image over plain HTTP is only partly protected. Modern browsers block such scripts outright and show a weaker padlock for insecure images. An old blog can contain hundreds of hard-coded `http://` links to its own images and to third-party widgets, and each one has to be found and changed. Embedded content from services that do not support HTTPS cannot be fixed by the site owner at all.

The third issue is making HTTPS the only way in. The site should answer plain HTTP requests with a permanent (301) redirect to the HTTPS address, so that old links and search results still work. After that, the server can send an HSTS header (HTTP Strict Transport Security, RFC 6797), which tells the browser to use HTTPS for that domain for a fixed period, even if the user types a plain `http://` address. After the first visit, HSTS closes the gap where an attacker could intercept a later unencrypted request; the very first request is still unprotected unless the domain is on a browser preload list. It should be enabled carefully, because a long HSTS period combined with a broken certificate locks visitors out.

None of these steps is hard on its own. Together, they explain why many sites delayed the move even when certificates were cheap: the cost was never only the certificate, it was the hours of cleanup around it.

## What HTTPS does not fix

A site with HTTPS is not automatically secure. A vulnerable web application, weak session management, or inadequate server configuration can all be exploited through an HTTPS connection. HTTPS protects data in transit between client and server; it does not protect data that is incorrectly stored, incorrectly handled, or readable by software that should not have access to it.

The lock icon means the channel is encrypted and authenticated. It does not mean the destination is trustworthy. These are different claims, and conflating them creates a false sense of safety.

The useful direction for the web is treating HTTPS as a default expectation rather than a special feature reserved for sensitive content. The question should shift from "does this page contain something worth protecting?" to "is there any good reason to send this connection in plaintext when encryption is free?"

**Sources:** [Let's Encrypt: Entering Public Beta](https://letsencrypt.org/2015/12/03/entering-public-beta.html), [Let's Encrypt: Why ninety-day lifetimes for certificates?](https://letsencrypt.org/2015/11/09/why-90-days.html), [RFC 6797: HTTP Strict Transport Security](https://datatracker.ietf.org/doc/html/rfc6797)
