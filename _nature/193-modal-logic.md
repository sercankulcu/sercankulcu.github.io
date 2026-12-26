---
title: 'Modal Logic'
date: 2025-12-21
description: "Box and diamond, Kripke frames and the systems K, T, S4 and S5 are explained, along with provability logic, de dicto and de re readings and what worlds are."
permalink: /nature/193-modal-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 193
tags:
   - modal-logic
   - necessity
   - possibility
   - possible-worlds
---

Classical propositional logic asks only whether a proposition is true or false. Modal logic asks a further question: is it necessarily true, or only possibly true? [The previous piece](/nature/192-necessity-and-possibility/) looked at the ideas of necessity and possibility themselves, the different kinds of necessity, Kripke's necessary identities and counterfactuals. This piece is about the machinery: the operators, the axioms, and the way different axioms produce different logics.

## Operators and Possible Worlds

Modal logic adds two operators to ordinary logic. Necessity is written

$$
\Box P
$$

and possibility is written

$$
\Diamond P
$$

read as "necessarily P" and "possibly P". In standard systems each can be defined from the other:

$$
\Diamond P \equiv \neg \Box \neg P
$$

$$
\Box P \equiv \neg \Diamond \neg P
$$

Something is possible exactly when its negation is not necessary. This duality mirrors the one between "for all" and "there exists" in predicate logic, and the resemblance is not an accident.

The standard semantics, given its lasting form by Saul Kripke in papers from 1959 and 1963 after related work by Arthur Prior, Jaakko Hintikka, Stig Kanger and others, interprets the operators with possible worlds. A **Kripke frame** is a set of worlds together with an **accessibility relation** saying which worlds count as alternatives from a given world. A model adds a truth assignment at each world. Then $$\Box P$$ is true at a world when P is true in every world accessible from it, and $$\Diamond P$$ is true when P is true in at least one accessible world. Modal truth therefore depends on two things at once: what is true locally, and how the worlds are connected. The quantifier analogy is now visible. Box is a universal quantifier over accessible worlds, and diamond is an existential one.

## From K to S5

The logical systems themselves are older than this semantics. C. I. Lewis began criticising the "material implication" of Russell and Whitehead in 1912 and proposed a stricter kind of implication, and his book *Symbolic Logic* with C. H. Langford (1932) listed the systems S1 to S5. Kripke's achievement was to show that S4, S5 and many other systems match simple conditions on the accessibility relation.

The weakest normal modal logic is **K**, named after Kripke. It contains classical logic, the distribution axiom

$$
\Box(P \rightarrow Q) \rightarrow (\Box P \rightarrow \Box Q)
$$

and the necessitation rule: if P is a theorem, then $$\Box P$$ is a theorem. K holds in every Kripke frame, whatever the accessibility relation looks like. That is its strength and its weakness. It assumes almost nothing, so it proves almost nothing about necessity. It does not even prove that necessary things are true.

A small countermodel shows why. Take a world w that does not access itself and accesses only one other world v. Let P be true at v and false at w. Then $$\Box P$$ is true at w, because P holds in every world w can see, yet P itself is false at w. To rule this out, system **T** adds

$$
\Box P \rightarrow P
$$

and this axiom holds exactly in frames where accessibility is reflexive: every world accesses itself. If something is necessary, it is then true in the current world.

**S4** adds

$$
\Box P \rightarrow \Box\Box P
$$

which corresponds to transitive accessibility on top of reflexivity. If w sees v and v sees u, then w sees u, so whatever is necessary stays necessary as we move along the relation.

**S5** adds the principle

$$
\Diamond P \rightarrow \Box\Diamond P
$$

If something is possible, then it is necessarily possible. In S5 the accessibility relation is an equivalence relation: reflexive, symmetric and transitive. In practice this means every world in a group sees every other, so the relation can almost be forgotten and necessity simply means "true in all worlds". This is why S5 is the usual choice for strong logical or metaphysical necessity.

Between these sit other useful axioms. The axiom $$\Box P \rightarrow \Diamond P$$, called D, holds when every world can see at least one world; it matters for the logic of obligation, where what is required should also be permitted. The axiom $$P \rightarrow \Box\Diamond P$$, called B, holds when accessibility is symmetric. Each axiom is a short formula, and each matches one geometric property of the frame. This correspondence is the main reason the possible-worlds picture became so successful.

## One Structure, Many Readings

"Necessary" can mean logically necessary, physically necessary, legally required or known to be true. These need different accessibility relations, so modal logic is really a family of systems rather than one theory. If the accessible worlds are those that obey the same physical laws, $$\Box P$$ means that P holds in every physically allowed world, which is weaker than logical necessity. If they include every world consistent with logic, then a contradiction such as

$$
P \land \neg P
$$

is true in none of them and so is not logically possible in classical semantics. Metaphysical possibility, which asks what could exist given the essences of things, is harder to pin down. Modal logic supplies the structure; metaphysics has to supply the interpretation.

The same machinery can be reused by changing what the worlds and the relation mean. If accessible worlds are future states, the result is temporal logic. If they are the states an agent cannot rule out, the result is epistemic logic. Read $$\Box P$$ as "P is provable in arithmetic" and something remarkable happens: the right logic is neither S4 nor S5 but a system called GL, which adds Löb's axiom

$$
\Box(\Box P \rightarrow P) \rightarrow \Box P
$$

Robert Solovay proved in 1976 that GL captures exactly what Peano arithmetic can prove about its own provability. Notice that GL does not contain T: arithmetic cannot prove of itself that whatever it proves is true, which is one form of Gödel's second incompleteness theorem. The coming pieces return to these questions.

## Quantifiers and Scope

When modal operators meet quantifiers, scope becomes important. Consider "Necessarily, the president is a citizen." This may be a claim about the role: whoever holds the office must be a citizen. Compare "The president is necessarily a citizen," which sounds like a claim about one particular person. The first reading is **de dicto** modality, about a statement; the second is **de re** modality, about a thing. The difference shows up clearly in symbols. Compare

$$
\Box \exists x\, P(x)
$$

with

$$
\exists x\, \Box P(x)
$$

The first says that necessarily there exists something that is P, perhaps a different thing in each world. The second says that there is one particular thing that is P in every world. These are not equivalent.

Quantified modal logic raises harder questions. Do the same objects exist in every possible world? Can one object have different properties in different worlds, and what makes it the same object? Ruth Barcan Marcus studied these questions in the 1940s, and the formula named after her, $$\Diamond \exists x\, P(x) \rightarrow \exists x\, \Diamond P(x)$$, holds only if no world contains objects missing from the worlds that can see it. Whether to accept it depends on whether one thinks there could have been things that do not actually exist. Kripke's rigid designators, names that pick out the same object in every world where it exists, belong to this same area; they explain why a true identity

$$
a=b
$$

between two rigid names holds necessarily even when it was discovered by observation, while a description such as "the tallest person in the room" can pick out different people in different worlds.

## What Possible Worlds Are

The formal semantics does not say what possible worlds really are. David Lewis defended the strong view that they are concrete universes, as real as ours but causally isolated from it. Few philosophers accept this, though it made modal talk very systematic. Actualists treat worlds instead as descriptions, abstract structures or ways reality could have been. The logic works the same under each view. One thing every view tries to avoid is **modal collapse**, where everything true turns out to be necessary and the difference between actual, possible and necessary disappears.

Modal reasoning is also practical. An agent planning its next move reasons that if it chooses A, outcome X is possible, and if it chooses B, outcome Y is possible; planning means comparing worlds that have not happened. Computer scientists verifying a system ask modal questions too: is something always true, is something eventually true, is some state reachable at all? Possible-world semantics turns all of these into questions about the shape of a relation between states, and different shapes give different notions of necessity. When the worlds are moments in time and the relation is "comes later than", necessity becomes "always from now on". The formalism stays the same; only our reading of the relation has changed.
