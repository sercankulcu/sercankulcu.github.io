---
title: 'Necessity and Possibility'
date: 2025-12-20
description: "Necessary, possible, contingent and impossible truths are distinguished, with Kripke's rigid designators, counterfactuals and two common modal mistakes."
permalink: /nature/192-necessity-and-possibility/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 192
tags:
   - necessity
   - possibility
   - logic
   - possible-worlds
---

Some things are true. Some things could have been true but are not. Some things must be true, and some could not possibly be true. These distinctions concern **modality**, and its two basic notions are necessity and possibility. They take logic beyond the question of what is actually the case. "Istanbul is in Türkiye" is actually true, but we can also ask whether the city could have had a different name, or whether the borders of countries could have developed differently. Actuality is only one of the categories that reasoning needs.

## Four Modal Categories

A proposition is **possible** if it could be true in at least one relevant way things might have been. Before a coin is tossed, "it lands heads" is possible. This does not mean it has a 50% chance; possibility only means that it is not ruled out. A proposition is **necessary** if it could not have been false. Standard examples are $$2+2=4$$ and "no bachelor is married", given the ordinary meaning of the words. A proposition is **contingent** if it is true but could have been false. "Paris is the capital of France" is true, but history could easily have gone differently, so its truth seems contingent. Finally, a proposition is **impossible** if it cannot be true, like "a square circle exists". Impossibility is stronger than falsity, just as necessity is stronger than truth: a false statement may simply happen to fail in the actual world, while an impossible one fails in every way the world could be.

Modal logic writes necessity as $$\Box P$$ and possibility as $$\Diamond P$$, and in standard systems each can be defined from the other:

$$
\Diamond P \equiv \neg \Box \neg P
$$

$$
\Box P \equiv \neg \Diamond \neg P
$$

Something is possible exactly when it is not necessary that it is false. A common way to read these operators uses **possible worlds**, complete ways things might have been, which need not be thought of as other physical universes. $$\Box P$$ is then true when $$P$$ holds in all relevant worlds, and $$\Diamond P$$ when it holds in at least one; an accessibility relation says which worlds count as relevant from a given world. This is the machinery of [modal logic](/nature/193-modal-logic/), but two simple points are enough here. Truth does not imply necessity: "it is raining now" may be true without being necessary, because reality is full of contingent facts. In the other direction, most systems accept that what is necessary is true,

$$
\Box P \rightarrow P
$$

the principle known as axiom T, although some readings of "necessity", such as moral obligation, do not satisfy it.

## Kinds of Necessity

"Necessary" is not one idea. Some statements are **logically necessary**, because denying them violates the laws of logic, such as

$$
P \lor \neg P
$$

in classical logic. Mathematical truths such as

$$
7+5=12
$$

are usually treated as necessary too, true however the world might have been, although philosophers disagree about why. Logicists hoped to reduce mathematics to logic, Kant thought such truths were known a priori yet not merely true by definition, and formalists locate their necessity in the rules of a formal system.

**Physical** or **nomological necessity** is necessity relative to the laws of nature. Given the laws and the initial conditions, some outcomes follow necessarily; nothing can travel faster than light in a vacuum, for instance, if relativity is correct. This is weaker than logical necessity, since there is no contradiction in imagining different laws. Whether the laws themselves could have been different is a further modal question.

Philosophers also speak of **metaphysical necessity**, which depends on the nature of things rather than on logic or physical law. This is the most controversial kind, and much of the modern debate about it comes from one source.

## Kripke and the Necessary A Posteriori

Before the 1970s, many philosophers assumed that three distinctions lined up: necessary truths were known a priori and true by meaning, while contingent truths were known by experience. Saul Kripke challenged this in lectures given at Princeton in 1970 and published as *Naming and Necessity* (1972, expanded as a book in 1980). His central idea was that proper names are **rigid designators**: they refer to the same object in every possible world in which that object exists. A description such as "the brightest object in the evening sky" can pick out different things in different worlds, but the name "Venus" always picks out Venus.

The ancient Greeks called the morning star Phosphorus and the evening star Hesperus, and it was an astronomical discovery that both are the planet Venus. If both names are rigid, then "Hesperus is Phosphorus" says of one object that it is itself, so it is true in every world where Venus exists, and therefore necessary. Yet it was learned by observation, not by thought alone. Kripke argued that the same holds for natural kinds. If "water" rigidly picks out the substance actually found in rivers and rain, and that substance is H₂O, then water is necessarily H₂O, even though chemists had to discover this in the late eighteenth and nineteenth centuries. The result is a class of **necessary a posteriori** truths.

Kripke also argued for the reverse case, the **contingent a priori**. His example was the standard metre bar once kept near Paris. If someone fixes the meaning of "one metre" by saying "one metre is the length of this bar at this time", then they know without measuring that the bar is one metre long. Yet the bar could have been longer or shorter, if it had been heated, for example, while "one metre" would still have meant the length the bar actually has. So the statement is known a priori but contingent. Whether this example works is still debated, but the lesson is widely accepted: how we know something (the epistemic question) and how things could have been (the modal question) are separate dimensions. Being certain of something does not make it necessary, and a necessary truth need not be knowable without evidence.

This view also gives a precise form to the old question of **essential** properties, the properties an object must have to be what it is, as opposed to **accidental** properties it could lack. A person could have had different hair colour, but could not have been a triangle. Kripke went further and suggested that origin is essential: a particular person could not have been born to different parents, because a child of other parents would have been a different person. Logic supplies the tools for asking such questions, but deciding what is essential to a thing is a metaphysical task that logic alone cannot settle.

## Counterfactuals

Much of our everyday modal reasoning concerns things that did not happen. "If I had left earlier, I would have caught the train" is a **counterfactual**: a conditional whose antecedent is false. It cannot be treated as an ordinary material conditional, because a material conditional with a false antecedent is automatically true, which would make "if I had left earlier, I would have missed the train" true as well.

The standard analysis comes from Robert Stalnaker (1968) and David Lewis, whose book *Counterfactuals* appeared in 1973. On Lewis's account, "if A had happened, C would have happened" is true when, among the possible worlds where A is true, those most similar to the actual world are all worlds where C is true. We do not consider bizarre worlds where I left earlier and the train was then cancelled by an earthquake; we hold fixed as much as we can of the actual world and change only what the antecedent requires. Much of the difficulty, of course, lies in saying what makes one world more similar to ours than another.

Counterfactuals are closely tied to causation. Saying that A caused B often implies that if A had not occurred, B would not have occurred, under the relevant conditions. Lewis built a theory of causation on this idea in 1973. It faces well-known difficulties, such as cases of preemption: if two assassins both aim at a victim and the first shot kills him, the first shot caused the death even though, without it, the second would have done so. Still, counterfactual dependence remains central to how scientists, historians and courts think about causes.

The same habit of comparing alternatives underlies planning and science. An agent choosing between two actions imagines the outcome of each, so planning is a kind of reasoning over unrealised futures, and a scientific simulation asks what could happen given certain laws and conditions. Risk analysis depends on keeping possibility and probability apart. Probability assigns weights to possibilities, while modal logic asks whether a possibility exists at all. A catastrophic event may be possible with a probability close to zero, and that difference matters for decisions about safety.

## Two Modal Mistakes

The first common mistake confuses actuality with necessity: "it happened, so it had to happen." The inference is invalid, since events can be actual without being inevitable. A related error has occupied philosophers since Aristotle's discussion of tomorrow's sea battle in *On Interpretation*: from the fact that a statement about the future is already true or false, it seems to follow that the future is fixed.

The second mistake is about scope. "Necessarily, if P then Q" does not imply "if P, then necessarily Q". It is necessarily true that if I know something, it is true; it does not follow that whatever I know is a necessary truth. Medieval logicians called this the difference between the necessity of the consequence and the necessity of the consequent, and it explains how a conditional can be necessary while the facts it connects remain contingent. Modal words interact subtly with conditionals and quantifiers, and many arguments for fatalism and determinism turn out to depend on placing "necessarily" in the wrong part of a sentence. Keeping track of what is, what could be, what must be and what cannot be lets logic describe not only the actual world but the alternatives around it.
