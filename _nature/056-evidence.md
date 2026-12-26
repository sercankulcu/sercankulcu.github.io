---
title: 'Evidence'
date: 2025-08-06
description: "Evidence is treated as a relation between data and rival claims, using Eddington's eclipse, Neptune and Vulcan, Bayes' theorem and the false-positive trap."
permalink: /nature/056-evidence/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 56
tags:
   - evidence
   - epistemology
   - reasoning
   - induction
   - inference
---

Science runs on evidence, but evidence is not simply data. A number in a spreadsheet is data, a fossil is an object, a detector trace is a signal, and a witness report is a statement. None of these is evidence on its own. They become evidence only in relation to a claim, and the same observation can support one hypothesis, weaken another and leave a third untouched. Evidence is not a substance that some things contain. It is a relationship between what we observe and what we are trying to infer.

## Data Speak Through Models

Suppose a thermometer reads 38.5°C. That is a measurement. Is it evidence of an infection? Possibly, but a fever can also come from heat exhaustion, an inflammatory disease or a reaction to a vaccine. The reading becomes evidence of infection only when it is read alongside a hypothesis and background knowledge, such as the patient's other symptoms, the season and what is going around. Scientific data work the same way. They do not speak for themselves; they speak through models.

Evidence is also comparative. If two theories both predict tomorrow's eclipse, seeing the eclipse supports both and helps little in choosing between them. If one theory predicts the eclipse a few seconds earlier than the other, precise timing becomes decisive. Good tests are designed to make the predictions of rival theories diverge. Arthur Eddington's eclipse expedition of 1919 was valuable for exactly this reason: Newtonian reasoning predicted that starlight passing the Sun would bend by about 0.87 arcseconds, general relativity predicted about 1.75, and the measurements, rough as they were, favoured Einstein.

## Confirmation, Disconfirmation and the Duhem-Quine Problem

Evidence confirms a hypothesis when the observation is more expected if the hypothesis is true than if a rival is true. Confirmation is usually gradual: one result raises confidence a little, and independent repetitions raise it further. Science more often advances by accumulation than by a single decisive proof.

Evidence can also count against a hypothesis, but here logic is less simple than it looks. A prediction never comes from one hypothesis alone. It also depends on assumptions about instruments, on mathematical approximations, on initial conditions and on auxiliary theories. When prediction and observation disagree, logic alone cannot say which part has failed. Pierre Duhem made this point about physics in 1906, and W. V. O. Quine extended it in 1951; it is now called the Duhem-Quine problem.

The history of the planets shows both sides. In the 1840s Uranus did not move as Newton's theory predicted, and Urbain Le Verrier kept the theory and blamed an auxiliary assumption, namely that no other planet was disturbing it. Neptune was found in 1846, very close to where he said it would be. In 1859 Le Verrier showed that the orbit of Mercury also misbehaved, and he proposed another unseen planet, Vulcan, inside Mercury's orbit. Astronomers searched for decades and found nothing. This time the fault lay in Newton's theory itself, and in 1915 general relativity explained Mercury's orbit exactly. The same move, adding a hidden body, was a triumph once and a dead end the next time. What separated the two was not the logic of the move but what happened next: Neptune could be pointed at, and Vulcan could not.

This is the general test for rescuing a theory with a new assumption. Wolfgang Pauli's 1930 proposal of the neutrino, an invisible particle carrying away missing energy in radioactive decay, looked like a desperate patch, but it predicted a particle that Clyde Cowan and Frederick Reines detected in 1956. A legitimate addition produces new predictions that can be checked independently. An ad hoc patch that only shields the theory from one failure is much less convincing. For the same reason, predictions made before the data are especially persuasive, because they rule out the suspicion that the theory was adjusted to fit. Explaining known facts, called accommodation, still counts, particularly when a theory unites facts that seemed unrelated, but a theory that can be reshaped after every result shows less than it appears to.

## Strength, Independence and Probability

Evidence is strong when it is replicated by others, produced by reliable methods, hard to explain under rival hypotheses, robust across different datasets and supported by more than one method. Independence is the key requirement. If five laboratories repeat an experiment with the same flawed instrument design, their agreement shows little, because a shared error produces shared results. The strongest cases come from genuinely different routes. The name for this is consilience. Evolution is supported by fossils, comparative anatomy, genetics, the geographic distribution of species and selection observed in living populations. Plate tectonics is supported by sea-floor spreading, magnetic stripes in the ocean crust, the pattern of earthquakes and, today, GPS measurements showing continents moving a few centimetres a year. One hidden error cannot plausibly explain all of these at once.

Evidence usually changes probability rather than delivering certainty, and Bayes' theorem expresses this. In its simplest proportional form,

$$P(H \mid E) \propto P(E \mid H)\,P(H),$$

which says that the probability of a hypothesis $$H$$ after seeing evidence $$E$$ depends on how probable the evidence was if the hypothesis were true, multiplied by how plausible the hypothesis was beforehand. [A later essay treats Bayesian reasoning](/nature/339-probability-bayesian-reasoning-and-uncertainty/) in full. The point here is that evidence shifts belief most when it is expected under one hypothesis and surprising under its rivals.

A very common mistake is to confuse $$P(E \mid H)$$ with $$P(H \mid E)$$. Suppose a test detects a disease 99 percent of the time when it is present, gives a false positive 5 percent of the time when it is absent, and the disease affects 1 percent of people. Out of 10,000 people tested, about 99 of the 100 sick people test positive, but so do about 495 of the 9,900 healthy ones. So a positive result means only about a 17 percent chance of having the disease, although the test is "99 percent accurate". This reasoning also explains Carl Sagan's well-known line that extraordinary claims require extraordinary evidence. A claim with a very low prior probability needs very strong evidence to become credible, which does not forbid unusual claims but sets the bar they must clear.

Statistical tests fit into the same picture. A small p-value says the data would be surprising under a null model. It does not give the probability that the hypothesis is true, or tell us whether the effect is large enough to matter. A treatment that changes an outcome by 0.1 percent can be statistically detectable in a large enough study and still be clinically useless.

## Testimony, Anecdotes and Negative Evidence

Much of science rests on testimony. Researchers do not repeat every experiment they cite; they trust published papers, databases, calibration laboratories and instrument teams. That makes scientific knowledge partly social, and testimony is legitimate evidence when it comes from reliable institutions with transparent methods. For a non-specialist, expert consensus can itself be evidence, not because experts are infallible, but because expertise usually tracks deeper knowledge, familiarity with the data and awareness of alternatives. How much weight it deserves depends on whether the experts work in the relevant field, whether they reached their views independently and whether they have conflicts of interest.

Anecdotes sit at the other end. One patient recovers after a treatment, one person's prediction comes true, one coincidence seems too strange to be chance. Such stories can be good reasons to start an investigation, but they cannot separate a real cause from chance, natural recovery, selection or faulty memory. They are psychologically powerful and statistically weak.

Not seeing something can also be evidence, but only when the theory says it should have been seen. If a detector is too insensitive, a null result means little. If a very sensitive experiment keeps finding nothing where a model predicts a strong signal, the model loses support. And evidence can mislead even when gathered honestly. A dataset may be biased, a fluctuation may look meaningful, a hidden common cause may imitate a causal link, and fraud sometimes produces convincing results. This is why confidence should rest on networks of support rather than single observations.

## Degrees of Confidence

Every evidential claim leans on background assumptions. A spectral line counts as evidence of hydrogen only because we trust atomic physics, instrument calibration and models of the light source. This does not make evidence subjective. It means knowledge has a structure in which claims support other claims, and many of the supporting assumptions are themselves backed by enormous independent evidence. Scientific statements are therefore better sorted on a scale than into true and false: speculative, plausible, supported, strongly supported and extremely well established. Confidence should follow the evidence along that scale.

A theory can also fit data without explaining them. A flexible curve can pass through many points, while a model with a mechanism says why the pattern occurs, and the best theories manage both. Evidence never floats on its own. It is organised through hypotheses, models and theories, three words that are often used as if they meant the same thing. They do not, and separating their roles is the next step in understanding how science reasons.
