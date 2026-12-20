---
title: 'Information and Entropy'
date: 2025-11-04
description: "Clausius, Boltzmann and Gibbs entropy are compared with Shannon's, then linked through Maxwell's demon, Landauer's erasure cost and black hole entropy."
permalink: /nature/146-information-and-entropy/
chapter: 8
chapter_title: 'Information and Representation'
order: 146
tags:
   - entropy
   - information
   - thermodynamics
   - shannon-information
   - physics
---

The word **entropy** appears in two major branches of science. Thermodynamics uses it to describe physical systems; information theory uses it to describe uncertainty in probability distributions. The equations look strikingly similar, but similarity is not identity. To see what really connects the two, we have to keep the levels separate and then look carefully at where they meet.

## Two Entropies

Rudolf Clausius introduced entropy in 1865 as a quantity tied to heat and irreversibility. For a reversible transfer of heat at temperature $$T$$,

$$
dS=\frac{\delta Q_{\text{rev}}}{T}
$$

This is a physical state function with units of energy per temperature. Ludwig Boltzmann later linked it to the microscopic world with the relation engraved on his tombstone in Vienna:

$$
S=k_B\ln \Omega
$$

where $$k_B$$ is Boltzmann's constant and $$\Omega$$ is the number of microscopic arrangements, or microstates, compatible with the system's macroscopic state. A **macrostate** is described by a few quantities such as pressure, volume and temperature; a huge number of molecular arrangements can realise the same one. The more arrangements there are, the higher the entropy.

A table covered in coins makes the idea concrete. The description "about half heads, half tails" is satisfied by an enormous number of individual arrangements, while "all heads" is satisfied by exactly one. If the coins are shaken at random, the first kind of state is overwhelmingly more likely. This is also why calling entropy "disorder" is only a rough metaphor. Entropy is more precisely about multiplicity, probability and the microscopic detail that a macroscopic description leaves unspecified.

Josiah Willard Gibbs generalised Boltzmann's formula to cases where microstates have different probabilities:

$$
S=-k_B\sum_i p_i\ln p_i
$$

Shannon's entropy, introduced in 1948, has the same form:

$$
H=-\sum_i p_i\log p_i
$$

The constant $$k_B$$ gives the thermodynamic version physical units, and the choice of logarithm base only changes the unit. The resemblance is not an accident. Both theories ask about a probability distribution over alternatives. Information theory asks which message was sent; statistical mechanics asks which microstate the system is in. Uncertainty over possibilities leads naturally to logarithmic measures in both cases. On this view, thermodynamic entropy measures how much information about the microscopic details is missing once we know only the macrostate. Edwin Jaynes developed statistical mechanics along exactly these lines in 1957. The bridge is real, but it depends on a physical model: thermodynamic entropy is not just a person's private ignorance, because it is fixed by the system's energy, volume and composition.

## The Second Law and the Arrow of Time

The second law of thermodynamics says that the entropy of an isolated system does not spontaneously decrease. Cream poured into coffee spreads until it is evenly mixed, because mixed arrangements vastly outnumber separated ones, and it never spontaneously separates again. Heat flows from hot to cold; broken eggs do not reassemble.

This raises a famous puzzle. The microscopic laws of physics are, to a very good approximation, time-reversible, yet macroscopic processes clearly are not. Statistical mechanics explains most of the asymmetry through overwhelming combinatorial probability together with a special starting condition: the universe began in a state of remarkably low entropy. Why it did so remains one of the deep open questions in cosmology.

Does rising entropy mean that information is destroyed? Not necessarily. Under reversible microscopic dynamics, the details of the original state survive in subtle correlations among molecules. What is lost is practical access to them. A coarse-grained description becomes less informative, even though the fine-grained state still encodes the past.

## Maxwell's Demon and the Cost of Forgetting

The link between information and thermodynamics became concrete through a thought experiment. In 1867 James Clerk Maxwell imagined a tiny being that watches molecules at a door between two chambers of gas, letting fast molecules pass one way and slow ones the other. One side would heat up and the other cool down, apparently lowering entropy without any work being done. The demon seems to beat the second law simply by knowing things.

In 1929 Leo Szilard reduced the puzzle to a single molecule in a box. If you know which half of the box the molecule is in, you can insert a partition and let the molecule push a piston, extracting a small amount of work. Information seemed to have thermodynamic value, and Szilard argued that acquiring it must carry a matching entropy cost.

The modern resolution came from computing. In 1961 Rolf Landauer argued that erasing information is what costs energy. Erasing one bit must dissipate at least

$$
k_B T\ln 2
$$

of heat, which at room temperature is about $$3\times10^{-21}$$ joules. Erasure is special because it maps several logical states onto one: both 0 and 1 become 0. The operation is logically irreversible, and since the underlying physics is reversible, the lost distinction has to be dumped into the environment as entropy. In 1982 Charles Bennett applied this to the demon: to keep working, the demon must eventually clear its memory, and the cost of that erasure at least cancels the entropy it seemed to remove. In 2012 a team including Antoine Bérut, Sergio Ciliberto and Eric Lutz measured heat dissipation close to the Landauer limit by erasing a bit stored in the position of a microscopic glass bead.

Landauer's bound is a minimum for erasure, not the actual cost of every operation; today's chips dissipate far more per operation. It does suggest that logical operations which keep all their inputs recoverable could, in principle, be carried out with arbitrarily little dissipation. This is the idea behind reversible computing. More broadly, abstract information can be copied and manipulated on paper for free, but physical information processing always needs matter, energy and time.

The analogy also has limits. A source with high Shannon entropy is hard to compress, while a gas with high thermodynamic entropy has many compatible microstates. The two ideas are closely related, but one cannot casually substitute one for the other without a physical model that connects them.

## Black Holes

Black holes provide the most dramatic meeting point. In 1972 Jacob Bekenstein proposed that a black hole has entropy proportional to the area of its event horizon, not its volume. Stephen Hawking at first resisted the idea, then showed in 1974 that black holes emit thermal radiation, which fixed the constant:

$$
S_{BH}=\frac{k_B c^3 A}{4G\hbar}
$$

This single formula combines gravity ($$G$$), quantum theory ($$\hbar$$), relativity ($$c$$) and thermodynamics ($$k_B$$). Hawking radiation also raised the information paradox: if a black hole evaporates completely into thermal radiation, is information about what fell in lost forever? Most physicists now expect that quantum mechanics preserves information and that it somehow escapes in the radiation, and calculations since 2019 have supported this view, but a full resolution needs a theory of quantum gravity.

Whether entropy depends on what an observer knows remains a subtle question. Some formulations stress coarse-graining and description, others objective microstate counts, and entropy seems to have both epistemic and physical aspects. What the history shows is that a word borrowed for a formula turned into a real connection: bits have to be stored in physical systems, forgetting them has a thermodynamic price, and black-hole physics treats information as something that physical law itself must respect.
