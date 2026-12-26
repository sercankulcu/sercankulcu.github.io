---
title: 'Can Machines Use Language?'
date: 2025-11-20
description: "From the Georgetown-IBM demo and ELIZA to statistical and transformer models, machine language use is traced, with hallucination and grounding as limits."
permalink: /nature/162-can-machines-use-language/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 162
tags:
   - language
   - artificial-intelligence
   - natural-language-processing
   - understanding
---

Machines now produce fluent language. They translate, summarise, answer questions, write stories and generate code. In an operational sense, then, machines clearly use language. But using language and understanding it are not obviously the same thing. This essay looks at the first half of that question: how machines came to use language, what kind of competence they have, and where that competence breaks. Whether any of it amounts to [understanding meaning](/nature/163-can-a-machine-understand-meaning/) is the other half.

## Rules, and the ELIZA Effect

The first attempts were built from explicit rules. In the Georgetown–IBM experiment of January 1954, a computer translated more than sixty Russian sentences into English using a vocabulary of about 250 words and six grammar rules. The demonstration was carefully prepared, but it created great optimism; its organisers predicted that machine translation would be solved within a few years. It was not. In 1966 the US government's ALPAC report concluded that machine translation was slower, less accurate and more expensive than human translation, and funding was cut sharply. Systems built from dictionaries, grammar rules and templates could handle narrow tasks, but natural language had too many exceptions and too much dependence on context to be captured by hand.

In the same period Joseph Weizenbaum at MIT wrote **ELIZA** (1966). Its best-known script, DOCTOR, imitated a psychotherapist who turns the patient's statements back into questions. If the user typed "I am unhappy about my job," ELIZA might answer "Why do you say you are unhappy about your job?" The program only matched patterns and rearranged words, yet users confided in it. Weizenbaum later wrote that his own secretary, who had watched him build it, asked him to leave the room so that she could talk to it privately. The tendency to credit a system with more understanding than its mechanism justifies became known as the **ELIZA effect**. People are strongly disposed to see a mind behind conversation, and that disposition matters even more now that the conversation is far better.

## Language as Prediction

From the late 1980s, language processing increasingly relied on statistics. Instead of writing every rule, researchers let systems learn from large collections of text. Speech recognition, part-of-speech tagging, search and translation all became problems of probabilistic prediction. IBM's statistical translation work, trained on Canadian parliamentary records available in both English and French, showed that a system could learn translation patterns from parallel texts without knowing grammar in the traditional sense.

A **language model** in this sense estimates the probability of a sequence of words, or, equivalently, predicts what comes next given what came before. Neural networks made such models much more powerful. Google switched its translation service to a neural system in 2016, and in 2017 the transformer architecture, introduced in the paper "Attention Is All You Need," allowed models to relate every word in a passage to every other word efficiently. Scaled up and trained on huge amounts of text, transformer models such as GPT-3 (2020) and the systems behind ChatGPT (released in November 2022) showed that one simple objective, predicting the next token, can produce surprisingly broad abilities, although ChatGPT was also trained further on human feedback.

The reason is that good prediction requires knowing a lot. To predict the next word well, a model must be sensitive to grammar, topic, style and regularities of the world being described. Modern models learn syntax well enough to produce grammatical text, track long dependencies and write working code, without any hand-written grammar. They represent words according to context, so that "bank" near "river" and "bank" near "loan" are different internal states, which lets them handle much of the ambiguity discussed earlier in this series. Words and sentences with related meanings receive related representations, and the systems adjust tone, register and style and infer what a user probably wants.

## Where Machine Language Fails

The limits are as instructive as the successes. Language models can state false facts with complete confidence, a failure usually called hallucination. They can lose consistency over a long text or misread a situation that any person would understand. Their fluency can exceed their reliability. This follows from how they are built: a model trained to continue text is optimised for plausible language, not for truth, and a plausible sentence can be false. Earlier essays separated meaning from truth; machine fluency shows why that distinction matters in practice.

Another limit concerns what the text is about. Earlier in this series, [the essay on syntax and meaning](/nature/155-syntax-is-not-meaning/) introduced Searle's Chinese Room and the symbol grounding problem: symbols defined only by other symbols may never reach the world. A model trained only on text learns from language about the world, not from the world itself. Multimodal systems that also process images, sound and video, and robots that connect instructions to perception and action, weaken the sharpest form of this objection. Whether they remove it is still disputed.

## What Kind of Language User?

If language use is defined by behaviour, machines qualify. They respond appropriately, produce new sentences and follow instructions. Alan Turing argued in his 1950 paper "Computing Machinery and Intelligence" that we should judge machine intelligence by conversational behaviour rather than by an inner essence we cannot observe. If a machine's conversation cannot be told apart from a person's, demanding some further hidden criterion may be unreasonable. This pragmatic view remains influential, and modern systems satisfy versions of it that would have seemed impossible a decade ago.

Critics answer that behaviour leaves out what speakers usually have: intentions, a body, a place in social life. Human speakers communicate in order to achieve something. Current systems pursue goals that come from training and from the prompts they are given, and whether such derived goals count as intentions is disputed. Language between people also involves promises, trust, responsibility and shared history. A machine can take part in these interactions functionally, for example by drafting a contract or answering a customer, but it is less clear that it can carry the obligations that a promise creates. Connecting language to action changes the picture somewhat. A robot that receives an instruction, perceives its surroundings, acts and then revises its plan uses language inside a loop of consequences, much as people do.

It would be misleading to say that machines do not use language at all. They process and produce it in sophisticated ways that are already part of daily life. The better question is what kind of language user they are, and it is best answered dimension by dimension rather than with a single yes or no: strong syntax, substantial semantic association, considerable pragmatic flexibility, weak or partial grounding, limited agency, and no settled answer about consciousness. ELIZA showed that people will see understanding where there is very little. Today's systems face the opposite risk as well: their competence is real enough that it is tempting to stop asking what is missing.
