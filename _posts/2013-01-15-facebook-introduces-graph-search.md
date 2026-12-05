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

Mark Zuckerberg announced Facebook Graph Search on January 15, 2013 at an event at Facebook's Menlo Park headquarters, releasing it in a limited US English beta. Graph Search was led by Tom Stocky and Lars Rasmussen — Rasmussen was the co-founder and original engineer of Google Maps (sold to Google 2004) and creator of Google Wave (launched 2009, discontinued 2010), who joined Facebook in 2010. The system accepted natural-language queries structured around Facebook's Open Graph data model: “Photos of my friends taken in Paris,” “Friends of friends who work at Google who went to Harvard,” “Restaurants in New York my friends have visited,” and “People who like The Dark Knight and Star Wars.” The queries were parsed into structured graph traversals over Facebook's social graph — nodes (people, pages, photos, places, events, groups) connected by typed edges (likes, tagged-in, lives-in, works-at, attended, friend-of) — rather than keyword-based text retrieval. Bing web search was integrated as a fallback when queries lacked sufficient social data to produce useful results.

The engineering challenge was enforcing Facebook's permission model across every possible query result. Each object in Facebook's graph had an access control list determining who could see it: a photo tagged “friends only” was invisible to anyone outside that friend circle, even if their friend appeared in it. Graph Search results had to be filtered through these ACLs before being returned — meaning the same query could return entirely different results for different users based on their individual permission scopes, and the filtering had to operate in real time against potentially millions of candidate results. Graph Search added a structured query layer on top requiring separate index structures and computation pipelines distinct from the News Feed ranking and notification systems.

## Afterwards

Privacy audits of Graph Search revealed that the feature made previously "findable in theory" information practically discoverable: users who had liked specific pages years earlier found those likes exposed through structured queries, including queries that could be used to identify LGBT individuals in regions where such identity was sensitive or illegal. Facebook paused parts of Graph Search in June 2019, saying that most people search with keywords and that it wanted to focus on improving keyword search. The decision reflected broader challenges: the Open Graph data model, which Mark Zuckerberg had announced at f8 in April 2010, had never been adopted widely enough by third-party websites to fulfill its full vision, and Facebook's own user behavior had shifted toward mobile (where Graph Search's complex query interface was difficult to use) and toward visual and video content (Stories, Reels). Graph Search's ambition of treating a social network as a structured database queryable with natural language prefigured similar structured data projects at other companies, and the privacy implications it surfaced influenced subsequent social network transparency and data minimization policies.

**Sources:** [Introducing Graph Search Beta (Facebook Newsroom)](https://about.fb.com/news/2013/01/introducing-graph-search-beta/), [Facebook announces its third pillar: Graph Search (TechCrunch)](https://techcrunch.com/2013/01/15/facebook-announces-its-third-pillar-graph-search/amp), [Changes to Facebook Graph Search leave online investigators in a lurch (TechCrunch)](https://techcrunch.com/2019/06/10/changes-to-facebook-graph-search-leaves-online-investigators-in-a-lurch/)
