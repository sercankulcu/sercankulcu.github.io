---
title: Google Open-Sources the VP8 Video Codec
excerpt: "Google opened VP8 and launched WebM in May 2010 to break the HTML5 H.264 vs. Theora deadlock; covers MPEG-LA's patent challenge and the path to VP9 and AV1."
date: 2010-05-19
permalink: /posts/2010/05/google-open-sources-the-vp8-video-codec/
tags:
  - technology
  - computing-history
  - history
---

Today, on the first day of Google I/O, Google released the VP8 video codec as open source and announced WebM, a new open media format for the web. This is the move many people expected when Google bought On2 Technologies, the company that created VP8. The purchase, worth about $124.6 million, closed on February 19, three months ago.

## What Google released

WebM combines three pieces. Video is encoded with VP8. Audio uses Vorbis, the royalty-free codec from Xiph.org. Both go into a container based on Matroska, the format behind .mkv files. Google has published the VP8 specification and its reference encoder and decoder, called libvpx, under a BSD-style licence, with an irrevocable royalty-free patent grant. In plain words, anyone may use, change and ship VP8 without paying Google or asking permission.

VP8 is the eighth generation of On2's codecs. Earlier versions are not new to the industry: VP6 is widely used in Flash video, and VP7 has been used for Skype video calls.

The support announced today is broad. Mozilla and Opera will support WebM in their browsers, as will Chrome. Adobe says Flash Player will add VP8. Microsoft says Internet Explorer 9 will play VP8 video if the user installs the codec. Chip makers such as AMD, ARM, NVIDIA and Qualcomm are listed among more than forty partners. YouTube is already serving some videos in WebM in its HTML5 test. Apple has said nothing.

## The problem it tries to solve

Since 2007 the HTML5 `<video>` element has had a hole in the middle: nobody can agree on which codec all browsers should support.

H.264 is the industry standard. It is used on Blu-ray discs, in HD television, on the iPhone, on YouTube and in Flash. It compresses well and has hardware decoders in almost every new device. But it is covered by patents licensed through the MPEG LA pool. MPEG LA said in February that it will not charge royalties for internet video that is free to end users until the end of 2015, but after that the terms are unknown. For Mozilla, which gives its browser away and cannot pay per-copy licences, H.264 is not an option at all.

Ogg Theora, from Xiph.org, is royalty-free. Interestingly, it is based on On2's much older VP3. But most people consider its compression clearly worse than H.264's. Safari supports only H.264, Firefox and Opera only Theora, and Chrome supports both. As a result, the HTML5 specification currently names no required codec.

VP8 is Google's attempt to break this deadlock with a codec that Google and On2 say is competitive with H.264 in quality, and free of licence fees.

## The open question: patents

The big uncertainty is legal, not technical. Just a few weeks ago, in an email that was widely reported, Steve Jobs wrote that all video codecs are covered by patents and that a patent pool was being assembled to go after Theora and other open-source codecs. Google says it has examined VP8 carefully and stands behind its patent grant. But a grant only covers Google's own patents. If other companies believe VP8 uses their inventions, the "royalty-free" label could be challenged.

## My view

I think this is good news for the open web, whatever happens next. A free, reasonably modern codec backed by YouTube's traffic and three major browsers is a much stronger position than Theora ever had. The weaknesses are hardware and patents. Today almost every phone decodes H.264 in hardware and almost none decodes VP8, which matters a lot for battery life. And until the patent question is tested, some companies will stay cautious. The codec war is not over, but for the first time it is a real contest.

## Afterwards

MPEG LA announced that it was looking for patents that might be essential to VP8, with a view to forming a pool. This created uncertainty about the royalty-free claim and slowed VP8 adoption in hardware decoders and mobile browsers. In March 2013, Google and MPEG LA reached an agreement under which Google licensed the relevant patents and could sublicense them to VP8 users, which removed much of the patent uncertainty. VP9, released in 2013, was designed to need about half the bit rate of VP8 for the same quality, and by 2015 it was a major codec on YouTube. AV1 was developed in 2015–2018 by the Alliance for Open Media, a consortium including Google, Mozilla, Microsoft, Apple, Intel, ARM, Amazon and Netflix. It drew heavily on VP9's design, delivered about 30% better compression than VP9, and became the royalty-free successor for streaming services and browsers.

**Sources:** [About WebM (The WebM Project)](https://www.webmproject.org/about/), [Google and MPEG LA sign licensing agreement covering VP8 (TechCrunch)](https://techcrunch.com/2013/03/07/google-and-mpeg-la-sign-licensing-agreement-covering-googles-vp8-video-codec-clearing-the-way-for-wider-adoption), [Nokia patent disclosure on VP8 (IETF, March 2013)](https://datatracker.ietf.org/ipr/2035/), [VP9 (Wikipedia)](https://en.wikipedia.org/wiki/VP9)
