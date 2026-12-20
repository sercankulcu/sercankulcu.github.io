---
layout: archive
title: "Poems"
og_image: https://sercankulcu.github.io/images/og/poems.jpg
seo_title: "Poems I Return To · Sercan Külcü"
description: "Turkish poems I keep coming back to, by Nazım Hikmet, Attila İlhan, Orhan Veli, Can Yücel and others, each with its poet and opening lines."
permalink: /poems/
author_profile: true
---

{{ site.poems.size }} Turkish poems I like, remember and return to. Most are short enough to read in a minute. The poems are in Turkish; each page gives the poet and the full text.

{% assign entries = site.poems | sort: "order" %}
{% for post in entries %}
  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title" lang="tr">{{ post.title }}</a>{% if post.poet %}<span class="collection-credit"> · {{ post.poet }}</span>{% endif %}
  </div>
{% endfor %}
