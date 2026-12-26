---
title: 'Syntax Is Not Meaning'
date: 2025-11-13
description: "Chomsky's colorless green ideas, Searle's Chinese Room, Harnad's grounding problem and Tarski's models show why well-formed symbols do not carry meaning alone."
permalink: /nature/155-syntax-is-not-meaning/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 155
tags:
   - syntax
   - semantics
   - meaning
   - formal-systems
   - language
---

A sentence can be grammatically perfect and still make no sense. That simple observation points to one of the most important distinctions in both language and computing: **syntax is not meaning.** Syntax tells us how symbols may be arranged. Semantics tells us what those arrangements represent. The two are closely linked, and much of this essay is about how they interact, but they are not the same thing.

## Form Without Content

Noam Chomsky's sentence "Colorless green ideas sleep furiously" is the classic example. It has a perfectly ordinary English shape, with adjectives, a noun, a verb and an adverb in the right places, yet its literal meaning is absurd: nothing can be both colourless and green, and ideas do not sleep. Grammatical structure does not guarantee meaningful content.

Formal systems push this separation to its limit, and that is what makes them useful. A formal system specifies a set of symbols, rules for forming expressions, and rules for transforming them. Whether an expression is well formed can be checked without knowing what any symbol refers to. This independence from meaning is what makes mechanical proof and computation possible. To get meaning, the symbols must be mapped onto something: objects, numbers, relations or states of affairs. The expression

$$
x+1
$$

is well formed, but what it means depends on what $$x$$ stands for, what $$+$$ is taken to be, and what domain we are working in. It could be integer addition, addition modulo 12 on a clock face, or the successor operation in a formal theory of arithmetic. The same mark can mean very different things in different systems. The symbol

$$
*
$$

can be multiplication in arithmetic, a wildcard in a file search, a pointer operation in C, or convolution in signal processing. Syntax alone does not choose; context and system do.

Programming languages make the distinction explicit. Every language has a grammar for its source code and, separately, a specification of what each construct does when executed. Two languages can share almost identical syntax and behave differently; in C, `if (x = 0)` is legal and silently assigns zero to `x`, a classic bug that a reader expecting a comparison will miss. A parser can confirm that `if (x > 0)` is well formed, but recognizing the form tells it nothing about what the program is for. Computers can simplify algebra, compile code and check formal proofs, all by following rules for manipulating symbols. Whether such manipulation ever amounts to understanding is a philosophical question, and the most famous argument about it is a thought experiment.

## The Chinese Room and the Grounding Problem

In 1980 the philosopher John Searle published "Minds, Brains, and Programs", which introduced the **Chinese Room**. Picture a person who knows no Chinese, sitting in a room with a large rulebook written in English. Chinese characters are passed in through a slot; the person looks up the shapes, follows the rules, and passes other characters back out. If the rulebook is good enough, the answers look fluent to Chinese speakers outside. Yet the person inside understands none of it. Searle concluded that running a program, which is rule-governed manipulation of symbols, is not enough for understanding, however convincing the output. The argument became one of the best-known challenges to the claim that the right program would literally be a mind.

Critics responded at once, and Searle's original paper already discussed several replies. The systems reply grants that the person does not understand Chinese but argues that the whole system, person plus rulebook plus room, might. The robot reply says the symbols would gain meaning if the system were connected to cameras and arms that link them to perception and action. The brain simulator reply asks what happens if the rulebook simulates, neuron by neuron, the brain of a real Chinese speaker. Searle had answers to each, his critics had answers to those, and the debate has never been settled.

The robot reply connects to what the cognitive scientist Stevan Harnad in 1990 called the **symbol grounding problem**. If every symbol is defined only by other symbols, how does any of them connect to the world? Harnad compared this to trying to learn Chinese from a Chinese-Chinese dictionary alone: every entry leads to more entries, and you never break out. Ordinary dictionaries work only because their readers already understand many words through experience. Meaning, on this view, has to be anchored somewhere outside the symbol system, through perception, action, the body, or causal contact with the things the symbols are about.

## Precise Semantics, and Its Limits

Meaning is not always vague or informal. In logic it can be made mathematically exact, an achievement associated above all with Alfred Tarski's work on truth in the 1930s and the model theory that grew from it. Take a formal language containing the formula

$$
P(a)
$$

The syntax says only that this is a well-formed formula: a predicate symbol applied to a constant. A model supplies the interpretation. It chooses a domain of objects, says which object $$a$$ denotes, and says which objects have the property $$P$$. Only then does it make sense to ask whether $$P(a)$$ is true. If $$a$$ is the number 4 and $$P$$ means "is even", the formula is true; if $$P$$ means "is prime", it is false. The syntax is unchanged; the truth value depends on the interpretation. This separation between the formal language and its models is one of the foundations of modern logic.

Natural language is much messier. Words are ambiguous, sensitive to context and constantly changing, and human meaning draws on pragmatics and world knowledge, as [the previous essay](/nature/154-morphology-syntax-semantics-and-pragmatics/) showed. That is why natural language has resisted complete formalization. And syntax, though not meaning, still matters a great deal. "The dog chased the cat" and "The cat chased the dog" differ only in structure, so syntax clearly organizes who does what to whom. The distinction is not a separation into unrelated domains; syntax provides the frame on which interpretation is built. The relationship also runs the other way. When someone says "Me go store yesterday", the grammar is broken but the meaning is clear, because listeners use meaning and context to repair imperfect form. Children, too, do not first master syntax and then attach meanings; they learn structure and meaning together.

## Theories of Meaning and Machines That Talk

If syntax is not meaning, what is meaning? Philosophers have given several answers, and each captures something real. Reference theories say a word means what it points to: *Ankara* means the city. But words like *justice*, *possibility* and *zero* make simple pointing difficult. Truth-conditional theories, in the tradition of Frege and Tarski, say the meaning of a sentence is the set of conditions under which it would be true. Ludwig Wittgenstein, in his *Philosophical Investigations* (1953), argued that for a large class of cases the meaning of a word is its use in the language, the role it plays in shared activities he called forms of life. Inferentialists such as Robert Brandom say that to grasp a concept is to know what follows from it and what counts as evidence for it, so meaning lives in a network of reasoning. Cognitive approaches locate meaning in mental representations. No single theory handles every case, but all agree on one point: syntax alone is not enough.

Modern language models put this old debate in a new light. They do not manipulate hand-written symbolic rules, as the Chinese Room imagines. They learn statistical relations between forms and contexts from vast amounts of text, and represent words and passages as points in a high-dimensional space. The idea goes back to the linguist J. R. Firth's remark in 1957 that "you shall know a word by the company it keeps." In the word2vec model published in 2013, for instance, the vector for *king* minus *man* plus *woman* lands close to *queen*. Such representations capture patterns of use and relation, which fits Wittgenstein's view surprisingly well, and they weaken any simple claim that computation must be purely formal symbol shuffling. But they have been learned entirely from text, from symbols about symbols. Whether that solves the grounding problem or merely hides it is exactly what researchers disagree about. In a 2020 paper, Emily Bender and Alexander Koller argued that a system trained only on form cannot learn meaning in principle; others reply that structure learned at this scale may carry a great deal of meaning, especially once models are also trained on images and actions.

Fluent behaviour will persuade some theories of meaning and leave others unmoved, and that is why the question of what machines understand keeps returning in this series. What the distinction between syntax and meaning makes clear is that the two questions must be kept apart. Formal manipulation can be extraordinarily powerful, as every compiler and proof checker shows, without settling whether anything is understood. Meaning requires that structure be connected to something beyond itself: the world, a practice of use, a web of inferences, an intention, or an experience. Formal languages are built to keep that connection simple and explicit, while natural languages carry all the ambiguity, context and history of human life. That is why a compiler can be satisfied with syntax and a conversation cannot.
