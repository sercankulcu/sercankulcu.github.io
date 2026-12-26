---
title: 'Variables and Quantifiers'
date: 2025-12-12
description: "Variables, constants, the two quantifiers, binding, scope and quantifier order are explained, with negation rules, uniqueness and the definition of continuity."
permalink: /nature/184-variables-and-quantifiers/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 184
tags:
   - syntax
   - quantifiers
   - predicate-logic
   - logic
---

Logic becomes far more powerful when it stops treating whole sentences as indivisible blocks. Instead of letters such as $$P$$, $$Q$$ and $$R$$, predicate logic talks about objects, their properties, their relations, and variables that range over them. [The previous piece](/nature/183-propositions-predicates-qualifiers-and-descriptors/) introduced predicates. This one looks at the two tools that let predicate logic speak about "all", "some", "none" and "exactly one": **variables** and **quantifiers**.

## Variables, Constants and Open Formulas

A **variable** is a symbol that can stand for different objects, usually written

$$
x,\ y,\ z
$$

The expression $$Human(x)$$ says that $$x$$ is human, but it does not yet make a claim about anyone in particular; its truth depends on what $$x$$ refers to. A **constant**, by contrast, names one particular object. In $$Human(Socrates)$$, the constant $$Socrates$$ designates a single individual. Variables range; constants designate.

A predicate such as $$Tall(x)$$ has an open place. Fill it with an object, as in $$Tall(Ali)$$, and the result is a proposition that is true or false. A formula with an unfilled variable is called an **open formula**. Something like $$x > 5$$ has no truth value until we know both which domain $$x$$ belongs to and which value it takes. Variables create a space of possibilities, and quantifiers say how much of that space a claim covers.

## The Two Quantifiers

The **universal quantifier** $$\forall$$ means "for all". Written alone, $$\forall x\, Human(x)$$ says that everything in the domain is human, which is rarely what we want. "All humans are mortal" needs a conditional:

$$
\forall x\,(Human(x) \rightarrow Mortal(x))
$$

read as "for every $$x$$, if $$x$$ is human, then $$x$$ is mortal". The **existential quantifier** $$\exists$$ means "there exists at least one". The formula $$\exists x\, Philosopher(x)$$ says that at least one object in the domain is a philosopher, and "some humans are philosophers" becomes

$$
\exists x\,(Human(x) \land Philosopher(x))
$$

There is a pattern worth remembering here: universal claims usually pair with $$\rightarrow$$, and existential claims with $$\land$$. Swapping them is a classic beginner's error. $$\exists x\,(Human(x) \rightarrow Philosopher(x))$$ is true as soon as anything at all is not human, which is not what "some humans are philosophers" means.

The logical "some" also differs from everyday usage. In conversation, "some students passed" suggests that not all of them did. In classical logic, the existential quantifier means only "at least one" and does not exclude "all". The "not all" reading is an implication of the way people talk, which the philosopher Paul Grice called a conversational implicature, not part of the logical content.

Every quantified claim is relative to a **domain of discourse**, the collection of things the variables range over: integers, people, planets, books. Is $$\forall x\, Red(x)$$ true? If the domain is the apples in one basket of red apples, perhaps; if it is every physical object, certainly not. Without a domain, quantified statements can be ambiguous, so formal systems either state the domain or fix it by convention. Classical first-order logic usually assumes the domain is non-empty, and some alternative systems, called free or inclusive logics, drop this assumption. A choice that looks purely technical changes how universal and existential statements behave, a reminder that even basic logic rests on conventions.

## Binding, Scope and Order

A variable is **free** when no quantifier governs it. In $$Loves(x, Maria)$$, the variable $$x$$ is free, and the formula is true or false only once we assign $$x$$ a value. A variable is **bound** when a quantifier governs it: $$\exists x\, Loves(x, Maria)$$ says that someone loves Maria, and it no longer depends on any assignment to $$x$$. The part of a formula that a quantifier governs is its **scope**. In $$\forall x\,(Human(x) \rightarrow Mortal(x))$$ the parentheses mark the scope, and moving them can change the meaning completely.

The order of quantifiers matters just as much. Compare

$$
\forall x\,\exists y\, Loves(x,y)
$$

which says that everyone loves someone, where the person loved may differ for each $$x$$, with

$$
\exists y\,\forall x\, Loves(x,y)
$$

which says that there is one person whom everyone loves. The symbols are the same; only the order differs, and the claims are very different. Natural language often hides this choice. "Every student read a book" can mean that each student read some book, possibly a different one, or that there is one book every student read. Predicate logic forces us to choose, and formalization exposes the ambiguity.

Order is not a curiosity; mathematics depends on it. A function $$f$$ is continuous at a point $$a$$ when

$$
\forall \varepsilon > 0\;\exists \delta > 0\;\forall x\,\big(\lvert x-a \rvert < \delta \rightarrow \lvert f(x)-f(a) \rvert < \varepsilon\big)
$$

Here $$\delta$$ may depend on $$\varepsilon$$. Moving $$\exists \delta$$ in front of $$\forall \varepsilon$$ would demand a single $$\delta$$ that works for every $$\varepsilon$$, a much stronger and different condition. Such definitions are hard to read at first precisely because the meaning lives in the order. Relations make quantifiers expressive in a way propositional logic cannot match. "Everyone has a parent" becomes $$\forall x\,\exists y\, ParentOf(y,x)$$, a statement no combination of whole-sentence letters could represent.

## Negation and "No"

Quantifiers interact with negation in a regular way. The negation of $$\forall x\, P(x)$$ is equivalent to

$$
\exists x\, \neg P(x)
$$

"not everything is $$P$$" means the same as "something is not $$P$$". Similarly,

$$
\neg \exists x\,P(x)
$$

is equivalent to

$$
\forall x\,\neg P(x)
$$

"nothing is $$P$$" means "everything is not $$P$$". These equivalences are basic tools, and they also explain how "no" works. "No cats are reptiles" can be written as

$$
\forall x\,(Cat(x) \rightarrow \neg Reptile(x))
$$

or, equivalently, as

$$
\neg \exists x\,(Cat(x) \land Reptile(x))
$$

Different formulas can express the same logical content.

## Existence, Identity and Uniqueness

Predicate logic separates naming something from claiming that it exists. A constant is assumed to refer, but existence itself is asserted with $$\exists$$. This is exactly what Russell's analysis of "the present king of France" relied on: a grammatical phrase does not guarantee a referent.

Adding the identity symbol $$=$$ lets the language state that two terms pick out the same object, as in $$x = y$$, and this makes uniqueness expressible. "There is exactly one king" becomes

$$
\exists x\,(King(x) \land \forall y\,(King(y) \rightarrow y=x))
$$

There is a king, and anything that is a king is that one. A two-word phrase in English turns out to contain both an existence claim and a uniqueness claim, which is the formal core of Russell's theory of descriptions.

## Binding Beyond Logic

The idea of binding a variable within a scope appears well beyond logic. Programming languages bind names to values within blocks and functions, and the lambda calculus, introduced by Alonzo Church in the 1930s, is built entirely on binding. Natural language binds pronouns to the expressions they depend on, as in "every farmer feeds his dog". Database queries are full of quantifier structure: "find every customer who has at least one unpaid invoice" asks for each customer for whom there exists an invoice with certain properties, and SQL expresses that "there exists" directly with its EXISTS keyword. Scientific laws are typically universal in form, saying that every object of a certain type under certain conditions has a certain property, and experiments test such claims one instance at a time.

Variables make expressions general, and quantifiers decide how far a claim reaches: to all, some, none or exactly one thing. With them, ordinary sentences can be turned into explicit structure whose consequences can be checked. Once a formal language is this precise, it becomes possible to build whole systems of reasoning inside it, in which some statements are taken as starting points and others are derived from them: axioms, theorems and proofs.
