---
title: 'Predicate Calculus'
date: 2025-12-31
description: "First-order logic adds objects, predicates and quantifiers; Gödel's completeness, compactness, nonstandard models and Skolem's paradox show what axioms can fix."
permalink: /nature/203-predicate-calculus/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 203
tags:
   - predicate-logic
   - first-order-logic
   - quantifiers
   - models
   - formal-systems
---

Propositional logic treats whole statements as atoms. That is useful, and it is also limiting. Take the oldest example in logic: all humans are mortal; Socrates is human; therefore Socrates is mortal. In propositional logic these are three unrelated letters, $$P$$, $$Q$$ and $$R$$, and nothing connects them. The argument is obviously valid, but its validity lives inside the sentences, in the way "human" and "mortal" are shared between them. To see it, logic has to talk about objects, properties, relations and quantities such as "all" and "some". This is the job of **predicate calculus**, and its most important form is **first-order logic**. Frege worked out the logic of quantifiers in 1879, and the first-order part was separated from it and given its modern shape in the 1910s and 1920s.

## The language

First-order logic adds several kinds of symbols to the connectives of propositional logic. **Constants** such as $$a,\ b,\ c$$, or more suggestively $$Socrates$$, name particular objects. **Variables** such as $$x,\ y,\ z$$ range over objects and make general statements possible. **Function symbols** map objects to objects: $$FatherOf(x)$$ or $$x+1$$. Constants, variables and function applications together form **terms**, expressions that refer to an object; $$FatherOf(Socrates)$$ is a term, and so is $$x+1$$.

**Predicates** are different from functions because they produce truth values, not objects. A one-place predicate expresses a property, as in $$Human(x)$$; a two-place predicate expresses a relation, as in $$Loves(x,y)$$. Applying a predicate to terms gives an atomic formula, such as $$Human(Socrates)$$ or $$GreaterThan(x,y)$$, and complex formulas are built from these with connectives and quantifiers.

The two quantifiers are the heart of the system. The universal quantifier $$\forall$$ means "for all", and the existential quantifier $$\exists$$ means "there exists". "All humans are mortal" becomes

$$
\forall x\,(Human(x)\rightarrow Mortal(x))
$$

which says that for every object $$x$$, if $$x$$ is human then $$x$$ is mortal. "Some humans are philosophers" becomes

$$
\exists x\,(Human(x)\land Philosopher(x))
$$

which says that at least one object has both properties. Notice that the universal statement uses $$\rightarrow$$ and the existential one uses $$\land$$. Swapping them is a classic beginner's error: $$\exists x\,(Human(x)\rightarrow Philosopher(x))$$ is true as soon as there is any non-human object at all.

A variable governed by a quantifier is **bound**; in $$\forall x\,Human(x)$$ the $$x$$ is bound. In $$Human(x)$$ alone it is **free**, and the formula has no truth value until we say which object $$x$$ stands for. The order of quantifiers also matters a great deal. Compare

$$
\forall x\,\exists y\,Loves(x,y)
$$

with

$$
\exists y\,\forall x\,Loves(x,y)
$$

The first says that everyone loves someone, possibly a different person each time. The second says that there is one person whom everyone loves. The same symbols in a different order make a much stronger claim. The same distinction separates continuity from uniform continuity in analysis, which is one reason students find those definitions hard.

## Models, truth and proof

Formulas are only strings of symbols until we interpret them. A **model** supplies a **domain of discourse**, the collection of objects the variables range over, such as the natural numbers, the people in a city, or the planets. It also assigns meanings to the symbols: $$Socrates$$ to a particular person, $$Human$$ to a subset of the domain, $$Loves$$ to a set of pairs. A formula can be true in one model and false in another. $$\forall x\,\exists y\,(y > x)$$ is true about the natural numbers and false about the set $$\{1, 2, 3\}$$.

When a model $$\mathcal{M}$$ makes a formula $$\varphi$$ true, we say it **satisfies** it and write

$$
\mathcal{M}\models \varphi
$$

A formula is **logically valid** if it is true in every model, which is much stronger than being true in the one interpretation we have in mind. And if every model of a set of premises $$\Gamma$$ also satisfies $$\varphi$$, then $$\varphi$$ is a semantic consequence of $$\Gamma$$:

$$
\Gamma \models \varphi
$$

On the other side stands proof. A formal proof system gives a purely syntactic notion of derivability, written

$$
\Gamma \vdash \varphi
$$

The same question we asked for propositional logic returns: do $$\models$$ and $$\vdash$$ agree? In his 1929 doctoral thesis, Kurt Gödel showed that they do. His **completeness theorem** says that if

$$
\Gamma \models \varphi
$$

then

$$
\Gamma \vdash \varphi
$$

Every consequence that holds in all models can be reached by a formal proof. This sounds as if it conflicts with Gödel's more famous incompleteness theorems of 1931, but the two results are about different things. Completeness concerns logical consequence, what follows in every model of the premises. Incompleteness concerns particular theories, such as arithmetic, and says that some statements are true in the intended model, the ordinary natural numbers, without following from the axioms, because they fail in some other, unintended model.

Completeness does not make first-order logic decidable. In 1936 Alonzo Church and Alan Turing independently showed that no algorithm can decide, for every first-order formula, whether it is valid. If a formula is valid, a systematic search will eventually find its proof; if it is not, the search may run forever.

## Surprising theorems about models

Two further results show how much, and how little, first-order axioms can control. The **compactness theorem** says that if every finite subset of a set of sentences has a model, then the whole set has a model. Its consequences are striking. Take all the true sentences of arithmetic, add a new constant $$c$$, and add the infinitely many sentences $$c > 0$$, $$c > 1$$, $$c > 2$$, and so on. Any finite part of this collection mentions only finitely many numbers, so it can be satisfied by letting $$c$$ be a large enough ordinary number. By compactness the whole collection has a model, and in that model $$c$$ is larger than every standard natural number. This is a **nonstandard model** of arithmetic. From the inside it obeys every first-order truth about numbers, yet it contains elements beyond $$0, 1, 2, \ldots$$. Thoralf Skolem first constructed such models in 1934.

The **Löwenheim–Skolem theorem**, which goes back to Leopold Löwenheim in 1915 and Skolem in 1920 and was later extended upwards by Alfred Tarski, adds that a first-order theory with an infinite model in a countable language has models of every infinite size. In particular, the axioms of set theory, which prove that uncountable sets exist, have a countable model if they have any model at all. This is the **Skolem paradox**. It is not a contradiction: inside the countable model, the function that would count a "large" set is simply missing. But it shows that first-order axioms cannot pin down the size of their own domain.

So first-order theories of infinite structures are never **categorical**: their models are not all isomorphic, not even the models of arithmetic, where we might hope for exactly one. A gap opens between formal axioms and the interpretation we intend.

## Expressive power and its price

First-order logic can express a huge range of mathematics, including arithmetic, algebra and graph theory, and with set theory nearly all of it. Still, some natural properties are out of reach. No first-order sentence is true exactly in the finite structures, and on finite graphs no first-order formula expresses "there is a path from $$x$$ to $$y$$" for paths of any length. This limitation matters in database theory, and it is one reason the SQL standard added recursive queries in 1999.

**Second-order logic** removes these limits by letting quantifiers range over properties, relations and sets. With it, the natural numbers can be described up to isomorphism. But the price is high: under standard semantics there is no sound and complete proof system for second-order logic, so the elegant agreement between $$\models$$ and $$\vdash$$ is lost. More expressive systems can describe more, but they may give up effective axiomatisation, completeness or decidability. Every formalisation is a trade-off.

First-order logic also became practical. Edgar Codd's relational model of 1970 based databases on it directly, and a query such as "find every student $$x$$ for whom there exists a course $$y$$ with these properties" is a first-order formula evaluated over a finite model. Knowledge representation in artificial intelligence has long used predicates, relations and quantifiers to store structured facts, though full first-order inference quickly becomes expensive. In all these uses, the gain over propositional logic is the same: the inside of a statement, its objects and its "all" and "some", is finally visible to formal rules. Logic, however, is about truth, and computation is also about applying functions, which raises the question of whether computation itself has an equally simple formal core.
