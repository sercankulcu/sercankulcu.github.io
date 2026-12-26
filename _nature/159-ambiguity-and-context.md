---
title: 'Ambiguity and Context'
date: 2025-11-17
description: "Lexical, structural and scope ambiguity, Grice's implicatures, Winograd schemas and a costly missing comma show how context and inference manage ambiguity."
permalink: /nature/159-ambiguity-and-context/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 159
tags:
   - vagueness
   - context
   - semantics
   - pragmatics
   - language
---

Language works despite ambiguity, and that is remarkable. Words have several meanings, sentences can have several structures, pronouns can point to several people, and speakers regularly imply things they never say. Yet most conversations succeed, usually without anyone noticing that there was anything to resolve. The reason is that language is never interpreted alone. It is interpreted in context, by listeners who bring knowledge of the situation, the conversation and the world.

## Kinds of Ambiguity

The simplest kind is **lexical ambiguity**. "Bank" can mean a financial institution or the side of a river. In "She deposited money at the bank" and "She sat on the river bank" the rest of the sentence settles it. Sometimes the meanings are related rather than accidental: "head" can mean a body part, a leader or the top of something. This is **polysemy**, and it shows that word meanings form structured networks rather than simple one-to-one mappings.

**Structural ambiguity** arises when the same words can be grouped in different ways. In "I saw the man with the telescope," either I used the telescope or the man had it. The words are identical; the syntax tree differs. **Scope ambiguity** is a special case involving logical words. "Every student read a book" can mean that each student read some book, possibly different ones, or that there is one particular book that everyone read. The order in which the quantifiers are interpreted changes the meaning.

Reference adds more. In "Anna told Maria that she had won," grammar allows "she" to be either woman; only context and the history of the conversation decide. Speakers also leave out material they expect the listener to recover. "John ordered coffee, and Maria tea" is understood as "Maria ordered tea," although the verb appears only once. This kind of omission, called ellipsis, works only because listeners reconstruct structure.

Some words cannot be interpreted at all without the speech situation. **Indexicals** such as "I," "here," "now" and "this" carry a rule for finding their referent rather than a fixed referent. Their interpretation depends on a **deictic centre**, the speaker, place and time of the utterance. "Tomorrow" means a different day depending on when it is said. Language is partly anchored to the moment of speaking.

## What the Speaker Means

Even when every word and structure is clear, the purpose of an utterance may not be. "You left the door open" can be an observation, an accusation, a request to close it or a warning. Literal meaning underdetermines what the speaker is doing. The philosopher Paul Grice argued in his 1975 paper "Logic and Conversation" that listeners assume speakers are cooperating, saying enough, saying what is true and relevant, and saying it clearly, and that they work out unstated meanings, which he called **implicatures**, from that assumption. If someone asked whether a job candidate is good and the referee writes only that he has excellent handwriting, the reader infers something unflattering that was never stated.

Sarcasm and irony push this further. "Great job" can be praise or criticism, and listeners use tone, prior events and expectations to decide. Irony depends on a mismatch between what is said and the situation both parties know about. Without that shared background the ironic meaning disappears, which is why irony is hard for second-language learners and for machines.

All of this rests on **common ground**, the set of things participants mutually assume they know. Shared knowledge allows compressed communication. "Same place?" can be a complete and clear question between two friends and meaningless to anyone else. Interpretation also depends on the discourse so far: a pronoun refers back, a topic persists, and each new sentence is integrated into an evolving model of the conversation. In that sense language has memory.

## World Knowledge and the Winograd Problem

Consider "The trophy did not fit into the suitcase because it was too small." We understand that "it" is the suitcase, because we know how containers work. Change one word, "because it was too large," and "it" becomes the trophy. Nothing in the grammar marks the difference. Terry Winograd used a similar pair in 1972, about city councillors who refused demonstrators a permit because they "feared" or "advocated" violence. In 2011 Hector Levesque proposed the **Winograd Schema Challenge**, a set of such sentence pairs, as a test for artificial intelligence, designed so that grammar or simple word statistics alone would not be enough to pass it. For years computer programs performed little better than chance on it. Large language models trained on enormous amounts of text now solve most standard examples, which raises its own question about how much world knowledge is hidden in language.

Interpretation of this kind is naturally described as probabilistic. A listener considers several possible meanings, and context makes one far more likely than the others. In a Bayesian framing, the interpretation chosen depends on prior expectations, shaped by context, combined with the evidence of the words. Meaning emerges from constrained inference rather than from looking up a code.

Computers have moved in this direction too. A translation system cannot choose a word for "bank" until it has decided which bank is meant. Older systems represented each word with a single fixed vector. Contextual models such as ELMo and BERT, both introduced in 2018, give "bank" a different internal representation in a sentence about loans than in one about rivers, which greatly improved results on many language-understanding tasks.

## Ambiguity Is Not Simply a Defect

It is tempting to think a perfect language would eliminate ambiguity. Formal languages try to do exactly that by making structure explicit. But ambiguity is also what makes natural language efficient. One short word can serve many related contexts, and since human listeners resolve most cases without effort, the language saves a great deal of length. Natural language trades precision for flexibility because it can rely on intelligent interpreters.

Different domains manage this trade-off differently. Poetry uses ambiguity on purpose, letting a phrase carry several meanings at once; what engineering treats as error, art treats as a resource. Science reduces ambiguity with definitions, notation and units, but even scientific terms shift over time, and keeping them fixed takes active discipline. Law tries hardest of all and still fails. In 2017 a US appeals court ruled in favour of delivery drivers suing Oakhurst Dairy in Maine because a state overtime law listed exempt activities without a comma before the final "or distribution," leaving it unclear whether distribution itself was exempt. The dairy later settled for five million dollars. Some ambiguity is deliberate: politicians, diplomats and advertisers often keep meaning open to avoid commitment or to preserve room for manoeuvre.

Context does not solve everything. Context can itself be ambiguous, and people can disagree about intention, reference and implication even when they share a situation. Misunderstanding is often not noise in the signal but a mismatch between the interpretive models of speaker and listener. Time widens the gap: a sentence written today may be read differently in a century, after words have shifted and assumptions have changed, because texts outlive their contexts. Language, then, is not a code in which every string maps to exactly one meaning. Structure constrains the possibilities, context narrows them, and listeners infer the rest, so ambiguity is managed rather than removed.
