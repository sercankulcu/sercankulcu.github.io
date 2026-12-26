---
title: Google Chrome Begins Stronger HTTPS Warnings
excerpt: "Chrome 68 labels every HTTP page 'Not secure'. How Let's Encrypt, HTTP/2 and HSTS made that step possible and how HTTPS use grew."
date: 2018-07-24
permalink: /posts/2018/07/google-chrome-begins-stronger-https-warnings/
tags:
  - security
  - software
  - computing-history
---

Chrome 68 shipped on July 24, 2018 with a single widely noticed change: every HTTP page displayed a “Not secure” label in the address bar's security chip, to the left of the URL. Previously, Chrome and other browsers had used a positive indicator model — HTTPS pages showed a green padlock icon with or without the domain name, while HTTP pages showed nothing or a neutral icon, creating the impression that HTTP was a safe baseline rather than an actively insecure choice. Google had been phasing in the change across multiple Chrome releases: Chrome 56 (January 2017) first added the “Not secure” label on HTTP pages containing password or credit card input fields; Chrome 62 (October 2017) extended the label to all HTTP pages with any form input and all HTTP pages in Incognito mode; Chrome 68 expanded it to all HTTP pages unconditionally. The next step is already scheduled: Chrome 70, due in October 2018, will turn the label red when users begin typing into any HTTP page, adding visual urgency at the moment of risk. Google had announced this incremental plan in September 2016 as part of its public commitment to treating HTTPS as the baseline security assumption for the web.

Google could only make this move because the cost of compliance had collapsed. A browser that labels most of the web "Not secure" while certificates are expensive and hard to manage would mostly punish small sites. Let's Encrypt, which had entered public beta in December 2015, removed that excuse. Before free automated certificates, commercial CAs charged $10–$100/year for domain-validated certificates, and manual renewal processes made certificate expiration a common operational failure mode. Let's Encrypt's ACME protocol and the EFF's Certbot client automated the entire process — generating a private key, proving domain control, receiving a 90-day certificate, and configuring the web server — in a single command, at no cost. HTTP/2 meant the warning came with a reward attached: the HTTP/2 specification (RFC 7540, May 2015) theoretically allowed plaintext HTTP/2, but all major browsers implemented HTTP/2 exclusively over TLS, so a site that migrated to get rid of the label also gained multiplexed connections, header compression (HPACK), and server push.

## From rewarding HTTPS to warning about HTTP

The deeper change in Chrome 68 is in how the browser talks to users. For twenty years, browsers used a positive signal: a padlock, later a green "Secure" label, appeared when a connection was encrypted, and nothing special appeared when it was not. That design made sense when HTTPS was rare and expensive. It also taught people that a plain page was normal and that the padlock was a bonus.

Google's plan reverses this. In a May 2018 post, the Chrome team said that users should expect the web to be safe by default, and that warnings should appear only when something is wrong. Chrome 68 adds the negative half of that plan. The positive half follows in Chrome 69, planned for September 2018, which will remove the green "Secure" word from HTTPS pages and show only a grey padlock. When that is done, an encrypted page will look ordinary, and only an unencrypted one will draw attention.

I think this is the right order. Warnings lose their effect when they appear everywhere, so Google waited until most traffic was already encrypted. Its February 2018 announcement gave the numbers: over 68% of Chrome traffic on Android and Windows and over 78% on Chrome OS and Mac was protected, and 81 of the top 100 websites used HTTPS by default. At that level the "Not secure" label marks the exception, not the rule. Google also added a mixed-content check to its Lighthouse auditing tool, so site owners can find the HTTP resources that still break their pages.

The risk is the familiar one from the padlock era, now inverted: people may read the absence of a warning as a sign that a site is trustworthy. Encryption says nothing about who runs the site, and phishing pages can get certificates as easily as anyone else.

The push that led to Chrome 68 has already produced measurable results. Google's HTTPS Transparency Report showed a majority of Chrome page loads over HTTPS by mid-2018, up sharply from early 2015. The “Not secure” label increased user-visible security indicators for HTTP sites, creating pressure from users (who saw unfamiliar warnings in their browsers) on webmasters who hadn't upgraded. The HSTS (HTTP Strict Transport Security) preload list, maintained by Google and embedded in Chrome, Firefox, and Safari, allowed sites to declare they should always be accessed over HTTPS even if the user typed the HTTP URL — preventing SSL-stripping attacks where a network observer downgraded a site's first-load response before the browser learned the HTTPS redirect. Several top-level domains (such as .bank and .insurance) were submitted to the preload list, making HTTPS mandatory for all websites on those TLDs. Mozilla Firefox has warned about HTTP pages with password fields since January 2017.

## Afterwards

Safari began to show "Not Secure" for all HTTP pages in March 2019, with Safari 12.1 and iOS 12.2. Let's Encrypt issued its one billionth certificate in February 2020.

**Sources:** [A secure web is here to stay (Chromium Blog)](https://blog.chromium.org/2018/02/a-secure-web-is-here-to-stay.html), [One Billion Certs (Let's Encrypt)](https://letsencrypt.org/2020/02/27/one-billion-certs.html), [Evolving Chrome's security indicators (Chromium Blog)](https://blog.chromium.org/2018/05/evolving-chromes-security-indicators.html), [Safari Browser "Not Secure" Warning (DigiCert)](https://www.digicert.com/blog/safari-browser-not-secure-warning-re)
