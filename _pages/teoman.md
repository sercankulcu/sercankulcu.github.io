---

layout: archive
title: "Teoman"
og_image: https://sercankulcu.github.io/images/og/teoman.jpg
seo_title: "Teoman Archive: Interviews and Profiles"
description: "Interviews, conversations, profiles and archival press material about the Turkish musician Teoman, retold in English."
permalink: /teoman/
author_profile: true
feed_url: /feed/teoman.xml
---

Interviews, conversations, profiles, and archival material about Teoman.

<p class="collection-feed"><a href="/feed/teoman.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>


{% assign entries = site.teoman | sort: "date" | reverse %}
{% for post in entries %}
{% assign words = post.content | number_of_words %}
{% assign reading_time = words | divided_by: site.words_per_minute %}
{% if reading_time < 1 %}
{% assign reading_time = 1 %}
{% endif %}

  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title">{{ post.title }}</a>
    {% if post.title_en %}<div class="collection-meta" lang="en"><em>“{{ post.title_en }}”</em></div>{% endif %}
    <div class="collection-meta">
      {{ post.date | date: "%b %-d, %Y" }} · {{ reading_time }} min read
    </div>
  </div>
{% endfor %}
