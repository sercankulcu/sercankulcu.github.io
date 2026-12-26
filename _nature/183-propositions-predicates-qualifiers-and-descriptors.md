---
title: 'Propositions, Predicates, Qualifiers, and Descriptors'
date: 2025-12-11
description: "A false claim about mountains higher than Kilimanjaro is taken apart using propositions, predicates, Toulmin's qualifiers and Russell's theory of descriptions."
permalink: /nature/183-propositions-predicates-qualifiers-and-descriptors/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 183
tags:
   - predicate-logic
   - quantifiers
   - logic
---

Take the sentence "Every mountain higher than the tallest mountain in Africa lies in Asia." It sounds like something a geography quiz might accept, and it is false. Seeing why it is false, and seeing it quickly, depends on taking the sentence apart: what it is about, what it says about those things, how many things it covers, and which object the phrase "the tallest mountain in Africa" quietly picks out. This piece names those parts with four words. **Proposition** and **predicate** are standard technical terms. **Qualifier** and **descriptor** are older and plainer words with their own history. Stephen Toulmin used "qualifier" in *The Uses of Argument* (1958) for words like "presumably" and "probably" that set the strength of a claim, and "descriptor" here is short for the **definite descriptions** that Bertrand Russell analysed in 1905. Logicians usually split these two jobs among quantifiers, modal operators and singular terms. I keep the plain words because they show where the technical ideas come from in ordinary speech.

## Propositions: The Unit of Truth

A **proposition** is something that can be true or false. "Snow is white" and "2 + 2 = 5" both express propositions; the second is false, but being false does not stop it from being one. A proposition is also different from the sentence that expresses it: "Snow is white" and the Turkish "Kar beyazdır" are two sentences with one content. Commands such as "Close the door" and questions such as "Is the door closed?" usually express no proposition, because they are not true or false in the same way.

Propositional logic treats whole propositions as units and gives them letters such as $$P$$, $$Q$$ and $$R$$. If $$P$$ stands for "it is raining" and $$Q$$ for "the street is wet", a few connectives build everything else. Negation $$\neg P$$ reverses the truth value. Conjunction $$P \land Q$$ is true only when both parts are. Disjunction $$P \lor Q$$ is read inclusively, true when at least one part is true, although everyday "or" sometimes means "one but not both", as in "soup or salad comes with the meal". The conditional $$P \rightarrow Q$$ reads "if $$P$$, then $$Q$$", in the truth-functional sense discussed in [the piece on validity](/nature/181-validity-and-soundness/), and the biconditional $$P \leftrightarrow Q$$ says that each side is both necessary and sufficient for the other.

The limit of this level is easy to state. For propositional logic, "all humans are mortal", "Socrates is human" and "Socrates is mortal" are three unrelated letters, so it cannot explain why the third follows from the first two. The mountain sentence is in the same position: as a single letter it is just true or false, with no handle for checking which.

## Predicates: Opening Up the Proposition

Predicate logic, introduced by Gottlob Frege in his *Begriffsschrift* of 1879, splits a sentence into objects and what is said of them. "Socrates is mortal" becomes $$Mortal(Socrates)$$, where $$Mortal$$ is the **predicate** and $$Socrates$$ its argument. Predicates differ in their number of places, their **arity**. A one-place predicate such as $$Prime(x)$$ expresses a property; a two-place predicate such as $$ParentOf(x,y)$$ or $$HigherThan(x,y)$$ expresses a relation; $$Between(x,y,z)$$ needs three. Relations do most of the work in real reasoning, and the mountain sentence is built around one of them.

An expression with an unfilled place, such as "$$x$$ is taller than 2 metres", is not yet true or false. It is an **open sentence**, and it becomes a proposition only when a particular object replaces $$x$$ or when a quantifier binds the variable. A predicate can also be true of many things or of nothing. $$Mammal(x)$$ holds for humans, whales and bats, while $$SquareCircle(x)$$ holds of nothing, yet it is perfectly well formed. Ordinary words such as "tall" or "heap" have vague and context-dependent edges, and formal predicates idealize those edges into sharp lines. That is a strength for precision and a weakness for describing language as people actually use it.

## Qualifiers: How Much, How Sure

"All humans are mortal" does not describe any single human; it makes a claim over a whole domain. The words that set this range and strength are qualifiers in the wide sense used here, and in formal logic the clearest of them become **quantifiers**:

$$
\forall x\,(Human(x) \rightarrow Mortal(x)), \qquad \exists x\,(Human(x) \land Philosopher(x)).
$$

The first says that everything that is human is mortal; the second, that at least one human is a philosopher. The difference matters for refutation. A universal claim falls to a single counterexample, while an existential claim can only be refuted by ruling out every object in the domain.

Other qualifiers are harder to formalize. "Necessarily" and "possibly" become modal operators, which belong to modal logic rather than to elementary predicate logic. "Most", "usually" and "roughly" have no counterpart in classical logic at all. "Most" in particular cannot be defined from $$\forall$$ and $$\exists$$; it was one of the examples that led Jon Barwise and Robin Cooper to their 1981 theory of generalized quantifiers. Toulmin's point was practical: in real arguments the qualifier is often the most honest word in the sentence, and dropping it turns a reasonable claim into a false one.

## Descriptors: Picking Out Objects

A descriptor picks out an object by its properties rather than by a name: "the smallest prime number", "the author of *Hamlet*", "the tallest mountain in Africa". Such phrases behave like names, but they carry hidden claims. "The author of *Hamlet*" assumes that someone wrote *Hamlet*, and that only one person did.

Russell made this famous in "On Denoting" (1905). Take "The present king of France is bald." The phrase seems to refer to someone, but France has no king, so what is the sentence about? Russell's answer was that it is not about a strange non-existent object at all. It says three things: there is a present king of France, there is at most one, and that individual is bald. Since the first claim fails, the whole sentence is simply false. The analysis showed that logical form can differ sharply from grammatical form, and it became a model for analytic philosophy. P. F. Strawson replied in 1950 that such a sentence is neither true nor false, because what it presupposes is not the case. The disagreement is still taught, and it shows how much a short noun phrase can contain.

A description also presents its object differently from a name. "The morning star" and "the evening star" pick out the same planet, Venus, through different properties. Frege called this the difference between **sense** and **reference** (1892): two descriptions can share a referent and still present it in different ways. That is why "the morning star is the evening star" was an astronomical discovery and not an empty truth like "Venus is Venus".

## Taking the Mountain Sentence Apart

Now the opening sentence can be checked step by step. The descriptor comes first. In Russell's style, "the tallest mountain in Africa" claims that there is exactly one mountain in Africa higher than every other mountain in Africa. The claim succeeds: it is Kilimanjaro, at about 5,895 metres. Call it $$k$$. The predicates are $$Mountain(x)$$, $$HigherThan(x,y)$$ and $$InAsia(x)$$. The qualifier "every" becomes a universal quantifier, so the whole sentence reads

$$
\forall x\,\big((Mountain(x) \land HigherThan(x,k)) \rightarrow InAsia(x)\big).
$$

Because the claim is universal, one counterexample is enough. Aconcagua in Argentina, at about 6,961 metres, is a mountain, is higher than Kilimanjaro, and is not in Asia. The sentence is false. Nothing in its grammar warned us; the error became visible only when the parts were separated. If the qualifier were changed to "most", the formula above would no longer express it, and Aconcagua alone would no longer refute it. We would need to count mountains, which is a different kind of question.

I find this the most useful thing the vocabulary gives. It does not make sentences more precise by itself, but it tells you what to ask of any claim: which objects it is about, what property or relation it asserts, how far it reaches, and whether the objects it names actually exist. The questions about reach lead directly to the tools that make generality exact, variables and quantifiers.
