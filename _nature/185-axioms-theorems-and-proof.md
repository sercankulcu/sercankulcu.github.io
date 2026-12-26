---
title: 'Axioms, Theorems, and Proof'
date: 2025-12-13
description: "Euclid, non-Euclidean geometry and the continuum hypothesis show what axioms are, before kinds of proof and machine-checked proofs are described."
permalink: /nature/185-axioms-theorems-and-proof/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 185
tags:
   - axioms
   - proof
   - mathematics
   - formal-systems
---

Mathematics does not usually begin from nothing. It begins from assumptions. A few statements are accepted as starting points, rules of inference are applied to them, and new statements are derived. The starting points are called axioms, the derived statements are theorems, and the chains of reasoning that connect them are proofs. Together these three ideas form the architecture of formal reasoning, and almost everything else in this chapter depends on them.

## Axioms and the Worlds They Define

An **axiom** is a statement accepted as a starting point within a formal system. It is not proved inside that system from earlier statements; it is where derivation begins. Calling something an axiom does not mean "this is obviously true in every possible sense". It means something more modest: within this system, we start here. Different systems can choose different axioms, and they will then prove different things.

Euclid's *Elements*, written around 300 BCE, is the classic example. From a short list of definitions, common notions and five postulates, Euclid derived hundreds of geometric results. For more than two thousand years the book was the model of what a proof should look like: a small set of assumptions generating a large and reliable theory.

The fifth postulate, the parallel postulate, never looked as simple as the others. For centuries mathematicians tried to derive it from the first four and failed. In the nineteenth century Nikolai Lobachevsky (1829) and János Bolyai (1832), with Gauss working privately along the same lines, replaced it and developed a different geometry, now called hyperbolic geometry, without meeting any contradiction. Eugenio Beltrami's models of 1868 made it clear that this geometry is as consistent as Euclid's own. Bernhard Riemann's work in the 1850s led to elliptic geometry, where there are no parallel lines at all. The lesson was striking. The parallel postulate is *independent* of the other axioms: neither it nor its negation follows from them. An axiom, in this sense, can define a whole mathematical world.

The same thing happened later in set theory. Kurt Gödel showed in 1940 that the continuum hypothesis cannot be disproved from the standard axioms of set theory (ZFC), provided those axioms are consistent, and Paul Cohen showed in 1963 that it cannot be proved from them either. Change the axioms and you change the theorems; a statement can be provable in one system and unprovable in another. Mathematical truth therefore has to be stated carefully, relative to an axiom system and its models.

## Theorems, Lemmas and Proofs

A **theorem** is a statement proved from axioms, definitions and earlier theorems using accepted inference rules. It is not merely believed; it is derivable. A **lemma** is a theorem used mainly as a step toward another theorem, and a **corollary** is one that follows quickly from a theorem already proved. These labels describe the role a result plays in an exposition, not its logical strength. A lemma is no weaker than a theorem because of its name.

Definitions matter as much as axioms. A definition does not report a fact about the world; it fixes meaning within a context. "An even integer is an integer divisible by 2" creates the vocabulary that later proofs will use.

A **proof** is a finite sequence of steps leading from accepted premises to a conclusion, where each step is justified by a definition, an axiom, an inference rule or a previously proved result. This is what separates a proof from a persuasive explanation. An argument can feel convincing and still contain a gap; a proof must meet explicit standards, and every inference in it must be checkable. The goal is not just confidence but necessity relative to the assumptions. Proof turns intuition into an accountable structure.

## Kinds of Proof

The simplest kind is the **direct proof**, which starts from the assumptions and works straight toward the conclusion. To show that the sum of two even integers is even, let $$a=2m$$ and $$b=2n$$. Then

$$
a+b=2m+2n=2(m+n)
$$

so the sum is twice an integer, and therefore even.

In a **proof by contradiction**, we assume the negation of what we want to prove and show that this assumption leads to a contradiction. The classic example is the irrationality of $$\sqrt{2}$$. Suppose

$$
\sqrt{2}=\frac{p}{q}
$$

with the fraction in lowest terms. Squaring gives $$p^2=2q^2$$, so $$p^2$$ is even and hence $$p$$ is even. Writing $$p=2k$$ gives $$q^2=2k^2$$, so $$q$$ is even too. But then the fraction was not in lowest terms after all, which contradicts the assumption. Therefore $$\sqrt{2}$$ is irrational. The method is powerful, but when it is used to prove a positive claim, such as that some object exists, it relies on a principle of classical logic that not everyone accepts, as we will see below.

A **contrapositive proof** uses the fact that, in classical logic, $$P \rightarrow Q$$ is equivalent to $$\neg Q \rightarrow \neg P$$. Sometimes the second form is much easier to prove. For example, to show "if $$n^2$$ is even, then $$n$$ is even", it is simpler to show that if $$n$$ is odd, then $$n^2$$ is odd.

**Mathematical induction** proves a statement for all natural numbers in two steps: prove a base case, then prove that whenever the statement holds for $$n$$ it also holds for $$n+1$$. Despite its name, it is a deductive method and has nothing to do with empirical induction, where we generalise from observed cases. The same idea extends to recursively defined objects such as trees, lists or logical formulas. In **structural induction** we prove the property for the basic structures and show that every way of building a larger structure preserves it. Recursion and proof mirror one another.

Finally, proofs of existence come in two styles. A **constructive proof** shows that an object exists by building one. A **nonconstructive proof** shows that it must exist without saying which one it is. A well-known example: there exist irrational numbers $$a$$ and $$b$$ such that $$a^b$$ is rational. Consider $$\sqrt{2}^{\sqrt{2}}$$. If it is rational, we are done. If it is irrational, take $$a=\sqrt{2}^{\sqrt{2}}$$ and $$b=\sqrt{2}$$; then $$a^b=\sqrt{2}^2=2$$. Either way the claim holds, but the proof does not tell us which case is true. Classical mathematics accepts this argument because it uses the law of excluded middle freely. Intuitionistic mathematics, following L. E. J. Brouwer, restricts that law and asks for a construction. Here logic and philosophy meet inside everyday proof practice.

## Proofs and Machines

Informal proofs can quietly rely on assumptions nobody wrote down. Formalisation exposes them, and this is one reason proof assistants such as Lean, Coq (renamed Rocq in 2025) and Isabelle have become important. In these systems a proof is written in a machine-checkable form, and the computer verifies that each step follows from the accepted rules. Georges Gonthier's team, for instance, completed a fully formal Coq proof of the four colour theorem in 2005, and the Flyspeck project finished a formal proof of the Kepler conjecture in 2014. Mathematical rigour becomes, in a literal sense, computational.

Automated theorem provers go a step further: given axioms and a conjecture, they search for a derivation on their own. This links logic directly to artificial intelligence, but it also shows an important asymmetry. Checking a proof is usually easy; finding one can be very hard, even when a short proof exists. A system may know how to verify a proof without knowing how to discover one efficiently.

A fully formal proof may contain thousands of tiny steps, while a human proof compresses them into a few conceptual moves. Both describe the same derivation at different levels of detail. Humans value insight, structure and elegance; machines value explicit validity. This difference raises a real question about what proofs are for. A proof is a kind of compression: a few lines can establish a statement about infinitely many numbers without checking any of them one by one. Yet a proof can be valid without being illuminating. A long machine-generated proof may settle a question while leaving people with little understanding of why the answer is what it is. Mathematics values both proof and explanation, and they are not always the same thing.

One more property should be required of any formal system: **consistency**. A consistent system never proves both $$P$$ and $$\neg P$$ for the same proposition. In classical logic, an inconsistent system proves everything, so consistency is the minimum condition for its theorems to mean anything at all. Axioms give the starting points, inference rules give the permitted moves, and proofs connect them; what we get is not a heap of isolated truths but a structured system of consequences. Whether everything true in such a system can actually be reached by proof is a separate and much harder question.
