---
title: 'Finite Rules and Infinite Sentences'
date: 2025-11-10
description: "Humboldt's infinite use of finite means is explained through phrase rules, recursion, center embedding, the wug test, Turkish suffixes and compositionality."
permalink: /nature/152-finite-rules-and-infinite-sentences/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 152
tags:
   - grammar
   - generativity
   - recursion
   - language
   - syntax
---

No one has heard every possible sentence, yet we understand new ones all the time. "The blue astronaut borrowed a violin from a robot on Mars" is almost certainly new to you, and still its meaning is clear at once. This is one of the defining properties of language: **finite resources can generate unbounded expression.** In a work published in 1836, a year after his death, the German scholar Wilhelm von Humboldt described language as making "infinite use of finite means", a phrase Noam Chomsky later made famous. This essay looks at how that works.

## From Combinations to Rules

Every speaker knows a finite number of words; no brain stores infinitely many. But words can be recombined, and the numbers grow very fast. Suppose a tiny language had only 1,000 words, and every five-word sequence were allowed. There would be

$$
1000^5 = 10^{15}
$$

possible sequences, a million billion, from five-word strings alone. Real languages have far larger vocabularies and much longer sentences, so the space of possibilities is far beyond any practical listing.

Most of those sequences, however, are not sentences. "Robot the a violin blue borrowed" uses familiar words in an order English does not allow. Generativity is not just combination; it is combination under constraints. A grammar does not list the valid sentences. It provides rules that build structures. The simplest kind of rule says what a category can consist of. The rule

$$
S \rightarrow NP\ VP
$$

says that a sentence consists of a noun phrase followed by a verb phrase. Add two more,

$$
NP \rightarrow Det\ N
$$

$$
VP \rightarrow V\ NP
$$

and a small lexicon of determiners, nouns and verbs, and the grammar produces "The cat sees the dog", "The child likes the book" and "The robot carries the box." Three rules already give every combination of the lexicon's words that fits the pattern, and nothing else.

## Recursion Removes the Ceiling

The step from large to unbounded comes from recursion: rules in which a category appears inside its own expansion. Add

$$
NP \rightarrow NP\ PP
$$

so that a noun phrase can contain a noun phrase plus a prepositional phrase. Now "the book on the table" can grow into "the book on the table near the window", and then "the book on the table near the window in the hall", with no fixed end. A rule for relative clauses,

$$
NP \rightarrow NP\ RelClause
$$

does the same in another direction: "the scientist who wrote the paper", then "the scientist who wrote the paper that described the experiment", and so on. Structures sit inside structures of the same kind.

Repetition alone is not the point. A system that writes "A A A A..." can also produce arbitrarily long strings, but it says nothing new with each step. A finite-state machine can loop forever too, yet it cannot keep track of dependencies nested to an unlimited depth, such as matching each subject with its own verb however many clauses are embedded. That limitation, which Chomsky pointed out in the 1950s, is one reason linguists turned to hierarchical grammars, and it led to the classification of grammars by power that later essays in this part discuss in more detail. What matters here is that human language combines unboundedness with real structural and semantic variety.

No one ever produces an infinite sentence. The claim is that the rules contain no built-in maximum depth. This is **potential infinity**: the process could go on if memory, attention, breath and time allowed. Linguists distinguish this underlying knowledge, called competence, from actual use, called performance. Center embedding shows the gap clearly. "The dog the cat chased barked" is hard but manageable. "The dog the cat the boy saw chased barked" follows the same rule one level deeper, and most readers have to work it out on paper: the boy saw the cat, the cat chased the dog, the dog barked. The grammar permits the structure; working memory struggles with it.

This also explains how a finite brain can hold an unbounded system. It does not need to store every possible depth of embedding, only a rule such as "a clause can contain another clause." Recursive representation is a form of compression. It packs an open-ended space of possibilities into a small amount of knowledge.

## Productivity Inside Words

Generativity is not limited to sentences. Linguists call the ability of a rule to apply to new cases **productivity**. In 1958 the psycholinguist Jean Berko Gleason showed young children a drawing of an invented bird-like creature and said, "This is a wug. Now there is another one. There are two of them. There are two..." Most children of four and five answered "wugs", although they could never have heard the word. They had learned the plural rule, not just a list of plurals. Prefixes work the same way: if a new adjective enters English, speakers immediately understand its form with *un-*.

Compounding can even be recursive. English allows *coffee cup*, then *coffee cup holder*, then *coffee cup holder design*. Turkish, an agglutinative language, shows morphological productivity in an extreme form, since suffixes can be stacked to build long words that express what English needs a whole clause for, as in *evlerimizdekiler*, "the ones in our houses." Speakers understand such forms because they know the rules for each suffix, not because they have memorized the whole word.

Words also guide which structures are possible. "She slept" is complete, but "She gave" feels unfinished, because *give* expects a recipient and a thing given. The lexicon stores this information along with a word's meaning and pronunciation, so generativity is shaped both by general rules and by the properties of individual words.

## Meaning Follows Structure

We understand new sentences because meanings combine. If you know *blue*, *robot* and *borrow*, and you know how the grammar puts words together, you can interpret combinations you have never met. This is **compositionality**: syntax supplies the recipe for building the meaning of the whole from the meanings of the parts. Nested syntax often produces nested meaning, as in "I know [that she believes [that he left]]", where one proposition sits inside another. That is how language lets us represent thoughts about thoughts.

Programming languages work on the same principle, and not by accident, since formal language theory grew partly out of attempts to describe linguistic structure. A grammar a few pages long defines infinitely many possible programs, and a parser checks whether a given piece of source code belongs to that language. The distinction between a possible sequence of symbols and a well-formed expression is the same in both cases. A word of caution is needed about the term **generative grammar**. "Generate" here means that the grammar specifies which structures belong to the language. It does not claim that speakers consciously run explicit rules in their heads.

How children come to know such rules from limited and imperfect input is a separate and much-debated question, sometimes called the poverty-of-the-stimulus problem, and it gets its own essay later in this part. Whatever the answer, the creativity involved is ordinary, not a rare gift. Everyday conversation is full of sentences that have never been said before, and speakers produce them without effort, inside limits set by grammar, then by meaning, then by context. The same finite-to-open-ended pattern appeared earlier in this series in fractals, recursive definitions and formal mathematics, and it scales up from sentences to stories, laws, theories and poems. What remains to be asked is what grammar itself is: a list of rules, a system in the mind, a statistical pattern, or a hierarchy of structures.
