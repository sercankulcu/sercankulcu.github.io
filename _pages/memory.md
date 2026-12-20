---
layout: archive
title: "Memory"
og_image: https://sercankulcu.github.io/images/og/memory.jpg
seo_title: "Memory: Personal Stories · Sercan Külcü"
description: "Personal stories, memories and small moments from different periods of my life, listed newest first with the date and reading time of each."
permalink: /memory/
author_profile: true
feed_url: /feed/memory.xml
---

Personal stories, memories, and moments from different periods of my life.

<p class="collection-feed"><a href="/feed/memory.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>


{% assign entries = site.memory | sort: "date" | reverse %}
{% for post in entries %}
{% comment %} same rule as _includes/read-time.html on the essay page itself {% endcomment %}
{% assign words = post.content | strip_html | number_of_words %}
{% if words < 360 %}{% assign reading_time = 1 %}{% else %}{% assign reading_time = words | divided_by: site.words_per_minute %}{% endif %}

  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title">{{ post.title }}</a>
    <div class="collection-meta">
      {{ post.date | date: "%b %-d, %Y" }} · {{ reading_time }} min read
    </div>
  </div>
{% endfor %}

