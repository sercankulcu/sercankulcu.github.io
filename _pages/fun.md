---
layout: archive
title: "Fun"
og_image: https://sercankulcu.github.io/images/og/fun.jpg
seo_title: "Fun: Films, Songs and Games · Sercan Külcü"
description: "Short pieces on films, songs and games: what a story, a melody or a game made me think about, grouped by kind with a one-line summary of each."
permalink: /fun/
author_profile: true
feed_url: /feed/fun.xml
---

{% assign films = site.fun | where: "kind", "film" | sort: "date" | reverse %}
{% assign songs = site.fun | where: "kind", "song" | sort: "date" | reverse %}
{% assign games = site.fun | where: "kind", "game" | sort: "date" | reverse %}

{{ site.fun.size }} short pieces on {{ films.size }} films, {{ songs.size }} songs and {{ games.size }} games: what a story, a melody or a game made me think about. Each one takes two to six minutes to read. The groups below are listed newest first.

<p class="collection-feed"><a href="/feed/fun.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>

<nav class="collection-years" aria-label="Groups"><a href="#films">Films</a> · <a href="#songs">Songs</a> · <a href="#games">Games</a></nav>

{% assign groups = "films|Films,songs|Songs,games|Games" | split: "," %}
{% for g in groups %}
{% assign parts = g | split: "|" %}
{% if parts[0] == "films" %}{% assign items = films %}{% elsif parts[0] == "songs" %}{% assign items = songs %}{% else %}{% assign items = games %}{% endif %}
<h2 class="collection-year" id="{{ parts[0] }}">{{ parts[1] }} <span class="collection-year__count">{{ items.size }}</span></h2>
{% for post in items %}
{% comment %} same rule as _includes/read-time.html on the page itself {% endcomment %}
{% assign words = post.content | strip_html | number_of_words %}
{% if words < 360 %}{% assign reading_time = 1 %}{% else %}{% assign reading_time = words | divided_by: site.words_per_minute %}{% endif %}
  <div class="collection-entry">
    <a href="{{ post.url | relative_url }}" class="collection-title">{{ post.title }}</a>{% if post.credit %}<span class="collection-credit"> · {{ post.credit }}</span>{% endif %}
    {% if post.description %}<p class="collection-desc">{{ post.description }}</p>{% endif %}
    <div class="collection-meta">
      <time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %-d, %Y" }}</time> · {{ reading_time }} min read
    </div>
  </div>
{% endfor %}
{% endfor %}
