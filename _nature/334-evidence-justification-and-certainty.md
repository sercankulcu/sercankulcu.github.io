---
title: 'Evidence, Justification, and Certainty'
date: 2026-05-11
description: "Likelihoods, Bayes' theorem, independent sources, p-values, replication and defeaters show evidence justifying belief while rarely reaching certainty."
permalink: /nature/334-evidence-justification-and-certainty/
chapter: 18
chapter_title: 'Belief, Patterns, and Uncertainty'
order: 334
tags:
   - evidence
   - justification
   - epistemology
   - bayesian-reasoning
---

The last two essays agreed that knowledge needs justification, and that justification usually comes from **evidence**. But evidence is not a magic substance that settles questions by itself. It has to be interpreted, weighed against alternatives and connected to a conclusion. That process is justification, and this essay looks at how it works in practice, and at why it almost never reaches certainty.

## What makes evidence strong

Evidence is information that bears on whether a claim is true: an observation, a measurement, a witness, an experimental result, a statistical pattern. A fact is never evidence in isolation, only evidence **for** or **against** something. Wet streets are evidence that it recently rained, but they are also evidence that a street-cleaning truck passed. Since the same observation can fit several hypotheses, good reasoning always compares: which hypothesis explains this better?

Probability theory makes the comparison precise. The key quantity is the **likelihood**,

$$
P(E \mid H)
$$

how probable the evidence $$E$$ would be if the hypothesis $$H$$ were true. Bayes' theorem combines it with what we believed before:

$$
P(H \mid E)=\frac{P(E \mid H)P(H)}{P(E)}
$$

The posterior $$P(H \mid E)$$ depends on the prior $$P(H)$$ and on how well the hypothesis predicts the evidence. Evidence **confirms** a hypothesis when it raises its probability,

$$
P(H \mid E)>P(H)
$$

and disconfirms it when it lowers it. Confirmation comes in degrees and need not amount to proof. Two lessons follow. First, no inference starts from nothing. Priors are not automatically bias; using background knowledge is rational, and the real failure is refusing to move when the evidence becomes strong. A belief that can only grow is not responding to evidence. Second, evidence is most powerful when it is likely if the hypothesis is true and unlikely if it is false. That is why a risky prediction that comes true is worth so much more than a safe one. In 1919, observations of a solar eclipse led by Arthur Eddington matched the bending of starlight predicted by Einstein's general relativity, a result that would have been very surprising otherwise.

The same reasoning explains when absence of evidence is evidence of absence. If a loud alarm were ringing nearby, you would expect to hear it, so silence tells you something. If detection is poor, it tells you little: failing to see a rare animal during one short walk is weak evidence that the species has gone extinct. The question is always how likely you were to observe the thing if it was there.

Most of what anyone believes comes from testimony, so the reliability of sources matters greatly. A source is stronger when it has expertise, access to the evidence, a good track record and no strong conflict of interest. Appealing to authority is not a fallacy in itself; appealing to it uncritically is. Independent agreement between sources is powerful, but only if the sources are truly independent. Ten websites copying one false claim give one piece of evidence, not ten, so counting sources mechanically misleads.

Measurements carry their own assumptions. A thermometer reading is evidence only within a model that includes calibration, correct use and suitable conditions, and a serious measurement comes with an uncertainty range rather than false precision. Statistics adds traps. A small p-value is not the probability that a hypothesis is true; it is the probability of data at least as extreme as those observed, given a statistical model in which the effect is absent. The American Statistical Association published a statement in 2016 warning against exactly this misreading. A statistically significant effect can also be practically tiny, so magnitude and uncertainty matter as much as significance. Replication tests whether a result survives new samples, researchers and conditions. When the Open Science Collaboration repeated 100 psychology studies in 2015, fewer than half of the replications produced significant results, a reminder of how much a single study can mislead.

The strongest support often comes when different methods converge. The Higgs boson was announced in 2012 only after two separate detectors at CERN, ATLAS and CMS, each saw the signal, and the result fitted the theory that predicted it. Indirect evidence is not weak evidence either. Helium was first identified in 1868 from an unexplained line in the spectrum of the Sun, decades before it was found on Earth. Much evidence works by **inference to the best explanation**, or abduction: a hypothesis gains support because it explains the observations better than its rivals, with more scope, simplicity and coherence. Ockham's razor prefers the simpler of two theories that explain the evidence equally well, but simplicity is one virtue among several, not a guarantee of truth.

## When justification fails

A belief is justified when the evidence and reasoning behind it are good enough. "Good enough" depends on standards, and there is no universal numerical threshold. The debate between internalists, who look at the reasons available to the believer, and externalists, who look at whether the process is actually reliable, was introduced in [the essay on belief and knowledge](/nature/332-belief-is-not-knowledge/). It matters here because the two can come apart: someone can have convincing evidence from an unreliable source, while a reliable process can work without any reasons the person could state.

Justification is also fragile, because new information can **defeat** it. You look into a field, see what looks like a sheep and believe there is a sheep there; then you learn that the farmer keeps realistic sheep sculptures in that field. John Pollock distinguished two kinds of defeater. A **rebutting** defeater supports the opposite conclusion directly, as when a reliable radar reports that no aircraft is present where you thought you saw one. An **undercutting** defeater attacks the link between evidence and conclusion without supporting the opposite. Learning that the thermometer is broken does not show that the temperature is different from its reading; it removes your reason for believing the reading.

For these reasons, rational belief should respond to the **total evidence**, not to fragments selected because they are welcome. People naturally look for supporting evidence, so epistemic discipline means actively looking for disconfirmation and for alternative explanations. Karl Popper's point applies here: a hypothesis earns more support by surviving a test it could have failed. A theory can be protected from every counterexample by adding special excuses, but a theory that can never lose cannot really be tested, and these ad hoc rescues weaken its justification.

How much evidence is enough may depend on what is at stake. The evidence needed to choose a restaurant is far less than the evidence needed to convict someone of murder. Some philosophers argue that practical stakes affect whether a belief counts as knowledge at all, a view called **pragmatic encroachment**; others insist that knowledge should depend only on epistemic factors. The debate is ongoing. Carl Sagan's slogan that extraordinary claims require extraordinary evidence captures the Bayesian point: a claim with a very low prior needs evidence with a very strong likelihood ratio before it becomes plausible. But "extraordinary" is relative to background knowledge, and the slogan should not become a way to dismiss unfamiliar ideas without looking at the evidence.

## Certainty and confidence

**Certainty** is much stronger than justification. In its strict sense, to be certain is to have evidence that rules out error, and few claims about the world meet that standard. It must be separated from psychological certainty, the feeling of being completely sure, which people often have while being wrong. Confidence is a mental state, not a proof. Even mathematics, where a proof establishes a theorem deductively, gives certainty that is conditional on the axioms, the logic and the correctness of the proof. Empirical science is fallibilist: its claims can be extremely well supported without being logically immune to error, and that is a strength. Words like "likely", "confidence interval" and "uncertainty" in a scientific report are signs of disciplined knowledge, not of ignorance.

The practical ideal is **calibration**: confidence that matches the evidence. If you say "90 percent sure" about many different claims, about 90 percent of them should turn out true. People are often overconfident, which is especially dangerous in medicine, forecasting and policy. But underconfidence is a failure too; refusing to believe in the face of overwhelming evidence is not humility. For non-experts, a mature scientific consensus reached after replication, criticism and independent lines of evidence is itself strong evidence. Deferring to it is reasonable, as long as one stays alert to conflicts of interest, real uncertainty and the limits of the experts' field. Knowing when others know more is part of epistemic humility.

Uncertainty is uncomfortable, and certainty feels stabilizing. That is why simple false answers often attract us more than complex probabilistic ones, and why a challenge to a deeply held worldview can feel like a threat to identity rather than a piece of evidence. Humility does not mean treating all views as equally plausible. It means letting confidence follow the evidence, so that strong evidence permits strong belief and weak evidence calls for caution. Most real knowledge is fallible, and the goal is responsible confidence rather than impossible certainty. A radical sceptic will reply that perception, memory and reasoning might all be mistaken together. Even then, calibrated confidence remains the best use we can make of the evidence we have.
