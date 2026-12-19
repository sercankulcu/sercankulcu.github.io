---
layout: archive
title: "Poems"
og_image: https://sercankulcu.github.io/images/og/poems.jpg
seo_title: "Poems I Return To · Sercan Külcü"
description: "A small collection of Turkish poems I like and return to, by Nazım Hikmet, Attila İlhan, Orhan Veli, Can Yücel and others."
permalink: /poems/
author_profile: true
feed_url: /feed/poems.xml
---

Poems I like, remember, and return to.

<p class="collection-feed"><a href="/feed/poems.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>


{% assign entries = site.poems | sort: "order" %}
{% for post in entries %}
  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title">{{ post.title }}</a>
    {% if post.poet %}
    <div class="collection-meta">{{ post.poet }}</div>
    {% endif %}
  </div>
{% endfor %}
