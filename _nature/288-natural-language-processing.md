---
title: 'Natural Language Processing'
date: 2026-03-26
description: "Tokens, parsing, pragmatics, n-grams, embeddings and transformers trace NLP's move from rules to large models, while hallucination and understanding stay open."
permalink: /nature/288-natural-language-processing/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 288
tags:
   - natural-language-processing
   - language
   - semantics
   - transformers
   - artificial-intelligence
---

Language is one of the richest products of human intelligence. A single sentence combines symbols, grammar, meaning, context and social intention, and a listener handles all of them at once without effort. Teaching machines to do the same has been one of AI's oldest ambitions and one of its hardest. The field that pursues it is called **Natural Language Processing**, or NLP. Its tasks include translation, summarization, question answering, information extraction and dialogue, and each of them draws on a different part of what it means to know a language.

## Structure: From Tokens to Trees

A sentence is not a bag of words. "Dog bites man" and "Man bites dog" use the same three words, yet they describe very different events, because word order encodes who did what. Any serious language system therefore has to recover structure, not just vocabulary.

The first step is to cut text into units called **tokens**. Tokens may be whole words, single characters, or something in between. Modern models usually choose subwords, because a fixed word list struggles with rare words, rich morphology and newly coined terms. With subwords, an unfamiliar word such as "untranslatable" can be built from reusable pieces like "un", "translat" and "able". This matters even more for languages such as Turkish or Finnish, where one word can carry what English spreads over a whole phrase.

**Syntax** describes how the tokens relate to each other: which word is the subject, which the verb, which the object, and which words modify others. Linguists represent this in two main ways. A constituency parser groups words into nested phrases:

```text
[NP The student]
[VP read
    [NP the book]]
```

A dependency parser instead draws direct links between words, so that "student" attaches to "read" as its subject and "book" attaches to "read" as its object. The first view shows a hierarchy of phrases; the second gives a graph of relations. Both serve the same purpose: they turn a flat string into something a system can interpret.

## Meaning, Context and Ambiguity

**Semantics** is the study of meaning. A system should know that "The dog chased the cat" and "The cat chased the dog" describe different events, and structure is what tells them apart. Semantic role labelling makes this explicit by marking the agent, the patient, the instrument and the location of an event. In plain terms it asks: who did what to whom, with what, and where? Answering that question links language to a representation of events in the world.

Meaning also depends on context and intention, which is the territory of **pragmatics**. "Can you open the window?" is grammatically a question about ability, but it almost always works as a polite request. A system that answers "Yes, I can" has understood the words and missed the point. References cause similar trouble. In "Alice gave Mary the book because she had finished it", the word "she" most likely refers to Alice, but nothing in the grammar says so; the reader works it out from what usually happens with books. Resolving such links is called coreference resolution.

Ambiguity runs through every level of language. The word "bank" may mean a financial institution or the edge of a river, and only the surrounding words decide which. A sentence may have more than one valid parse. People rarely notice these choices because context resolves them quickly, but a machine has to make each one explicitly.

Many practical systems use this structure to pull facts out of text. Named entity recognition finds people, places and organizations. Information extraction then turns a sentence such as "Marie Curie was born in Warsaw" into a structured record:

```text
person: Marie Curie
relation: born-in
place: Warsaw
```

At this point text has become a knowledge representation that a database or reasoning system can use.

## From Rules to Statistics

Machine translation shows how the field changed its methods. Translation needs more than word substitution, because meaning, grammar and context must all survive the trip from one language to another. The first systems, such as the Georgetown–IBM demonstration of 1954, used bilingual dictionaries and hand-written grammar rules. They required huge amounts of manual engineering and still covered only narrow domains.

From the late 1980s, researchers at IBM and elsewhere began to learn translation patterns from large collections of aligned bilingual text. Probability replaced many handcrafted rules, and this statistical turn spread across the whole field. In the 2010s neural networks went one step further and learned end-to-end mappings between languages. Sequence-to-sequence models greatly improved fluency, and the attention mechanism helped them handle relations between words that were far apart in a sentence.

Underneath most of this work sits the idea of a **language model**, a system that assigns a probability to a sequence of words:

$$
P(w_1,w_2,\ldots,w_n)
$$

By the chain rule of probability, this can be written as a product of next-word predictions:

$$
P(w_1,\ldots,w_n)=\prod_t P(w_t \mid w_{<t})
$$

So prediction becomes the training task. Older n-gram models estimated these probabilities from short histories. A trigram model, for example, approximates each prediction using only the previous two words:

$$
P(w_t \mid w_{t-2},w_{t-1})
$$

This captures local patterns well but cannot see long-range context. It also suffers from sparsity: language is so varied that most valid word sequences never appear in any training corpus, and smoothing techniques reduce the problem without solving it.

## Embeddings, Transformers and Large Models

Neural NLP introduced a different way to represent words. Instead of treating each word as an isolated symbol, it gives every word a vector, called an **embedding**, so that words used in similar contexts end up close together. Word2Vec, published by Tomas Mikolov and colleagues at Google in 2013, learned such vectors from simple prediction tasks. Its famous vector analogies drew attention, but the deeper point, already present in earlier vector models, was that meaning could be represented geometrically and spread across many dimensions.

This idea has an older root. In 1957 the linguist J. R. Firth wrote that "you shall know a word by the company it keeps". Distributional semantics turned that remark into a method, and modern language models apply it at enormous scale. A fixed vector per word still has a weakness, though: it cannot separate "bank of a river" from "bank account". Contextual models solve this by giving each occurrence of a word its own representation, shaped by the sentence around it.

The **transformer**, introduced in the 2017 paper "Attention Is All You Need", made contextual representation far more effective. Its self-attention mechanism lets every token interact directly with every other relevant token, which supports long-range dependencies. Transformers also made large-scale **pretraining** practical: a model is first trained on broad text with a self-supervised objective and then adapted to many tasks. Some models, such as BERT, learn by filling in hidden words, as in "The cat sat on the [MASK]." Others are autoregressive and predict the next token:

$$
P(w_t \mid w_1,\ldots,w_{t-1})
$$

Next-token prediction looks like a narrow goal. Yet doing it well across billions of sentences forces a model to absorb grammar, facts, style and common patterns of reasoning. When such a model generates text, it produces one token at a time, and the decoding strategy matters. Greedy decoding always takes the most likely token; beam search keeps several promising partial sequences and favours high-probability output over variety; sampling draws tokens at random according to the model's probabilities. A temperature setting controls that randomness: lower values concentrate the choices, higher values make output more diverse, while the model itself stays unchanged.

Scaling these models produced **large language models** (LLMs) that can write, translate, answer questions and produce code. Their range surprised many researchers. GPT-3, described in 2020, showed **in-context learning**: given a few examples in the prompt, the model could continue the pattern without any change to its parameters, so the context itself configured its behaviour. How this works internally is still an active research question. Further training on instructions turned these models into general conversational assistants, and connecting them to retrieval systems and tools such as search engines, calculators and code interpreters gave them access to current documents and exact computation. Language became a control interface for other software.

## What Remains Hard

The same models can produce fluent false statements, often called hallucinations. The reason follows from the objective: a model learns to generate plausible continuations, and plausibility is related to truth but not the same thing. Better factuality needs retrieval, verification and well-calibrated uncertainty, not just more fluency. Long contexts raise a similar issue, since being able to read many thousands of tokens does not guarantee that a model will remember or reason over all of them correctly.

Evaluation is also difficult. Automatic metrics such as BLEU for translation and ROUGE for summarization compare output with reference texts, but they capture only part of quality, and human judgment remains necessary. As systems improve, benchmarks saturate and stop separating strong models from weaker ones. Small changes in wording can still shift a model's behaviour, which shows how sensitive these systems are to phrasing. Performance is also uneven across languages: many of the world's languages have little digital text, and models usually do much worse on them. Training text carries human stereotypes as well, and models can reproduce them, because learning a language means learning a culture with its faults included.

Behind these practical problems sits the old philosophical question in a new form. Do language models understand language? Their functional competence is clear in many areas. Critics argue that meaning also depends on embodiment, reference to the world and social practice, so that learning from text alone may be necessary for understanding without being sufficient. Multimodal and tool-using systems give richer grounding, but they do not settle the issue. NLP has moved from symbols to structure, meaning, context and interaction, and modern models have reached remarkable fluency along the way. Whether successful use of language amounts to understanding it depends on what we decide understanding is, and language models have made that question more practical than it has ever been.
