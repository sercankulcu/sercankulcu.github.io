---
title: 'About Semantic Web Technologies'
excerpt: "RDF, SPARQL and OWL explained with examples, where Semantic Web ideas succeeded in DBpedia and Schema.org, and why the original vision fell short."
date: 2017-01-07
permalink: /posts/2017/01/about-semantic-web-technologies/
tags:
  - career
  - software
---

In 2001 Tim Berners-Lee, James Hendler and Ora Lassila described the Semantic Web in Scientific American. Their idea was an extension of the existing web in which data would carry explicit meaning, so that software agents could combine facts from different sites and do tasks that today need a person to read several pages and connect them.

Fifteen years later, that web has not arrived. Some of its technologies, however, are now used every day in narrower settings. I have been reading about this again while preparing material on data models, and the gap between the plan and the result is more interesting to me than either the original hype or the usual dismissal.

## The core technology stack

**RDF (Resource Description Framework)** is the data model. Every statement is a triple of subject, predicate and object. The subject and the predicate are normally URIs; the object is either a URI or a literal value such as a number or a string. In DBpedia, the fact that Ankara is the capital of Turkey looks like this:

```
<http://dbpedia.org/resource/Turkey>
  <http://dbpedia.org/ontology/capital>
  <http://dbpedia.org/resource/Ankara> .
```

A row in a relational table only makes sense together with the table's schema. A triple is more self-contained: the predicate is itself a URI, and in principle you can look it up to find out what it means.

**SPARQL** is the query language for RDF. The query below, which can be run against the public DBpedia endpoint, asks for countries, their capitals and the population of each capital:

```sparql
PREFIX dbo: <http://dbpedia.org/ontology/>

SELECT ?country ?capital ?population WHERE {
  ?country a dbo:Country ;
           dbo:capital ?capital .
  ?capital dbo:populationTotal ?population .
}
ORDER BY DESC(?population)
LIMIT 20
```

The query is a pattern over a graph. The variable `?capital` joins two triples, much as a foreign key joins two tables in SQL. Running it also shows a weakness: `dbo:Country` includes historical states, so the results contain entries a geography teacher would not call countries today. The data is only as clean as the Wikipedia infoboxes it came from.

**OWL (Web Ontology Language)** adds logic on top of RDF. With OWL you can declare class hierarchies, say that a property is transitive, or say that two classes have no members in common. A reasoner can then derive new facts: if a part of a machine is part of an engine, and the engine is part of a car, a transitive "part of" property lets software conclude that the part belongs to the car.

## Where it has worked

**DBpedia** extracts structured data from Wikipedia infoboxes and publishes it as RDF. The 2016-04 release, published last October, describes about 6 million entities in the English edition, and the whole release across all languages contains about 9.5 billion triples. It sits at the centre of the Linked Open Data cloud, and many research systems for question answering and entity linking use it as their background knowledge.

**Schema.org** is the most visible success, although it works differently from the 2001 vision. Google, Microsoft (Bing) and Yahoo launched it in June 2011 as a shared vocabulary for marking up web pages; Yandex joined in November of the same year. A page can describe itself in RDFa, Microdata or JSON-LD:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Giresun University",
  "url": "https://www.giresun.edu.tr"
}
</script>
```

Search engines use this markup for rich results such as event dates, product prices, star ratings and recipe cards. Publishers add it because it can bring more clicks, not because they care about machine reasoning. That direct benefit is the reason it spread.

**Knowledge graphs** are the third success. Google's Knowledge Graph, introduced in 2012, drew heavily on Freebase, the community database Google acquired with Metaweb in 2010, together with Wikipedia. Google closed Freebase last year and offered its data to Wikidata, which is now the main open, editable knowledge base of this kind. The internal graphs at Google and Microsoft are not public RDF, but the idea of entities connected by typed relations comes straight from this tradition.

## Why the broader vision struggled

The original plan expected every publisher to describe their content with careful ontologies. Writing that markup costs time, and most of the benefit goes to whoever aggregates the data, not to the publisher. Schema.org worked because it reversed this: the search engines defined one vocabulary and offered something visible in return.

Vocabulary overlap was the second problem. The author of a document can be written with Dublin Core, FOAF, Schema.org or a home-made property. Mapping these to each other is manual work, and it gets more expensive as the number of sources grows, which is exactly where the Semantic Web was supposed to help.

The third problem was usability. RDF/XML was hard to read and the tools felt academic to ordinary web developers. JSON-LD, a W3C Recommendation since 2014, lowers that barrier by putting linked data inside plain JSON. Google now recommends it for Schema.org markup, and it is the first format many developers meet.

## My view

I think the Semantic Web failed as a single grand design and succeeded as a set of parts. RDF and SPARQL are worth learning because they make you think about data as a graph of identified things rather than as tables, and that way of thinking shows up in knowledge graphs, linked data in libraries and the life sciences, and search engine markup. What I would not expect is the old picture of agents that read the whole web and reason over it. Wherever structure has spread, a clear and immediate reward came first, and the technology followed.

The web does not have the universal layer of meaning that Berners-Lee described. It does have islands of explicit structure, and those islands have already changed what search engines can show.

**Sources:** [DBpedia version 2016-04 (DBpedia)](https://web.archive.org/web/20250913145714/https://downloads.dbpedia.org/wiki-archive/dbpedia-version-2016-04.html), [Yandex now supports schema.org markup (schema.org blog)](https://blog.schema.org/2011/11/04/yandex-now-supports-schema-org-markup/)
