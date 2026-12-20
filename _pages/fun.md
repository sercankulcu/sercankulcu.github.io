---
layout: archive
title: "Fun"
og_image: https://sercankulcu.github.io/images/og/fun.jpg
seo_title: "Fun: Films, Games and Music · Sercan Külcü"
description: "Writing about films, games, music, entertainment and other things I enjoy, listed newest first with the date and reading time of each piece."
permalink: /fun/
author_profile: true
feed_url: /feed/fun.xml
---

Films, games, music, entertainment, and other things I enjoy.

<p class="collection-feed"><a href="/feed/fun.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>


{% assign entries = site.fun | sort: "date" | reverse %}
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
