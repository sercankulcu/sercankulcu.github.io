---
title: 'Information Is Not Meaning'
date: 2025-10-27
description: "Random strings, Chomsky's colorless green ideas, functional information and Floridi's view show why high Shannon information is not the same as meaning."
permalink: /nature/138-information-is-not-meaning/
chapter: 8
chapter_title: 'Information and Representation'
order: 138
tags:
   - information
   - meaning
   - shannon-information
   - semantics
   - communication
---

A random string of characters can contain a great deal of Shannon information and mean nothing at all. A short sentence can contain far fewer bits and change a person's life. That contrast is the subject of this piece: **information is not meaning**. The two ideas interact constantly, but when they are collapsed into one, a lot of confused reasoning follows.

## Shannon's Deliberate Abstraction

Claude Shannon built information theory in 1948 to solve an engineering problem: how can messages be sent reliably through noisy channels? For that purpose, meaning could be left out on purpose. Shannon said so himself near the start of his paper, noting that the semantic aspects of communication are irrelevant to the engineering problem. His theory measures uncertainty and the probabilities of symbols. It never asks what a message is about.

This abstraction explains a result that often feels backwards. In Shannon's sense, a predictable source carries little information per symbol and a random source carries a lot. If we think of "information" as useful knowledge, this sounds absurd. The paradox disappears once we see that the technical word measures surprise, not usefulness. Everyday "information" is a semantic notion; Shannon information is a statistical one. Both uses are legitimate. Problems begin only when conclusions from one are carried over to the other.

## Entropy Is Not Significance

Consider a long sequence of random bits. Each symbol is unpredictable, so the Shannon entropy is high, yet the sequence may have no semantic content whatsoever. A receiver who gets pure noise has received plenty of variation and nothing that anyone intended to say. The channel sees distinctions; the interpreter sees irrelevance.

Now consider the phrase "I love you." It is short, and its letters are far from maximally unpredictable. For a particular person at a particular moment, its meaning can be enormous. Einstein's equation

$$
E=mc^2
$$

makes the same point. As a string of five symbols its Shannon content is modest, but its scientific meaning is vast, because it connects to a whole framework of physics. The depth comes from the context the reader brings, not from the number of bits.

Redundancy shows the gap from another side. Meaningful texts are full of it: grammar, repeated words, predictable structure. That redundancy lowers the information density, but it helps communication, because it lets a listener recover from errors. Poetry goes further. Rhyme, meter and parallelism make a poem more predictable as a string of sounds, yet they can make it richer in sense and feeling. Meaning does not need maximal information density, and entropy alone cannot measure it.

## What Meaning Needs

Meaning usually involves reference: a symbol points to an object, an action, a concept or a possibility. Shannon information needs no reference at all. A channel can transmit symbols perfectly without knowing what any of them denote.

Meaning also needs context. If someone says "It's ready," we have to ask: ready for what? The answer depends on the speaker, the situation and the knowledge the two people share. It needs conventions too. Words work because a community has learned the same mappings between forms and ideas, and different languages assign different forms to similar concepts. In this sense meaning is partly social.

Meaning is also separate from truth. "Paris is in Japan" has perfectly clear semantics; it is simply false. So information, meaning and truth are three different dimensions, and a sentence can score high on one and low on another.

## Layers of Interpretation

Even when we restrict ourselves to language, meaning works at several levels. Syntax is not semantics: Noam Chomsky's example "Colorless green ideas sleep furiously" (1957) is grammatically correct, but its ordinary sense is strange. Formal structure does not guarantee coherent meaning.

The same string can also carry more than one meaning. "The chicken is ready to eat" can mean that the chicken is hungry or that dinner is served. The symbols are identical; the interpretations differ. Intention adds another layer. "Nice job" can be sincere or sarcastic, and the sound may be almost the same in both cases.

Finally, semantics is not pragmatics. "Can you pass the salt?" literally asks about ability, but in practice it is almost always a request. Nobody answers "yes" and keeps eating. Human meaning depends on all of these levels at once, which is why it cannot be read off a symbol count.

## Other Kinds of Information

A genome contains an enormous amount of sequence information, but its biological meaning depends on cellular machinery, regulatory context and developmental history. Counting bits does not tell us which stretches of DNA matter. For this reason researchers such as Jack Szostak and Robert Hazen have proposed **functional information**, which measures how small a fraction of all possible sequences can perform a specified function. This adds a task to the definition, so it is no longer Shannon information.

Philosophers have also proposed theories of **semantic information** that tie information to truth, reference and meaning. Luciano Floridi, for example, argues that semantic information must be true to count as information at all. No single formal theory of this kind is universally accepted, largely because meaning is richer than probability.

Some everyday facts point the same way. A paragraph can be summarised: most of its words disappear, but much of its meaning remains. An idea can move from English to Turkish, or into mathematics or a diagram, while the surface symbols change completely. And the reverse also happens: a stored file can stay bit-for-bit identical while its meaning shifts. An old political slogan picks up new associations; a joke becomes offensive in a new setting. Meaning seems to live in higher-level structure and in its relations to people and the world, not in the raw symbols.

## Meaning Beyond the Symbol

A useful, informal summary is: **meaning = representation + context + interpreter + relation to the world or to use**. It is not a mathematical equation, only a reminder that meaning does not sit entirely inside the symbol. The **semantic gap** names the same problem in computing: pixels are not faces, audio samples are not melodies, and word embeddings are not automatically understanding. Something has to connect low-level structure to concepts.

This raises questions that the series will return to. A computer can manipulate symbols correctly, but does it understand them? The difference between syntactic processing and semantic understanding is at the heart of the Chinese Room debate and of current arguments about language models. Biologists rightly speak of cellular signals; whether those count as genuine semantics, or only as functional mappings, depends on one's criteria. Some theories allow a thermostat to represent temperature in an operational sense, while others reserve real meaning for organisms with intentional states. The debate is open.

None of this weakens Shannon's achievement. By ignoring meaning, information theory became universal: the same mathematics applies to telephones, DNA and computers and, in an extended form, to quantum channels. The abstraction created the power, but it should not be mistaken for a complete account. So when someone says that "everything is information," it is worth asking which kind they mean. If they mean distinguishable physical states, the claim is technical and may well be defensible. If they mean meaning, far more explanation is needed, and the next step is to ask where meaning actually lives.
