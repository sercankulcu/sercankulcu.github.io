---
title: 'How Machines Represent Knowledge'
date: 2026-03-18
description: "Logic, semantic networks, ontologies, knowledge graphs, Bayesian networks and embeddings each expose some structure and hide the rest, shaping inference."
permalink: /nature/280-how-machines-represent-knowledge/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 280
tags:
   - knowledge-representation
   - artificial-intelligence
   - symbols
   - ontology
   - reasoning
---

An intelligent system must do more than store data. It has to represent objects, properties, relations, events and rules in a form it can actually use. A list of a million facts is not much use if the system cannot connect them, draw conclusions from them or apply them in the right context. So the question is not only what a system knows, but how that knowledge is structured. This is the problem of **knowledge representation**, and the answer chosen for it decides much of what a system can and cannot do.

A representation lets one thing stand for another. A machine might represent Paris as a symbol in a logical formula, as a record in a database or as a list of numbers in a neural network. Each choice makes some operations easy and others hard. The history of AI can be read as a series of experiments with these choices.

## Symbols, Rules and Graphs

Classical AI used explicit symbols. A fact such as

```text
CITY(Paris)
CAPITAL_OF(Paris, France)
```

uses discrete symbols with clearly stated relations. This connects AI directly to formal logic. Predicates express properties and relations, as in $$Bird(Tweety)$$ or $$LivesIn(Alice, Istanbul)$$, and a **knowledge base** collects such facts together with rules and definitions. Rules are what make knowledge active. Given the rule

$$
Human(x)\rightarrow Mortal(x)
$$

and the fact

$$
Human(Socrates)
$$

a reasoning engine can derive

$$
Mortal(Socrates)
$$

without anyone writing that conclusion down. This kind of knowledge is declarative: it states what is true, such as "Paris is the capital of France". Procedural knowledge, by contrast, is knowing how to do something, like an algorithm for sorting a list. AI systems use both, and much of the early debate in the field was about which should come first.

A different style organised knowledge as a graph. In a **semantic network**, an idea developed by Ross Quillian in the 1960s, concepts are nodes and relations are labelled edges:

```text
Canary --is-a--> Bird
Bird --is-a--> Animal
Bird --has--> Wings
```

The great advantage is inheritance. The network never needs to say that canaries have wings, because the system can follow the links and infer it. In 1969 Allan Collins and Quillian even found that people take slightly longer to confirm "a canary has skin" than "a canary can sing", as if they too were following links up a hierarchy. Inheritance has a weakness, though: exceptions. Birds normally fly, but penguins do not, so a usable system needs defaults that can be overridden. In the 1970s Marvin Minsky's **frames** grouped expected properties into slots with default values, so a "car" frame has slots for engine, wheels and owner. Roger Schank and Robert Abelson's **scripts** described typical sequences of events, such as entering a restaurant, ordering, eating and paying, which helped programs fill in what a story leaves unsaid. Both ideas grew into a wider programme of [frames and conceptual dependency](/nature/281-frames-and-conceptual-dependency/).

Modern descendants of these ideas are everywhere. An **ontology** formally specifies the kinds of entities in a domain and how they relate. It separates classes such as Dog from instances such as Fido, and arranges subclasses in a taxonomy, so that $$Labrador \subseteq Dog$$. Many ontology languages rest on **description logics**, which are designed to balance expressive power against the cost of automated reasoning. The Semantic Web standards of the World Wide Web Consortium, RDF (1999) and OWL (2004), were built to make such relationships machine-readable across the web. RDF expresses every statement as a triple of subject, predicate and object:

```text
Paris --capitalOf--> France
```

Large collections of such triples form **knowledge graphs** of people, organisations, places and events. Google introduced its Knowledge Graph in 2012 to power the fact panels beside search results, and Wikidata plays a similar role as an open project. One practical difficulty is entity resolution: deciding that "IBM" and "International Business Machines" are the same company. Identity, it turns out, is itself a representation problem.

## What Is Missing, Uncertain or Changing

Every knowledge base is incomplete, and it matters how a system treats what it does not know. Under the **closed-world assumption**, used by most ordinary databases, anything not recorded is taken to be false. If a flight is not in the airline's timetable, it does not exist. Under the **open-world assumption**, used on the Semantic Web, missing information is simply unknown. The difference between "not known to be true" and "known to be false" changes which conclusions are allowed, and confusing them produces confident errors.

Real knowledge is also rarely certain. A forecast that says there is a 70 per cent chance of rain cannot be expressed in plain true-or-false logic. A **Bayesian network** represents probabilistic dependencies among variables as a graph. If rain makes a wet road more likely, then observing a wet road raises the probability of rain, and the network updates its beliefs as evidence arrives. Hidden Markov models and dynamic Bayesian networks extend this to processes that change over time, such as speech. Fuzzy logic, introduced by Lotfi Zadeh in 1965, handles a different kind of uncertainty: vagueness. Someone can be tall to a degree, without a sharp line between tall and not tall. Case-based reasoning drops general rules altogether and stores past examples, solving a new problem by finding a similar old one, much as an experienced mechanic or doctor often does.

Facts also change. Someone may live in Ankara in 2020 and in Istanbul in 2026, so a knowledge base needs time stamps or a theory of time. Events are harder still, because they have participants, causes and consequences, which motivated theories such as Schank's conceptual dependency. And intelligent systems need more than associations. They need to know what causes what. Causal graphs and structural models, developed especially by Judea Pearl, represent what would happen under an intervention, and so they support counterfactual questions such as "what would have happened if X had not occurred?", which correlations alone cannot answer.

Finally, stored knowledge can simply be wrong. A good system records where each fact came from and how confident it is, and it can revise itself. When new evidence contradicts old beliefs, it must decide what to retract and what to keep, the problem of **belief revision**. Truth maintenance systems, introduced by Jon Doyle in 1979, track which conclusions depend on which assumptions, so that withdrawing one assumption automatically withdraws everything that rested on it alone.

## Knowledge as Geometry

Modern neural networks represent knowledge in a completely different way. A concept is not stored as one symbol but spread across hundreds or thousands of numbers, a **distributed representation**. An **embedding** maps words, images or other items to vectors, so that related items lie close together: "doctor" ends up nearer to "hospital" than to "volcano". In the word2vec model of 2013, even some relations appeared as directions, so that the vector for "king" minus "man" plus "woman" landed near "queen". Meaning shows up as distance, direction and clustering. These representations are latent: the model uses them, but humans usually cannot say what any single dimension means. The knowledge is usable without being explicit.

Each style has its strengths. Symbolic systems are interpretable and compositional: you can read the rules, combine them and trace a conclusion back to the rule, fact and inference that produced it. That is why expert systems could explain themselves. Distributed systems learn from data at enormous scale, tolerate noise and generalise to cases nobody wrote down, but they are harder to inspect and control. Neither is better in general. **Neuro-symbolic AI** tries to combine neural learning with explicit structure, and many modern systems already do so informally, for example by letting a language model query a knowledge graph or a database.

The choice matters because representation determines reasoning. A relation buried in a sentence of text is harder to reason over formally than the same relation stored as a predicate. A poor encoding makes a search space explode, while a good one can make the same problem easy. Knowledge representation and problem solving cannot really be separated.

## The Hardest Knowledge

The most difficult knowledge to represent is the most ordinary: unsupported objects fall, containers hold things, people have goals and get tired. Humans never learn these facts explicitly, yet nearly every sentence depends on them. In 1984 Douglas Lenat began the Cyc project to write such common sense down by hand, and decades later it held millions of assertions. Cyc showed both how ambitious the goal is and how hard it is to hand-encode everyday knowledge. The same difficulty, the knowledge acquisition bottleneck, limited expert systems, since experts know far more than they can easily state. Modern systems learn representations from data instead, which gains scale but loses some explicitness and control.

Learning from text raises the **symbol-grounding problem**, named by Stevan Harnad in 1990. A symbol such as "apple" must connect somehow to perception, action and real apples; otherwise its meaning consists only of its relations to other symbols. Models trained on text, images and audio together can link concepts across modalities, which may improve grounding, but that does not automatically settle the philosophical question of meaning.

Representation is also never neutral. To represent a domain is to commit to certain entities and distinctions; a database schema quietly declares which categories matter. Knowledge structures can carry omissions, stereotypes and historical inequalities, and what categories exist shapes what conclusions can be drawn. Choosing the level of detail is part of the same commitment. Should a system think in terms of "car", "vehicle" or "metal object"? Too much detail wastes computation and too little loses meaning, and the right level depends on the task and the context.

A useful representation, then, does more than store facts. It shapes what can be inferred, what is expected to happen and which actions make sense. Symbols, graphs, probabilities and vectors each make some structure visible and hide the rest, and there is no view from nowhere. How a machine represents knowledge decides, to a large degree, what kind of intelligence it can have.
