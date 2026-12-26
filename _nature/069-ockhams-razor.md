---
title: "Ockham's Razor"
date: 2025-08-19
description: "Ockham's razor is restated as a ban on unneeded assumptions, with overfitting, the Bayesian Occam factor, the neutrino and dark matter as test cases."
permalink: /nature/069-ockhams-razor/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 69
tags:
   - scientific-method
   - models
   - explanation
   - philosophy-of-science
---

"Choose the simplest explanation." That slogan is often presented as Ockham's razor, and it is too crude. The principle does not say that the simplest idea is always true. Nature can be complicated, a simple theory can be wrong and a complicated one can be correct. The deeper principle is closer to this: **do not multiply assumptions beyond what the evidence requires.** Simplicity matters because unnecessary structure weakens an explanation, but simplicity always has to compete with accuracy, scope and evidence.

## What Ockham Said

William of Ockham (c. 1287–1347) was an English Franciscan philosopher and theologian with a strong preference for ontological economy. The famous Latin line "entities should not be multiplied beyond necessity" does not appear in his surviving works in that form; it seems to have been put into circulation by the Irish Franciscan John Punch in 1639. What Ockham did write, several times, is closer to "plurality should never be posited without necessity." The idea is the same: do not posit more kinds of things than explanation requires.

The difficulty is that simplicity is not one thing. A theory can be simple because it posits fewer entities, has fewer adjustable parameters, uses shorter equations, makes fewer assumptions, is easier to compute or gives the world greater conceptual unity. These measures can disagree, and there is no single universal scale on which to weigh them.

**Ontological simplicity** concerns how many kinds of entity a theory needs. Suppose one theory explains planetary motion with gravity and ordinary matter, and another explains the same observations with gravity, ordinary matter and a separate invisible spirit assigned to each planet. If the spirits add nothing to prediction, the first theory is better, because the extra ontology does no work. **Theoretical simplicity** concerns structure: one general principle may replace many independent rules. Newton's gravity unified falling apples and orbiting moons, and Maxwell unified electricity, magnetism and light. Unification of this kind reduces the number of independent assumptions and has been one of the most powerful forces in the history of physics.

## Fit Against Flexibility

**Parameter simplicity** is where the razor becomes mathematical. A model with enough adjustable parameters can fit almost any dataset; a polynomial with as many terms as data points will pass through every one of them. But such a model usually predicts new data badly, because it has learned the noise and accidental detail along with the signal. This is **overfitting**. A model with fewer free parameters is more constrained, so it risks being wrong, and when a risky model succeeds it earns more confidence.

Simplicity can also go too far. A straight line cannot describe a nonlinear system, and a one-variable climate model cannot represent regional processes. An explanation that omits real structure is **underfitting**. Good model selection balances the two. Einstein put the balance well in his 1933 Herbert Spencer lecture at Oxford: the aim of theory is to make its basic elements as simple and as few as possible without giving up an adequate account of any datum of experience. The popular version, "as simple as possible, but not simpler", is a later paraphrase, but it captures the same tension.

Bayesian reasoning explains why simpler theories often get an advantage without any mystical preference for elegance. A highly flexible theory spreads its probability across many possible outcomes, while a constrained theory concentrates its probability on a few. If the constrained theory's outcome is the one observed, the evidence supports it strongly. In Bayesian model comparison this happens automatically: the evidence for a model $$M$$ is its average fit over all parameter values $$\theta$$,

$$P(D \mid M) = \int P(D \mid \theta, M)\, P(\theta \mid M)\, d\theta$$

and a model with a large parameter space that the data do not need pays for it, because most of its parameter values predict the data poorly. This penalty is sometimes called the **Bayesian Occam factor**. Information theory gives a third view. The **minimum description length** principle, developed by Jorma Rissanen from 1978, favours the model that compresses the data best: instead of listing every observation, a good explanation gives a shorter description that generates them. But compression is not everything. "Magic did it" is very short and explains nothing, because it has no mechanism, no constraint and no predictive content. Simplicity operates only within empirical adequacy.

Modern statistics turns this trade-off into tools: the Akaike information criterion (Hirotugu Akaike, 1973), the Bayesian information criterion (Gideon Schwarz, 1978), cross-validation, regularization and full Bayesian model comparison. They differ mathematically and philosophically, but they share one concern: fit must be balanced against complexity.

## When New Entities Earn Their Place

The razor does not forbid new entities; it forbids unnecessary ones. The discovery of Neptune, which [the essay on prediction](/nature/060-prediction/) tells in full, is the standard case: positing an unseen planet to explain Uranus's wandering orbit added an entity, but the evidence required it and it produced a precise, testable position. The neutrino is another. In 1930 Wolfgang Pauli proposed an almost undetectable particle to account for energy and momentum that seemed to go missing in beta decay. It was a hypothetical, invisible entity, but it rescued conservation laws and had testable consequences, and in 1956 Clyde Cowan and Frederick Reines detected neutrinos from a nuclear reactor. Economy does not mean refusing invisible things. It means demanding that they do explanatory work.

Dark matter is a harder, more instructive case. Adding an invisible form of matter at first seems less simple than modifying the law of gravity. But simplicity cannot be judged by counting words. Dark matter helps explain galaxy rotation curves, gravitational lensing, the motions of galaxies in clusters, the pattern of the cosmic microwave background and the growth of large-scale structure. A modified-gravity theory may be simpler at the scale of a single galaxy and need extra structure elsewhere. What matters is economy across the whole body of evidence.

Ptolemy's epicycles are often caricatured as an absurd pile of circles. The history is more nuanced: epicycles were sophisticated mathematical tools that predicted planetary positions well. The trouble was that each planet needed its own construction, without any deeper unification. The problem was not circular geometry; it was explanatory and predictive economy. In the same way, a mechanism can make a theory look more complex while making it more coherent. Replacing one statistical law with a molecular mechanism of many parts adds detail, but it may unify many phenomena that were previously separate. Simplicity depends on the level of description.

The razor is sharpest against **ad hoc** rescue. A theory fails, so we add a special exception; it fails again, so we add another. If the additions make no independent predictions, the theory becomes insulated from evidence, and complexity grows with no gain in explanation. That is exactly what the razor warns against. But auxiliary assumptions as such are not suspect. Every real theory uses models of its instruments, boundary conditions, approximation schemes and background theories. An auxiliary hypothesis is justified when it has independent support or opens new tests, as Neptune and the neutrino did. Used mechanically, the razor would reject necessary complexity.

## The Limits of the Razor

Scientists often value elegance: symmetry, compact equations, unification. Elegance has guided major discoveries, but aesthetic preference can mislead, and a beautiful theory still needs evidence. Nature may not share human taste. Simplicity is also partly a matter of language. A mathematical transformation can compress an ugly equation, and a programming language can make one pattern short and another long. There may be no perfectly neutral language for measuring complexity. Yet the right variables can reveal real structure. Planetary motion looks complicated in Earth-centred coordinates and much simpler in a heliocentric, gravitational picture; thermodynamics becomes clear once it is written in terms of temperature and entropy. When a representation makes nature look simpler, it is often because the representation lines up with how nature is actually organized.

For this reason simplicity works best as a search strategy. The space of possible theories is enormous, and preferring candidates with fewer arbitrary assumptions, broader scope, stronger constraints and better unification helps scientists move through it. It does not prove the chosen theory true. And the razor can cut too deep. Evolution, the immune system, the climate and quantum field theory are all complex, and refusing a complex mechanism that the evidence demands, on the grounds that "the simpler theory is better", is dogmatism. Reality does not owe us minimalism.

A more useful modern version of the principle reads: **among theories that explain and predict the evidence comparably well, prefer the one that does so with fewer unsupported assumptions and less unnecessary complexity.** That avoids the idea that shorter always means truer, and it keeps what Ockham was right about. The razor compares claims that are already scientific; it cannot tell us which claims count as scientific in the first place, and that is a separate and harder question.
