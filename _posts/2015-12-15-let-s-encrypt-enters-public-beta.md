---
title: Let's Encrypt Enters Public Beta
excerpt: "Let's Encrypt's December 2015 public beta: free 90-day certificates, the ACME protocol, the EFF-developed client, and why the 90-day lifetime matters."
date: 2015-12-15
permalink: /posts/2015/12/let-s-encrypt-enters-public-beta/
tags:
  - technology
  - computing-history
  - history
---

Let's Encrypt entered public beta on December 3, 2015. Until then, a site owner needed an invitation to get a certificate. Now anyone who controls a domain can get one, for free, with a few commands.

## Who is behind it

The certificate authority was announced in November 2014 by the Internet Security Research Group (ISRG), a non-profit backed by the Electronic Frontier Foundation, Mozilla, Cisco, Akamai and IdenTrust. The limited beta started on September 12, 2015, and the first certificate was issued two days later. On October 19, IdenTrust cross-signed Let's Encrypt's intermediate certificates. This detail matters more than it seems: getting a new root certificate into every browser and operating system takes years, and the cross-signature meant that Let's Encrypt certificates were trusted by all major browsers immediately. During the limited beta more than 26,000 certificates were issued.

## How it works

The core of the service is a protocol called ACME (Automatic Certificate Management Environment). A client program on the server asks for a certificate and then proves that it controls the domain. It can do this with an HTTP challenge, placing a token at a specific URL on the site, or with a TLS challenge, presenting a special certificate on port 443. A DNS challenge, which uses a TXT record in the domain's zone, is being tested but is not yet accepted in production. When the check passes, the client receives a signed Domain Validation (DV) certificate.

The certificates are valid for 90 days, while commercial certificates are usually sold for one to three years. This is a deliberate choice. A short lifetime limits the damage if a private key is stolen, and it forces people to automate renewal instead of doing it by hand once a year and forgetting. The official client, developed with the EFF and currently called simply `letsencrypt`, can request the certificate and configure Apache automatically; support for Nginx is still experimental.

## Why this matters

Before Let's Encrypt, HTTPS was a small but real barrier for small sites. A DV certificate from a commercial CA such as Comodo, Symantec or GlobalSign cost somewhere between ten and a hundred dollars a year. Extended Validation certificates, the ones that show the company name in a green address bar, cost much more and required checks of the company's identity. A few free options existed, but none were built for automation.

The money was only part of the problem. The process itself was tedious: generate a private key and a Certificate Signing Request, paste the request into a web form, wait for an email, download the certificate, edit the web server's configuration and restart it. Then do it all again next year, and hope that the person who knew how was still around. Expired certificates on real sites are common for exactly this reason. ACME turns every one of these steps into something a program can do in seconds.

## What is still missing

The project itself says the beta label stays because the client experience needs more work, especially across different platforms. Only DV certificates are offered; there are no wildcard or EV certificates. Shared hosting users depend on their provider to add support, because they cannot run a client on the server. And some people worry about putting so much of the web's security in the hands of a single free CA.

## My view

I think the 90-day lifetime is the smartest part of the design. It looks like an inconvenience, but it pushes everyone towards automation, and automated renewal is more reliable than any reminder in a calendar. If the service stays stable, I expect "this small site does not need HTTPS" to become a hard argument to make within a few years.

## Afterwards

The DNS challenge was enabled in production on January 20, 2016. By March 2016, three months after the public beta opened, Let's Encrypt had issued one million certificates. By early 2017 more than half of page loads in Firefox used HTTPS, with Let's Encrypt already among the largest certificate authorities. Browsers increased the pressure: Chrome 56 (January 2017) began marking HTTP pages with password or credit card fields as "Not Secure", and Chrome 68 (July 2018) extended the label to all HTTP pages. Within about three years of the public beta, HTTPS had become the default expectation for public websites. In 2019 the ACME protocol was published as RFC 8555.

**Sources:** [Entering Public Beta (Let's Encrypt, December 3, 2015)](https://letsencrypt.org/2015/12/03/entering-public-beta.html), [Announcing Let's Encrypt (November 18, 2014)](https://letsencrypt.org/2014/11/18/announcing-lets-encrypt.html), [Public Beta: December 3, 2015 (Let's Encrypt, November 12, 2015)](https://letsencrypt.org/2015/11/12/public-beta-timing.html), [Let's Encrypt is Trusted (October 19, 2015)](https://letsencrypt.org/2015/10/19/lets-encrypt-is-trusted.html), [On the state of the dns-01 challenge (Let's Encrypt Community, December 2015)](https://community.letsencrypt.org/t/on-the-state-of-the-dns-01-challenge/4805), [DNS-01 enabled in production (Let's Encrypt Community, January 20, 2016)](https://community.letsencrypt.org/t/shouldnt-verification-via-dns-record-be-a-priority/604/45), [Our Millionth Certificate (Let's Encrypt, March 8, 2016)](https://letsencrypt.org/2016/03/08/our-millionth-cert.html), [We're Halfway to Encrypting the Entire Web (EFF, February 2017)](https://www.eff.org/deeplinks/2017/02/were-halfway-encrypting-entire-web)
