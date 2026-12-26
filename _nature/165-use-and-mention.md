---
title: 'Use and Mention'
date: 2025-11-23
description: "The use-mention distinction separates Paris the city from the word Paris, and is shown at work in Grelling's paradox, compilers, eval and the theory of truth."
permalink: /nature/165-use-and-mention/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 165
tags:
   - semantics
   - metalanguage
   - symbols
   - self-reference
   - logic
---

Consider two sentences: *Paris is a city* and *"Paris" has five letters.* They look almost the same, but they are about different things. In the first, the word Paris is **used**: it points past itself to a place on the Seine. In the second, the expression "Paris" is **mentioned**: the sentence is about the word, a string of five letters, and says nothing about France at all. This is the **use–mention distinction**. It sounds like a schoolroom point about punctuation, but logic, the theory of truth and every serious treatment of self-reference depend on it.

## Using and mentioning

When we say *cats are mammals*, the word "cats" is used. It refers to animals, and the sentence is true or false depending on biology. When we say *"cats" has four letters*, the word is mentioned. The sentence is now about a linguistic object, and it is true or false depending on spelling. The same holds for *snow is white* and *"snow" has four letters*: one speaks about frozen water, the other about a word.

Quotation marks are the usual signal of mention. Putting an expression in quotes builds a name for that expression, so "dog" is the name of the three-letter word dog, in the same way that "Paris" is the name of a word and Paris is the name of a city. Quotation is not the only device, though. In *the word dog is common*, nothing is quoted, yet context makes clear that we are talking about vocabulary, not animals. Ordinary speech is relaxed about this; formal logic cannot be. Logicians therefore use strict conventions, and W. V. O. Quine, who did much to popularise the distinction, even introduced special corner quotes for cases where a quoted formula contains variables that should be filled in.

The language under discussion is called the **object language**, and the language we use to discuss it is the **metalanguage**. If we analyse English grammar in English, one natural language plays both roles, but the levels are still different. *Snow is white* is an object-language statement. *"Snow is white" contains three words* is a metalanguage statement about it. Keeping track of which level a sentence lives on is what keeps the discussion from becoming muddled.

## The word is not the thing

A word and what it refers to have different properties. A tiger has claws; the word "tiger" does not. The word "tiger" has five letters; a tiger does not. Mixing the levels produces conclusions that are obviously absurd when spelled out, but sometimes harder to see in practice. "The word 'unicorn' exists, therefore unicorns exist" is invalid, because the existence of a word does not guarantee the existence of its referent. Likewise, the name "Sherlock Holmes" appears on thousands of printed pages, while Sherlock Holmes himself is a fictional detective who exists only in a representational sense. The name and the character are real in different ways.

Many philosophical confusions have the shape of a type error in programming: a property of the representation is assigned to the thing represented. The map is folded, so the territory is folded; the word is long, so the object is long. Use–mention discipline works like a type checker. It refuses to let a fact about a symbol be passed where a fact about the world is expected.

## When words describe themselves

Some words happen to have the property they name. "English" is an English word, and "polysyllabic" is polysyllabic. Such words are called **autological**. Words that do not describe themselves, like "monosyllabic", which has five syllables, are called **heterological**. The game seems harmless until we ask whether "heterological" is heterological. If it is, then it does describe itself, so it is autological. If it is not, then it fails to describe itself, so it is heterological after all. This is the Grelling–Nelson paradox, published by Kurt Grelling and Leonard Nelson in 1908, and it has the same structure as the Liar. It arises precisely because the word is being used and mentioned in the same breath.

## Language as data

Once expressions can be named, syntax becomes an object of study in its own right. A metalanguage can contain variables that range over formulas, sentences or strings, and so it can make general claims such as "if formula $$A$$ is provable, then so is every formula derived from $$A$$ by the rules." We can ask whether a string is well formed, how long it is, which symbols occur in it, and whether it is provable. Language turns into data that mathematics can handle.

Computing makes this concrete. A compiler does not run the source code it is given; it reads it as text, parses it and transforms it. In that sense the program is mentioned by the compiler before it is ever used by the machine. Many languages also offer an `eval` operation that goes the other way, turning a string back into running code. Moving from representation to execution is powerful, and it is also a well-known source of security holes, because data that was supposed to be merely mentioned ends up being obeyed. A **quine**, a program that prints its own source code, has to live on both sides of the line: its text is used as instructions and also held as data to be printed. [A later essay returns to quines](/nature/170-quines-programs-that-reproduce-their-own-description/) in detail.

## Truth and self-reference

The distinction becomes delicate when we talk about truth. In *"Snow is white" is true*, the inner sentence is mentioned and the outer sentence applies the predicate "is true" to it. A truth predicate creates a tight link between the object level and the meta level, and that is where paradox can enter. Alfred Tarski's response, worked out in the 1930s, was to place the truth predicate for a language in a separate metalanguage, so that no sentence can say of itself that it is false. [A later essay looks at his hierarchy](/nature/167-object-language-and-metalanguage/) more closely.

Self-reference does not need the words "this sentence". If we let the label S name the sentence *S is false*, the language now refers to its own statement through a naming device. Kurt Gödel's incompleteness proof uses a far more careful version of the same move: he assigned numbers to formulas, so that arithmetic could mention its own sentences and then talk about them. Without a way to turn expressions into nameable objects, his construction could not start.

Symbols, then, lead two lives. They can be used to reach beyond themselves, and they can be mentioned as objects in their own right. Self-reference becomes possible when a system can move between those two lives, and paradox becomes possible when it moves between them without control. Quotation marks look like a small piece of punctuation, but they are what keeps the two lives apart.
