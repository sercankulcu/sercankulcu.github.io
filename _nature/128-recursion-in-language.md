---
title: 'Recursion in Language'
date: 2025-10-17
description: "Clauses within clauses, phrase-structure trees and centre embedding show how a finite grammar allows unlimited sentences, with Everett's Pirahã claim left open."
permalink: /nature/128-recursion-in-language/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 128
tags:
   - recursion
   - language
   - grammar
   - syntax
   - generativity
---

You understand sentences you have never heard before, and you do it so easily that the fact hardly seems worth noticing. It should be. Nobody memorises every possible sentence of their language, because there are far too many. Instead, speakers seem to use a finite stock of words and a finite set of grammatical principles to produce and understand an open-ended range of expressions. The nineteenth-century linguist Wilhelm von Humboldt described language as making "infinite use of finite means", and Noam Chomsky later took the phrase as a summary of what a theory of grammar must explain. Recursion is one of the main mechanisms that make this possible.

The infinity here is an idealisation. Real speakers have limited memory and limited time. The claim is only that the grammar sets no fixed upper limit on the length or depth of a sentence, which is the potential infinity met in earlier essays.

## Clauses Inside Clauses

Start with a plain sentence: "The scientist arrived." Now add a relative clause: "The scientist who wrote the paper arrived." Add another inside that one: "The scientist who wrote the paper that described the experiment arrived." Nothing in English grammar says where this must stop. A clause contains another clause of the same type, and that is recursive embedding.

The same thing happens with possession: "Maria's book", "Maria's brother's book", "Maria's brother's friend's book." It happens with verbs of thinking and saying, each of which can introduce a whole new proposition: "I think that she knows that they believe that the result is correct." In each case one grammatical pattern is applied to its own output.

Linguists represent this with phrase structure. A sentence is analysed into phrases, and phrases into smaller phrases, so the structure of a sentence is a tree rather than a simple row of words. A basic rule says that a sentence consists of a noun phrase and a verb phrase:

$$
S \rightarrow NP\ VP
$$

Recursion enters when a category can contain itself. A rule such as

$$
NP \rightarrow NP\ PP
$$

says that a noun phrase can consist of another noun phrase plus a prepositional phrase, as in "the house on the hill by the lake". Apply it again and again, and the nesting deepens. The grammar stays finite; the structures it allows do not.

That a sentence is a tree, not just a string, is easy to show. "Old men and women" can mean old men plus women of any age, or old men plus old women. The words and their order are identical in both readings. What differs is the grouping: whether "old" attaches to "men" alone or to "men and women" together. "I saw the man with the telescope" works the same way. Either I used the telescope, or the man was carrying it. Each reading has a different tree, and the tree carries the meaning.

It is worth adding that recursion is not repetition. "Very, very, very tired" repeats a word without any embedding, while a sentence can be deeply nested without repeating a single word. What matters is that a structure contains a structure of its own kind.

## Possible but Unusable

Some recursive sentences are perfectly grammatical and almost impossible to understand. The classic example is

"The rat the cat the dog chased bit escaped."

It means that the dog chased the cat, the cat bit the rat, and the rat escaped. Each subject must be held in memory until its verb finally arrives, and with three open dependencies at once most listeners lose track. This kind of **centre embedding** has been discussed since George Miller and Chomsky's work in the early 1960s, and it shows a gap between what grammar allows and what minds can comfortably process.

Chomsky described this gap with a pair of terms. **Competence** is a speaker's knowledge of the structure of their language. **Performance** is actual use, limited by memory, attention, time and, in speech, breath. The grammar may have no fixed maximum depth, while performance runs out after two or three levels. Writing pushes the limit a little further, because readers can go back, use punctuation and take their time; spoken language tends to prefer shorter dependencies. Programming languages, read by machines with far more working memory, can nest expressions much more deeply. Parentheses make the hierarchy explicit, as in

$$
((a+b)\times(c-d)),
$$

where the meaning depends entirely on the grouping. Natural languages mark the same kind of structure with less visible tools: word order, word endings and intonation.

## How Central Is Recursion?

In 2002 Marc Hauser, Noam Chomsky and Tecumseh Fitch argued in the journal *Science* that recursion might be the core property that makes human language unique. The claim soon met a challenge. In 2005 the linguist Daniel Everett, who had spent years with the Pirahã people of the Brazilian Amazon, reported that their language appears to lack clause embedding altogether. His analysis was disputed by other linguists, who reinterpreted his data, and the debate has not been settled. The safest summary is that hierarchical embedding is widespread and powerful in human languages, while its exact universality and role remain open questions.

A related question is whether recursive language reflects recursive thought. A person might think in nested structures that language then expresses, or language might provide the means for building nested thoughts in the first place. Both directions are plausible, and the relationship is still being studied.

## Structure and Meaning

Recursion would matter less if it only organised symbols. Its importance comes from the link to meaning. A central principle of semantics, often credited to Gottlob Frege, is **compositionality**: the meaning of a complex expression depends on the meanings of its parts and the way they are combined. "The dog runs" becomes "The dog that chased the cat runs", and then "The dog that chased the cat that escaped yesterday runs." Each embedded clause adds a piece of meaning in a predictable place. Recursive syntax allows recursive interpretation, so a small set of concepts can be combined into propositions of any complexity.

Syntax is still not meaning. A grammar can produce a perfectly formed sentence whose meaning is bizarre, and later essays will keep these levels apart. Recursion can also climb above the sentence. Stories can contain stories: in *One Thousand and One Nights*, Scheherazade tells tales in which characters tell further tales, and in *Hamlet* the actors perform a play inside the play. Frame tales, dreams within dreams and metafiction all use narrative nesting as an artistic device.

Recursion is powerful, but it should not become a single key to human language. Language also depends on meaning in context, on social interaction, on learning, and on the physical medium of sound or gesture. What recursion explains is narrower and still remarkable: how a speaker with a finite memory and a finite grammar can say something no one has ever said, and how a listener can understand it at once.
