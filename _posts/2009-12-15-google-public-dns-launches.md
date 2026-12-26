---
title: Google Public DNS Launches
excerpt: "Google Public DNS (8.8.8.8) in 2009: how DNS resolution and anycast work, the privacy trade-offs, and the later rise of DoT, DoH, 1.1.1.1 and Quad9."
date: 2009-12-15
permalink: /posts/2009/12/google-public-dns-launches/
tags:
  - technology
  - computing-history
  - history
---

On December 3, Google launched a free public DNS service at two easy addresses, 8.8.8.8 and 8.8.4.4. Anyone can now replace the DNS servers their Internet provider gives them with Google's. It sounds like a small, technical announcement, but almost everything we do online starts with a DNS lookup.

## What DNS does

DNS (the Domain Name System) translates names like `example.com` into the IP addresses that computers use to route traffic. Your computer usually asks a recursive resolver, normally run by your ISP. If the resolver does not already have the answer in its cache, it asks the root servers, then the servers for the top-level domain (.com), then the domain's own authoritative server. It then stores the answer for as long as the record's TTL (time to live) allows, so the next person asking gets it at once.

Because every page load starts with these lookups, a slow or unreliable resolver makes the whole internet feel slow, even when the connection itself is fast.

## Why Google is doing it

ISP resolvers vary a lot in quality. Some are slow or overloaded. Some do not respect TTLs and serve old records. And some practise NXDOMAIN redirection: when you mistype a domain name, instead of answering "this name does not exist", they send you to a search page full of adverts. That breaks the protocol, and it can confuse programs that rely on the correct error.

The main alternative so far has been OpenDNS, launched in 2006, at 208.67.222.222. It is fast and offers optional content filtering, but it also redirects mistyped names to its own search pages, which is how it makes money. Google promises not to do this. It says its resolver returns honest answers with no redirection, and it describes its goals as speed, security and correct results.

Speed comes partly from anycast. The same address, 8.8.8.8, is announced from Google data centres in many parts of the world, and normal Internet routing sends each query to a nearby one. Google also says it keeps caches warm by refreshing popular names before they expire.

Security matters more since last year. In 2008 Dan Kaminsky showed a practical way to poison resolver caches with forged answers. Google says its resolver defends against this by adding randomness to every query, such as random source ports and randomly mixing upper- and lower-case letters in the query name, which makes forged answers much harder to match. A public resolver also has to avoid being used in amplification attacks, where small spoofed queries cause large responses to flood a victim.

## The privacy question

The obvious question is what Google learns. Whoever runs your resolver can see which names you look up, which is close to a list of the sites you visit. That was always true of your ISP; now it can be true of Google instead.

Google has published a privacy page that explains its logging. Full IP addresses are kept only in temporary logs, which are deleted within 24 to 48 hours. The permanent logs keep only coarse location data, such as the city, and are not linked to other Google services, Google says.

## My view

Technically, this is a good service, and refusing NXDOMAIN redirection alone makes it better than many ISP resolvers. An address this easy to remember is also a small gift to anyone who has ever typed DNS settings by hand. But I would not switch without thinking. Using 8.8.8.8 means trusting Google's promises about logs. For many people, especially those whose ISP resolver is bad, that trade will be worth it. For others, a well-run local resolver is still the more private choice.

## Afterwards

In 2013 Google Public DNS added full DNSSEC validation. Encrypted DNS then became a major topic: DNS over TLS was standardised in 2016 and DNS over HTTPS in 2018. Quad9 (9.9.9.9) launched in November 2017 with malware blocking, and Cloudflare's 1.1.1.1 launched on April 1, 2018 with privacy as its main selling point. In May 2020 Chrome began using DNS over HTTPS automatically for users whose resolver supported it. For system administrators, a ping to 8.8.8.8 became one of the most common ways to check whether a network connection works at all.

**Sources:** [Google Public DNS privacy (Google for Developers)](https://developers.google.com/speed/public-dns/privacy), [Introducing Google Public DNS (Official Google Blog, December 3, 2009)](https://googleblog.blogspot.com/2009/12/introducing-google-public-dns.html)
