---
title: Facebook Introduces Graph Search
excerpt: "Facebook Graph Search in 2013: natural-language queries over the social graph, the permission-filtering challenge, privacy risks and why it was wound down."
date: 2013-01-15
permalink: /posts/2013/01/facebook-introduces-graph-search/
tags:
  - technology
  - computing-history
  - history
---

Facebook's press event today at its Menlo Park headquarters was not about a phone, as many had guessed. Mark Zuckerberg announced Graph Search, a new way to search Facebook itself. He called it the third pillar of Facebook, next to News Feed and Timeline. It starts as a limited beta in US English, with a waiting list, and he was open about how early it is.

## Searching the graph, not the web

Ordinary web search looks for pages that contain your words. Graph Search does something else. Facebook stores its data as a graph: people, pages, photos, places and events are nodes, and the links between them are typed edges such as "likes", "lives in", "works at", "was tagged in" and "is friends with". Zuckerberg said the graph now holds about a billion people, 240 billion photos and around a trillion connections.

A query is typed in something close to plain English, for example "photos of my friends taken in Paris" or "friends of friends who work at Google and went to Harvard". The system turns the phrase into a walk over the graph: start from me, follow the friend edges, keep the people with a certain employer, and so on. The first version covers people, photos, places and interests. Posts and status updates are not included yet. When a query has no useful answer inside Facebook, results come from Bing.

The project is led by Lars Rasmussen and Tom Stocky. Rasmussen co-founded the company that became Google Maps and later led Google Wave, before joining Facebook in 2010.

## The hard part is permissions

The difficult engineering is not the language parsing but privacy. Every object on Facebook has its own audience. A photo shared with friends only must stay invisible to strangers, and tagging somebody in it can widen the audience to that person's friends. So every result has to be checked against these rules before it is shown, and the same query gives different results for different people. Doing that across huge numbers of candidates, in the fraction of a second a search box allows, needs indexes and pipelines that are separate from the ones behind News Feed.

Facebook's answer to privacy worries is that Graph Search only shows what people could already see. That is true, but it misses a point. A like from 2009 on an embarrassing page was always visible in theory; in practice nobody would scroll back to find it. When the same like can be found by a single query, together with thousands of others, the effect on privacy changes even if the settings do not.

## What I think

The idea is strong. Facebook has data that Google cannot reach, and questions like "which dentist do my friends in this city use?" are hard to answer anywhere else. Recruiters, marketers and journalists will find it very useful, and so will people with worse aims. I expect many users to discover their old likes in the coming months and start cleaning up their profiles.

## Afterwards

Critics soon showed that the feature made information that had been findable only in theory easy to find in practice, including old likes that could reveal people as gay in places where that was dangerous. In June 2019 Facebook paused large parts of Graph Search, saying that most people search with keywords and that it wanted to focus on improving keyword search. By then Facebook use had moved to mobile phones, where long structured queries were awkward to type. Online investigators and journalists who had relied on the tool were the most affected.

**Sources:** [Introducing Graph Search Beta (Facebook Newsroom)](https://about.fb.com/news/2013/01/introducing-graph-search-beta/), [Facebook announces its third pillar: Graph Search (TechCrunch)](https://techcrunch.com/2013/01/15/facebook-announces-its-third-pillar-graph-search/), [Facebook: Our 1 billion users have uploaded 240 billion photos, made 1 trillion connections (The Next Web)](https://thenextweb.com/news/facebook-our-1-billion-users-have-uploaded-240-billion-photos-made-1-trillion-connections), [Changes to Facebook Graph Search leave online investigators in a lurch (TechCrunch)](https://techcrunch.com/2019/06/10/changes-to-facebook-graph-search-leaves-online-investigators-in-a-lurch/)
