---
title: Cloudflare Launches 1.1.1.1 Public DNS
excerpt: "Cloudflare's 1.1.1.1 resolver, launched with APNIC in 2018, promised short log retention and offered DNS over HTTPS and TLS; the post explains why it matters."
date: 2018-04-15
permalink: /posts/2018/04/cloudflare-launches-1-1-1-1-public-dns/
tags:
  - hardware
  - software
  - computing-history
---

Cloudflare launched its public DNS resolver at 1.1.1.1 on April 1, 2018. The date was a small joke: written the American way, April 1 is 4/1, and the launch went ahead on April Fool's Day so that nobody would forget it. The secondary address is 1.0.0.1. Two weeks on, it is worth writing down what it actually is and why it got so much attention.

## What a resolver does

Every time you type a domain name, your device asks a resolver to turn that name into an IP address. Most people never choose a resolver; they use whatever their ISP hands out automatically. That resolver therefore sees a list of every site the household visits, with timestamps. Public alternatives existed long before Cloudflare: OpenDNS since 2006 and Google Public DNS at 8.8.8.8 since December 2009. Cloudflare's pitch was that its service would be both faster and more private than these.

## The address

The address itself has a story. 1.1.1.1 belongs to APNIC, the regional internet registry for the Asia-Pacific region. APNIC had held it for years but could not use it, because many devices and networks had used 1.1.1.1 as a placeholder or test address, so it received a constant flood of junk traffic. Cloudflare offered its network to absorb and study that traffic, and in exchange it could run the resolver on the address. APNIC gets research data on the garbage; Cloudflare gets an address that anyone can remember. The same history also means that 1.1.1.1 does not work on some networks yet, where a router or a hotspot portal still treats it as its own internal address.

## Speed

Cloudflare runs an anycast network in more than 150 cities, so a query is usually answered by a nearby data centre. Its launch post cited DNSPerf, an independent monitoring service, which put 1.1.1.1 at around 14 ms average response time worldwide. On DNSPerf's public rankings at the time, OpenDNS was at about 20 ms and Google's 8.8.8.8 at about 34 ms. These are averages across many test locations, and what you feel at home depends on your own distance to the nearest server, but the claim of "the fastest resolver" was defensible.

## Privacy

The more interesting part is the privacy promise. Cloudflare said it would never write the querying IP address to disk, would wipe all logs within 24 hours, and would not use the data for advertising. It also retained KPMG to audit these practices every year, which is more than earlier public resolvers had offered.

The timing explains why this mattered. In March 2017 the US Congress repealed the FCC's broadband privacy rules before they took effect, which left American ISPs free to use and sell customers' browsing data. DNS queries are a cheap way to collect exactly that, because nearly every connection starts with a lookup. Moving to a third-party resolver takes that view away from the ISP, although it hands it to the resolver operator instead. With 1.1.1.1 you are trusting Cloudflare and its auditor rather than your ISP.

## Encryption

Classic DNS has run in plain text over UDP port 53 since the 1980s. Even when a website uses HTTPS, the lookup before the connection can be read, and even changed, by anyone on the path. 1.1.1.1 supports both newer fixes from launch: DNS over TLS on port 853 and DNS over HTTPS at https://cloudflare-dns.com/dns-query. DNS over TLS is already a published standard and DNS over HTTPS is still an IETF draft. Support in operating systems and browsers is thin, so most users today get the speed and the logging policy but not yet the encryption.

## My view

I like the service and I like that the privacy policy comes with an audit. My hesitation is about concentration. Cloudflare already sits in front of a large share of the web, and if many people move their DNS to it, more of the internet's traffic data passes through one company. A resolver is a decision about whom you trust, and I would rather people made that decision knowingly than by default.

## Afterwards

In April 2019, Cloudflare announced the WARP VPN product. In February 2020, Mozilla Firefox made Cloudflare's DoH resolver the default DNS provider for US users, so that lookups in the browser no longer went through the operating system's configured resolver. The decision generated controversy from ISPs and enterprise network administrators who relied on DNS for content filtering and internal hostname resolution. In April 2020, Cloudflare launched 1.1.1.1 for Families (1.1.1.2 blocking malware, 1.1.1.3 blocking malware and adult content). WARP and 1.1.1.1 for Families were both built on the 1.1.1.1 resolver infrastructure.

**Sources:** [Announcing 1.1.1.1: the fastest, privacy-first consumer DNS service (Cloudflare Blog)](https://blog.cloudflare.com/announcing-1111/)
