---
title: 'Self-Reference: Implicit and Explicit'
date: 2025-11-22
description: "Open self-reference like the Liar is contrasted with indirect forms built through Russell's set, Quine's sentence, Gödel's coding and quine programs."
permalink: /nature/164-self-reference-implicit-and-explicit/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 164
tags:
   - self-reference
   - representation
   - recursion
   - language
   - logic
---

A sentence can talk about a cat. It can talk about another sentence. It can even talk about itself. A program can print data, and it can also print its own source code. A system can model the world, and sometimes it can model itself. This turning back of a representation onto the thing doing the representing is **self-reference**, and it appears in language, logic, mathematics, computation and biology. It is the source of some of the deepest results in these fields and of some of their worst puzzles. This essay, which opens a new part of the series, concentrates on one distinction that the later essays depend on: the difference between self-reference that is stated openly and self-reference that is built indirectly.

## Saying "This"

The clearest form names itself directly. In "This sentence has five words," the phrase "this sentence" picks out the sentence that contains it, and we can check the claim by counting. It is true. "This sentence contains six words" is just as self-referential and simply false. "This sentence is in English" is true and harmless. Most explicit self-reference is like this: a little strange, perhaps, but not dangerous.

The danger comes when self-reference is combined with certain predicates, above all truth. "This sentence is false" cannot consistently be either true or false: if it is true, then what it says holds, so it is false; if it is false, then what it says fails, so it is true. This is the **Liar paradox**, known in some form since the ancient Greeks, and [a later essay is devoted to it](/nature/168-the-liar-paradox/). The point here is that the trouble does not come from self-reference alone but from self-reference plus a semantic predicate applied to the sentence itself.

Ordinary language talks about itself constantly. "The word 'tree' has four letters" uses language to describe language. Doing so cleanly requires separating a statement about the world, such as "Snow is white," from a statement about that statement, such as "'Snow is white' is an English sentence." The second belongs to a higher, **meta** level. Self-reference becomes risky when these levels collapse into one, and the distinctions between [use and mention](/nature/165-use-and-mention/) and between [object language and metalanguage](/nature/167-object-language-and-metalanguage/) are the tools for keeping them apart.

## Self-Reference Without "This"

Self-reference does not need a word like "this." A statement can refer to all statements of a certain kind while itself being one of them. Then the self-reference is real but not visible in the grammar.

Bertrand Russell found the most famous example in 1901. Consider the set of all sets that are not members of themselves. Is it a member of itself? If it is, it should not be; if it is not, it should be. No sentence in this argument says "I." The self-reference arises because the definition ranges over a collection that includes the very thing being defined. When Russell described the problem in a letter to Gottlob Frege in June 1902, it showed that the system Frege had built as a foundation for arithmetic was inconsistent. Kurt Grelling and Leonard Nelson produced a linguistic version in 1908. Call an adjective "heterological" if it does not describe itself: "long" is heterological, because the word is short, while "short" is not. Then ask whether "heterological" is heterological.

The philosopher W. V. O. Quine showed how to build a Liar sentence with no indexical words at all. Take the phrase "yields falsehood when appended to its own quotation." Now append it to its own quotation:

"yields falsehood when appended to its own quotation" yields falsehood when appended to its own quotation.

This sentence describes an operation, and the result of performing that operation is the sentence itself. It says, in effect, that it is false, but it never points at itself. The construction matters because it shows how a system that has no word for "this sentence" can still produce self-reference, provided it can quote expressions and substitute them into one another.

Implicit self-reference can be harder to see and also more powerful. In 1931 Kurt Gödel showed that statements of arithmetic can be encoded as numbers, so that arithmetic can express claims about formulas and proofs, and then built a formula that, under this coding, says that it is not provable. Arithmetic has no pronouns. The self-reference is achieved through encoding and a construction closely related to Quine's: a formula is applied to a description of itself. This technique is called **diagonalisation**. Georg Cantor used diagonal reasoning in the 1890s to show that there are more real numbers than natural numbers, and Alan Turing used it in 1936 to show that no program can decide, for every program, whether it halts. Each time, self-application revealed a limit.

## Programs, Minds and Cells

Computers support self-reference naturally because code is data. In a stored-program computer the same kind of bit pattern can be an instruction or a number, so a program can read another program. A compiler reads programs, a debugger inspects them, and a virus copies its own code. Some languages provide **reflection**, which lets a running program examine its own types, functions and objects, and sometimes change them; the program becomes both actor and object. A **quine** is a program that prints its own source code. It is implicit self-reference in the strict sense, since the rules do not let the program open its own source file; it must contain a description of itself and a procedure for printing that description twice, once as code and once as quoted text, exactly as in Quine's sentence. Stephen Kleene's recursion theorem guarantees that this can be done in any general-purpose programming language. A later essay builds one.

Self-reference must not be confused with recursion, although the two often appear together. In recursion, a process applies itself to smaller instances of a problem, as when the factorial of 5 is defined using the factorial of 4. In self-reference, an object refers to itself as an object. The definition of the factorial uses its own name, but it says nothing about itself as a definition, and "This sentence is written in English" involves no repeated process. Some systems combine both, as when a formal system encodes statements about its own proofs, and these combinations are especially powerful.

Physical analogies help intuition. Two mirrors facing each other produce an image of an image of an image. A video camera pointed at the screen showing its own output produces a screen inside a screen inside a screen, a feedback loop of nested self-representation. These are vivid, but formal self-reference is about representation, not light.

Minds also represent themselves. "I am uncertain" and "I remember that I forgot something" are thoughts about one's own thinking, a capacity called **metacognition**. Self-models have a practical use: a robot estimates its battery level, joint positions and damage, and a person tracks their beliefs, emotions and intentions, because controlling oneself requires some picture of oneself.

Biology raises a related question. DNA helps build the cellular machinery that copies DNA, and that machinery is itself produced from DNA-encoded instructions. The genome influences the phenotype, and the phenotype contains the machinery that copies the genome. This is a circular organisation, but not a logical paradox; it is a causal cycle running between different components over time. John von Neumann saw in the 1940s that a self-reproducing machine needs exactly this structure, a description together with a constructor that can both build from the description and copy it. Later essays follow this thread through self-reproducing machines and DNA.

## The Limits of Looking Inward

Can a system contain a complete model of itself? It can contain a complete description of its own code, as a quine shows, but a model that also captures everything the system will do is another matter. A full physical model might need as much complexity as the system it describes, and formal systems face sharper barriers when they try to prove or predict everything about themselves, of the kind Gödel and Turing found by diagonalisation. Douglas Hofstadter used the phrase **strange loop** for structures in which moving up through levels of description eventually brings you back to where you started, and he argued that such loops lie at the heart of the self. The same move, a representation folding back onto the system that produces it, allows reflection, self-description and self-reproduction, and it also produces paradox, incompleteness and undecidability. Whether a given case ends in insight or contradiction usually depends on how carefully the levels are kept apart, which is why the next step is a simple distinction between using a word and mentioning it.
