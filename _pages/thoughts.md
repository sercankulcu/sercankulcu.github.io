---
layout: archive
title: "Thoughts"
og_image: https://sercankulcu.github.io/images/og/thoughts.jpg
seo_title: "Thoughts on Learning, Writing and Life · Sercan Külcü"
description: "Personal essays by Sercan Külcü on learning, writing, everyday life, technology, and the ideas that change how we see the world."
permalink: /thoughts/
author_profile: true
feed_url: /feed/thoughts.xml
---

{% assign entries = site.thoughts | sort: "date" | reverse %}
{% assign years = entries | group_by_exp: "p", "p.date | date: '%Y'" %}
{% assign first = entries | last %}
{% assign newest = entries | first %}

{{ entries.size }} personal essays, written between {{ first.date | date: "%Y" }} and {{ newest.date | date: "%Y" }}, on learning, memory, friendship, judgment, work and the small decisions of everyday life. Each one takes three to six minutes to read. The newest come first; the years below jump to each part of the list.

<p class="collection-feed"><a href="/feed/thoughts.xml" type="application/atom+xml"><i class="fa fa-fw fa-rss-square" aria-hidden="true"></i> Feed</a> of the ten newest pieces, for feed readers.</p>

<nav class="collection-years" aria-label="Years">
{% for y in years %}<a href="#y{{ y.name }}">{{ y.name }}</a>{% unless forloop.last %} · {% endunless %}{% endfor %}
</nav>

{% for y in years %}
<h2 class="collection-year" id="y{{ y.name }}">{{ y.name }} <span class="collection-year__count">{{ y.items.size }}</span></h2>
{% for post in y.items %}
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
