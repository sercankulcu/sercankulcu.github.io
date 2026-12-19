---
title: Heartbleed Reveals a Serious OpenSSL Weakness
excerpt: "Heartbleed, the 2014 OpenSSL Heartbeat bug, leaked 64 KB of server memory per request; the post explains the damage and the patch, revoke and reset response."
date: 2014-04-15
permalink: /posts/2014/04/heartbleed-reveals-a-serious-openssl-weakness/
tags:
  - security
  - software
  - computing-history
---

Heartbleed (CVE-2014-0160) was publicly disclosed on April 7, 2014, simultaneously by Neel Mehta of Google Security and the Codenomicon research team. The vulnerability had existed in OpenSSL versions 1.0.1 through 1.0.1f since the Heartbeat extension was added on March 14, 2012 — meaning the flaw had been present for over two years before discovery. Netcraft estimated that about 17 percent of the web's trusted HTTPS servers, around half a million sites, were vulnerable, most of them Apache and nginx installations built on OpenSSL. The Heartbeat extension (RFC 6520) was designed to keep TLS sessions alive without a full handshake: a client sends a payload and declares its length, and the server echoes the same data back. OpenSSL's implementation in `tls1_process_heartbeat()` failed to validate that the declared length matched the actual payload length provided. An attacker could send a 1-byte payload while claiming a length of 65,535 bytes, causing OpenSSL to copy 64 KB of process memory — whatever happened to reside adjacent to the buffer — directly into the heartbeat response. The attack required no authentication and left no log traces in standard server configurations.

The 64 KB of leaked memory was unpredictable in content but potentially catastrophic in value. Repeated requests could extract server private keys (allowing decryption of past and future TLS traffic), session tokens (enabling session hijacking without credentials), plaintext passwords recently processed by the server, and other application secrets held in memory. The Codenomicon team demonstrated successful extraction of a server's private key from a live OpenSSL instance, confirming the worst-case scenario. Certificate authorities faced an unprecedented load: within days of disclosure, organizations began mass certificate revocation and reissuance, stressing OCSP responders and CRL distribution points globally. OpenSSL 1.0.1g, released the same day as disclosure, patched the flaw by adding proper bounds checking. Operating system vendors — including Red Hat, Ubuntu, Debian, and FreeBSD — pushed emergency packages. The National Security Agency was later reported to have been aware of Heartbleed for approximately two years before the public disclosure, a claim the NSA denied; the allegation intensified debates about whether government agencies should disclose vulnerabilities in critical infrastructure rather than stockpiling them for offensive use.

Remediation required a layered response beyond simply patching the library. Administrators had to: update OpenSSL, revoke and reissue all TLS certificates (since private keys may have been compromised before the patch), invalidate all active session tokens, and recommend users change passwords on affected services. Major services including Yahoo Mail, LastPass, and Tumblr were confirmed vulnerable and issued advisories. The Canada Revenue Agency reported that attackers had used Heartbleed to steal approximately 900 social insurance numbers in the days after disclosure. For developers, Heartbleed demonstrated the consequences of memory-unsafe code in critical security libraries and increased interest in memory-safe alternatives. Heartbleed also accelerated the adoption of forward secrecy — ephemeral Diffie-Hellman key exchange — since forward secrecy ensured that even a compromised private key could not decrypt previously captured traffic sessions.

## Inside the code

The heartbeat code was written by Robin Seggelmann, who had also co-authored RFC 6520. He sent his patches to the OpenSSL developers in December 2011, and Stephen Henson, one of the core developers, reviewed them and committed them on December 31, 2011. The code shipped to the world in OpenSSL 1.0.1 on March 14, 2012. Seggelmann has since called it a simple programming mistake that both he and the reviewer missed.

The mistake is easy to see once you know where to look. When a heartbeat message arrives, `tls1_process_heartbeat()` reads a 16-bit length field from the message into a variable called `payload`, keeps a pointer `pl` to the start of the payload data, allocates a response buffer, and then copies the payload back:

```c
memcpy(bp, pl, payload);
```

The value of `payload` comes from the attacker. Nothing compares it with the number of bytes that actually arrived in the record, so `memcpy` happily reads past the end of the real data into whatever lies next to it on the heap. The fix in 1.0.1g, prepared by Adam Langley and Bodo Moeller, adds exactly the missing comparison: if the type byte, the two length bytes, the claimed payload and the 16 bytes of required padding do not fit inside the record that was received, the message is silently discarded, as RFC 6520 already required. For administrators who could not upgrade at once, the advisory offered a second option: recompile OpenSSL with `-DOPENSSL_NO_HEARTBEATS`, which removes the feature completely.

This is a classic C bug. A length field from the network was trusted, and the language does not check array bounds by itself. The same pattern, a length taken from input and used in a copy without checking, appears in many older vulnerabilities.

## Could the private key really be stolen?

In the first days, there was real doubt about the worst case. Each request returns only 64 KB from the heap, and the long-lived private key might sit elsewhere in memory. On April 11, CloudFlare wrote that it had not managed to extract a key in its own tests and that it might be very hard. To find out, it set up a public challenge: a server running the vulnerable OpenSSL, and an invitation to steal its key.

The answer came the same day. Software engineer Fedor Indutny submitted the correct private key after sending around 2.5 million requests. Ilkka Mattila of the Finnish NCSC-FI followed soon after, and others including Rubin Xu of the University of Cambridge and Ben Murphy also succeeded. Indutny's method was to search the leaked memory for one of the prime factors of the RSA key; finding either prime is enough to rebuild the whole private key. The challenge ended the debate. Key theft was practical, so revoking and reissuing certificates was necessary, not just cautious.

## Afterwards

The LibreSSL fork, launched by the OpenBSD project on April 22, 2014, removed over 90,000 lines of code from OpenSSL in its first month of development.

**Sources:** [The Heartbleed Bug](https://heartbleed.com/), [OpenSSL Security Advisory, 07 Apr 2014](https://openssl-library.org/news/secadv/20140407.txt), [The Register: Heartbleed coder Robin Seggelmann](https://www.theregister.com/software/2014/04/11/openssl-heartbleed-bloody-nose-for-open-source-bleeding-hearts/1501213), [CloudFlare: The results of the CloudFlare Challenge](https://blog.cloudflare.com/the-results-of-the-cloudflare-challenge/), [CloudFlare: Can you get private SSL keys using Heartbleed?](https://blog.cloudflare.com/answering-the-critical-question-can-you-get-private-ssl-keys-using-heartbleed/), [Netcraft: Half a million widely trusted websites vulnerable to Heartbleed bug](https://netcraft.com/blog/half-a-million-widely-trusted-websites-vulnerable-to-heartbleed-bug)
