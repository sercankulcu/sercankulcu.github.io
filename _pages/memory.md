---
layout: archive
title: "Memory"
og_image: https://sercankulcu.github.io/images/og/memory.jpg
seo_title: "Memory: Personal Stories · Sercan Külcü"
description: "Short personal stories grouped by period of life, from childhood and university to military service, work and academia, each with a one-line summary."
permalink: /memory/
author_profile: true
feed_url: /feed/memory.xml
---

{% assign total = site.memory.size %}
{{ total }} short stories from different periods of my life: childhood, university, military service, work abroad and at home, and the years in academia. Most take a minute to read. They are grouped by period first, then by theme for the ones that belong to no single period; each group is listed newest first.

<p class="collection-feed"><a href="/feed/memory.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>

<nav class="collection-years" aria-label="Groups"><a href="#childhood">Childhood and School</a> · <a href="#university">University Years</a> · <a href="#nights">Ankara Nights</a> · <a href="#military">Military Service</a> · <a href="#work">Working Life</a> · <a href="#abroad">Montreal</a> · <a href="#family">Family and Home</a> · <a href="#academia">Academia</a> · <a href="#love">Love and Friendship</a> · <a href="#cars">Cars and Roads</a> · <a href="#screens">Screens and the Internet</a> · <a href="#everyday">Everyday Life</a></nav>

{% assign groups = "childhood|Childhood and School,university|University Years,nights|Ankara Nights,military|Military Service,work|Working Life,abroad|Montreal,family|Family and Home,academia|Academia,love|Love and Friendship,cars|Cars and Roads,screens|Screens and the Internet,everyday|Everyday Life" | split: "," %}
{% for g in groups %}
{% assign parts = g | split: "|" %}
{% assign items = site.memory | where: "period", parts[0] | sort: "date" | reverse %}
<h2 class="collection-year" id="{{ parts[0] }}">{{ parts[1] }} <span class="collection-year__count">{{ items.size }}</span></h2>
{% for post in items %}
{% comment %} same rule as _includes/read-time.html on the essay page itself {% endcomment %}
{% assign words = post.content | strip_html | number_of_words %}
{% if words < 360 %}{% assign reading_time = 1 %}{% else %}{% assign reading_time = words | divided_by: site.words_per_minute %}{% endif %}
  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title">{{ post.title }}</a>
    {% if post.description %}<p class="collection-desc">{{ post.description }}</p>{% endif %}
    <div class="collection-meta">
      <time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %-d, %Y" }}</time> · {{ reading_time }} min read
    </div>
  </div>
{% endfor %}
{% endfor %}
