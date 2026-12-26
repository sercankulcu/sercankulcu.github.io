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

Two computers with a secure connection between them sometimes have nothing to say to each other for a while. So that the connection stays open, one of them may send a small message, a heartbeat, which means roughly "are you still there? Please repeat these 4 bytes." The other one repeats the 4 bytes, and both are satisfied.

Now suppose that somebody sends 1 byte and writes that it is 65,535 bytes long. A careful server would notice. For the last two years, a server with OpenSSL has instead sent back the 1 byte and then, to be helpful, the next 64 KB of whatever was in its memory.

This is Heartbleed, officially CVE-2014-0160. It was found independently by Neel Mehta of Google Security and by a team at the company Codenomicon, and it was made public on April 7. The attacker needs no password, and in a normal configuration the server's logs show nothing. OpenSSL is the library that does the encryption for most Apache and nginx servers, and Netcraft estimates that about 17 percent of the web's trusted HTTPS servers, around half a million sites, were vulnerable.

## What was in the 64 KB

Nobody can choose what comes back. It is whatever happened to lie next to the message at that moment. But the attacker can ask again as often as he likes, and the memory of a busy server is an interesting place. It holds passwords that users have just typed, and session tokens, with which one can enter an account without any password. It may also hold the private key of the server itself, which can open traffic that was recorded earlier as well as traffic still to come. The people at Codenomicon attacked their own services from outside and came away with the secret keys of their certificates.

Yahoo Mail, LastPass and Tumblr were among the services that were vulnerable and warned their users. The Canada Revenue Agency reported that somebody had used the bug to take about 900 social insurance numbers in the days after the announcement.

There is also a question about the two years before it. On April 11 a news report claimed that the National Security Agency had known about Heartbleed for about that long. The NSA denied it. The report has sharpened an older debate: whether a government agency that finds such a hole should have it repaired or keep it for its own use.

## Inside the code

The heartbeat code was written by Robin Seggelmann, who had also co-authored RFC 6520, the document that describes the extension. He sent his patches to the OpenSSL developers in December 2011, and Stephen Henson, one of the core developers, reviewed them and committed them on December 31. The code reached the world in OpenSSL 1.0.1 on March 14, 2012, and every version up to 1.0.1f contained it. Seggelmann has since called it a simple programming mistake that both he and the reviewer missed.

The mistake is easy to see once you know where to look. When a heartbeat message arrives, the function `tls1_process_heartbeat()` reads a 16-bit length field from the message into a variable called `payload`, keeps a pointer `pl` to the start of the data, allocates a buffer for the response, and then copies the data back:

```c
memcpy(bp, pl, payload);
```

The value of `payload` comes from the attacker. Nothing compares it with the number of bytes that really arrived, so `memcpy` reads past the end of the message into whatever lies next to it on the heap.

The fix in version 1.0.1g, prepared by Adam Langley and Bodo Moeller, adds the missing comparison. If the type byte, the two length bytes, the claimed payload and the 16 bytes of required padding do not fit inside the record that was received, the message is silently discarded, as RFC 6520 already required. For administrators who could not upgrade at once, the advisory offered a second option: compile OpenSSL again with `-DOPENSSL_NO_HEARTBEATS`, which removes the feature completely.

This is a classic C bug. A length from the network was trusted, and the language does not check the bounds of an array by itself. The same pattern appears in many older vulnerabilities, and each time it strengthens the case for writing security libraries in a memory-safe language.

## Could the private key really be stolen?

In the first days, there was real doubt about the worst case. Each request returns only 64 KB from the heap, and the long-lived private key might sit elsewhere in memory. On April 11, CloudFlare wrote that it had not managed to extract a key in its own tests and that it might be very hard. To find out, it set up a public challenge: a server running the vulnerable OpenSSL, and an invitation to steal its key.

The answer came the same day. Software engineer Fedor Indutny submitted the correct private key after sending around 2.5 million requests. Ilkka Mattila of the Finnish NCSC-FI followed soon after, and others including Rubin Xu of the University of Cambridge and Ben Murphy also succeeded. Indutny's method was to search the leaked memory for one of the prime factors of the RSA key; finding either prime is enough to rebuild the whole private key.

## Why the patch is not enough

The corrected version was ready on the day of the announcement, and Red Hat, Ubuntu, Debian and FreeBSD sent out emergency packages. But a patch only stops the leak. It does not bring back what has already leaked, and since the logs are silent, no administrator can say whether anything has.

One therefore has to assume the worst and work in the right order. First comes the update. Then the certificates have to be revoked and issued again with new keys, which is why the certificate authorities have had such a busy week. Then all open sessions have to be ended, and only after that should the users be asked to change their passwords, because a new password typed into a leaking server is no better than the old one.

For the next time, there is a useful precaution called forward secrecy. With ephemeral Diffie-Hellman key exchange, every session gets its own temporary key, and a stolen private key cannot open the traffic that was recorded in the past. It would not have prevented Heartbleed, but it would have made the two silent years before it much less worrying.

## Afterwards

The LibreSSL fork, launched by the OpenBSD project on April 22, 2014, removed over 90,000 lines of C code from OpenSSL in its first week of development.

**Sources:** [The Heartbleed Bug](https://heartbleed.com/), [OpenSSL Security Advisory, 07 Apr 2014](https://openssl-library.org/news/secadv/20140407.txt), [The Register: Heartbleed coder Robin Seggelmann](https://www.theregister.com/software/2014/04/11/openssl-heartbleed-bloody-nose-for-open-source-bleeding-hearts/1501213), [CloudFlare: The results of the CloudFlare Challenge](https://blog.cloudflare.com/the-results-of-the-cloudflare-challenge/), [CloudFlare: Can you get private SSL keys using Heartbleed?](https://blog.cloudflare.com/answering-the-critical-question-can-you-get-private-ssl-keys-using-heartbleed/), [Netcraft: Half a million widely trusted websites vulnerable to Heartbleed bug](https://netcraft.com/blog/half-a-million-widely-trusted-websites-vulnerable-to-heartbleed-bug), [LibreSSL: The First 30 Days (InfoQ)](https://www.infoq.com/news/2014/05/libre-ssl-first-30-days)
