---
layout: archive
title: "Sitemap"
sitemap: false
noindex: true
permalink: /sitemap/
author_profile: true
---

{% include base_path %}

<style>
.sitemap-list { columns: 2 260px; column-gap: 2rem; margin: .4rem 0 1.4rem; padding-left: 1.1rem; }
.sitemap-list li { break-inside: avoid; margin: 0 0 .25rem; }
.sitemap-count { color: var(--global-text-color-light); font-size: .85em; }
.sitemap-note { color: var(--global-text-color-light); font-size: .9em; }
</style>

<p class="sitemap-note">Every section of the site with links to its pages. Search engines use the <a href="{{ base_path }}/sitemap.xml">XML sitemap</a> instead.</p>

## Main pages

<ul class="sitemap-list">
  <li><a href="{{ base_path }}/">About</a></li>
  <li><a href="{{ base_path }}/teaching/">Teaching</a></li>
  <li><a href="{{ base_path }}/publications/">Publications</a></li>
  <li><a href="{{ base_path }}/posts/">Blog</a> <span class="sitemap-count">({{ site.posts | size }} posts)</span></li>
  <li><a href="{{ base_path }}/apps/">Apps</a> · <a href="{{ base_path }}/apps/tr/">Araçlar</a></li>
  <li><a href="{{ base_path }}/games/">Games</a> · <a href="{{ base_path }}/game/tr/">Oyunlar</a></li>
  <li><a href="{{ base_path }}/art/">Art</a> · <a href="{{ base_path }}/art/webgl/">WebGL studies</a></li>
  <li><a href="{{ base_path }}/search/">Search</a></li>
  <li><a href="{{ base_path }}/terms/">Terms and Privacy Policy</a></li>
</ul>

## Feeds

<p class="sitemap-note">Atom feeds with the ten newest pieces of each collection.</p>

<ul class="sitemap-list">
  <li><a href="{{ base_path }}/feed.xml">Blog</a></li>
  <li><a href="{{ base_path }}/feed/thoughts.xml">Thoughts</a></li>
  <li><a href="{{ base_path }}/feed/fun.xml">Fun</a></li>
  <li><a href="{{ base_path }}/feed/memory.xml">Memory</a></li>
  <li><a href="{{ base_path }}/feed/humanity.xml">Humanity</a></li>
  <li><a href="{{ base_path }}/feed/nature.xml">Nature</a></li>
  <li><a href="{{ base_path }}/feed/pencils.xml">Pencils</a></li>
  <li><a href="{{ base_path }}/feed/teoman.xml">Teoman</a></li>
  <li><a href="{{ base_path }}/feed/nejat-isler.xml">Nejat İşler</a></li>
</ul>

{% assign pages_sorted = site.pages | where_exp: "p", "p.redirect == nil" | where_exp: "p", "p.title != nil" | sort: "title" %}

## Courses

{% assign courses = site.teaching | sort: "title" %}
<ul class="sitemap-list">
{% for c in courses %}  <li><a href="{{ base_path }}{{ c.url }}">{{ c.title }}</a></li>
{% endfor %}</ul>

## Books

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/books/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endif %}{% endfor %}</ul>

## Publications

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/publications/' %}{% unless p.url == '/publications/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Blog by year

{% assign years = site.posts | group_by_exp: "p", "p.date | date: '%Y'" %}
<ul class="sitemap-list">
{% for y in years %}  <li><a href="{{ base_path }}/year-archive/#{{ y.name }}">{{ y.name }}</a> <span class="sitemap-count">({{ y.size }})</span></li>
{% endfor %}</ul>

## Writing

<ul class="sitemap-list">
  <li><a href="{{ base_path }}/thoughts/">Thoughts</a> <span class="sitemap-count">({{ site.thoughts | size }})</span></li>
  <li><a href="{{ base_path }}/fun/">Fun</a> <span class="sitemap-count">({{ site.fun | size }})</span></li>
  <li><a href="{{ base_path }}/poems/">Poems</a> <span class="sitemap-count">({{ site.poems | size }})</span></li>
  <li><a href="{{ base_path }}/memory/">Memory</a> <span class="sitemap-count">({{ site.memory | size }})</span></li>
  <li><a href="{{ base_path }}/humanity/">Humanity</a> <span class="sitemap-count">({{ site.humanity | size }})</span></li>
  <li><a href="{{ base_path }}/nature/">Nature</a> <span class="sitemap-count">({{ site.nature | size }})</span></li>
  <li><a href="{{ base_path }}/pencils/">Pencils</a> <span class="sitemap-count">({{ site.pencils | size }})</span></li>
  <li><a href="{{ base_path }}/teoman/">Teoman</a> <span class="sitemap-count">({{ site.teoman | size }})</span></li>
  <li><a href="{{ base_path }}/nejat-isler/">Nejat İşler</a> <span class="sitemap-count">({{ site['nejat-isler'] | size }})</span></li>
  <li><a href="{{ base_path }}/ataturk/">Atatürk</a></li>
  <li><a href="{{ base_path }}/sevdigime-bir-mektup/">Sevdiğime Bir Mektup</a></li>
</ul>


## Apps

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/apps/' %}{% unless p.url contains '/apps/tr/' or p.url == '/apps/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Araçlar (Türkçe)

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/apps/tr/' %}{% unless p.url == '/apps/tr/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Games

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/game/' %}{% unless p.url contains '/game/tr/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Oyunlar (Türkçe)

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/game/tr/' %}{% unless p.url == '/game/tr/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Art: pixel scenes

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/art/' %}{% unless p.url contains '/art/webgl/' or p.url == '/art/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>

## Art: WebGL studies

<ul class="sitemap-list">
{% for p in pages_sorted %}{% if p.url contains '/art/webgl/' %}{% unless p.url == '/art/webgl/' %}  <li><a href="{{ base_path }}{{ p.url }}">{{ p.title }}</a></li>
{% endunless %}{% endif %}{% endfor %}</ul>
