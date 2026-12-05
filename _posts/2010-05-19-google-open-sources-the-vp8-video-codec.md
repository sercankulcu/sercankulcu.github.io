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

Google open-sourced the VP8 video codec on May 19, 2010 at Google I/O (May 19–20, 2010), alongside the announcement of the WebM media format, approximately three months after completing its $124.6 million acquisition of On2 Technologies (February 19, 2010). On2's VP8 was the eighth-generation codec from the company; VP7 had been the video codec used in Skype calls. Google published the VP8 specification and reference encoder/decoder (libvpx) under a BSD-style license with an irrevocable royalty-free patent grant, making both the standard and the implementation free to use and implement without licensing fees or formal negotiations. WebM combined VP8 video with Vorbis audio (the royalty-free audio codec from Xiph.org) in a container derived from the Matroska (.mkv) container format, all under open, royalty-free terms. Mozilla, Google, and Opera committed immediately; Apple did not add WebM to Safari; Microsoft announced it would support WebM in Internet Explorer 9 only if users installed the codec separately.

The context was the HTML5 video codec war: browser vendors had been debating which video codec to specify for the `<video>` element since 2007. H.264 (MPEG-4 AVC, maintained by the MPEG-LA patent pool) was the industry standard — used in Blu-ray, HDTV broadcast, iPhone video, YouTube, and Flash video — but its patent licensing (administered by MPEG-LA, covering encoders, decoders, and end-to-end video services above a royalty threshold) was incompatible with the open-web principles behind HTML5. Ogg Theora (the Xiph.org codec, derived from On2's VP3) was royalty-free but considered inferior in compression efficiency to H.264. The HTML5 specification draft had been unable to name a single required codec precisely because of this H.264 vs. Theora impasse. VP8's open-sourcing was Google's intervention: a codec with quality competitive with H.264 (Google and On2 claimed) and a patent grant that eliminated licensing risk. YouTube immediately announced it would begin encoding videos in VP8/WebM alongside H.264.

## Afterwards

MPEG-LA assembled a VP8 patent pool and announced it was investigating whether VP8 infringed patents held by its members. This created uncertainty about the royalty-free claim and slowed VP8 adoption in hardware decoders and mobile browsers. In March 2013, Google and MPEG-LA reached an agreement: MPEG-LA licensed its VP8 patent claims to Google royalty-free, which effectively cleared the VP8 patent cloud. VP9, released in 2013, improved compression efficiency by about 50% compared with VP8 at equivalent quality, and by 2015 it was a major codec on YouTube, used for much of its web delivery alongside H.264. AV1 was developed in 2015–2018 by the Alliance for Open Media, a consortium including Google, Mozilla, Microsoft, Apple, Intel, ARM, Amazon, and Netflix. It drew heavily on VP9's design and in 2018 delivered about 30% better compression than VP9 at equivalent quality, becoming the successor royalty-free video codec for streaming services and browsers.

**Sources:** [About WebM (The WebM Project)](https://www.webmproject.org/about/), [Google and MPEG LA sign licensing agreement covering VP8 (TechCrunch)](https://techcrunch.com/2013/03/07/google-and-mpeg-la-sign-licensing-agreement-covering-googles-vp8-video-codec-clearing-the-way-for-wider-adoption)
