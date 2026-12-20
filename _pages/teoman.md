---
layout: archive
title: "Teoman"
og_image: https://sercankulcu.github.io/images/og/teoman.jpg
seo_title: "Teoman Archive: Interviews and Profiles"
description: "Interviews and profiles of the Turkish musician Teoman from 1996 to today, retold in English from the Turkish originals and grouped by decade."
permalink: /teoman/
author_profile: true
feed_url: /feed/teoman.xml
---

{{ site.teoman.size }} interviews and profiles of the Turkish musician Teoman, from a newspaper piece published just before his first album to recent video and podcast conversations. Each one is an English retelling of a Turkish original: quotations are translated and condensed, and the original headline is kept as the title. They are grouped by decade, newest first.

<p class="collection-feed"><a href="/feed/teoman.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>

<nav class="collection-years" aria-label="Decades"><a href="#2020s">2020s</a> · <a href="#2010s">2010s</a> · <a href="#2000s">2000s</a> · <a href="#1990s">1990s</a></nav>

{% assign entries = site.teoman | sort: "date" | reverse %}
{% assign decades = "2020,2010,2000,1990" | split: "," %}
{% for d in decades %}
{% assign items = "" | split: "" %}
{% for post in entries %}{% assign y = post.date | date: "%Y" %}{% assign dy = y | slice: 0, 3 | append: "0" %}{% if dy == d %}{% assign items = items | push: post %}{% endif %}{% endfor %}
<h2 class="collection-year" id="{{ d }}s">{{ d }}s <span class="collection-year__count">{{ items.size }}</span></h2>
{% for post in items %}
{% comment %} same rule as _includes/read-time.html on the page itself {% endcomment %}
{% assign words = post.content | strip_html | number_of_words %}
{% if words < 360 %}{% assign reading_time = 1 %}{% else %}{% assign reading_time = words | divided_by: site.words_per_minute %}{% endif %}
  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title" lang="tr">{{ post.title }}</a>{% if post.title_en %}<span class="collection-credit" lang="en"> · “{{ post.title_en }}”</span>{% endif %}
    {% if post.description %}<p class="collection-desc">{{ post.description }}</p>{% endif %}
    <div class="collection-meta">
      {% if post.publication %}{{ post.publication }} · {% endif %}{% if post.type %}{{ post.type | capitalize }} · {% endif %}<time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %-d, %Y" }}</time> · {{ reading_time }} min read
    </div>
  </div>
{% endfor %}
{% endfor %}
