---
title: 'Experiment'
date: 2025-08-09
description: "From Lind's scurvy trial and Fisher's randomization to blinding, p-hacking and Snow's cholera study, the essay shows how experiments isolate causes."
permalink: /nature/059-experiment/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 59
tags:
   - experiment
   - causality
   - control
   - scientific-method
---

An experiment asks nature a question by changing something. Observation watches what the world happens to show us; experiment intervenes and compares. That difference matters most for causes. If two variables are merely correlated, we may not know which drives which, or whether a third factor drives both. If we deliberately change one factor while holding others steady, the causal structure becomes much easier to see. This is why experiment holds such a central place in science.

Take a simple observation: people who exercise more tend to have healthier hearts. Perhaps exercise helps. Perhaps healthier people find it easier to exercise. Perhaps income, diet, age or genes influence both. An experiment tries to break these ambiguities by assigning the exposure itself under controlled conditions, so that association can be told apart from causation.

## Control, Comparison and the Missing Counterfactual

A controlled experiment compares conditions that differ in the factor of interest. In the ideal case, everything relevant is held constant except one variable, so that if outcomes differ systematically, that variable becomes a plausible cause. In simple designs the manipulated factor is called the **independent variable** and the measured outcome the **dependent variable**: change the temperature, measure the reaction rate. Real experiments often involve many interacting factors, repeated measurements and nested structure, so the terms are useful rather than universal. Perfect control is never possible. The art of experimental design is to remove enough alternative explanations that the conclusion becomes believable.

One of the earliest recorded examples is James Lind's scurvy trial on board HMS *Salisbury* in 1747. Lind took twelve sailors with scurvy, kept them on the same basic diet, and gave pairs of them different additions: cider, vinegar, sea water, a dilute acid, a spicy paste, or two oranges and a lemon a day. The pair given citrus recovered far faster than the others. The trial was tiny, but its logic was modern: similar patients, a shared baseline, one varied factor.

A **control group** supplies that baseline. In a drug trial, the control group may receive a placebo, the standard treatment or nothing. Without it, natural recovery or some background change could easily be mistaken for the effect of the treatment. The control group stands in for what would probably have happened otherwise.

Behind this lies a hidden comparison. The real causal question is what would have happened to the *same* person or system if the treatment had not been given. We can almost never observe both outcomes for the same unit at the same time; the statistician Paul Holland called this the **fundamental problem of causal inference**. Experiments get around it by comparing groups that are, on average, equivalent.

**Random assignment** is the most powerful way to make groups equivalent. Participants are assigned to conditions by chance, which spreads both known and unknown confounding factors across the groups. Ronald Fisher made randomization central to experimental design in his 1935 book *The Design of Experiments*, and the Medical Research Council's 1948 trial of streptomycin for tuberculosis is often cited as the first properly randomized clinical trial. With enough participants and careful execution, a difference in outcome can then be credited to the treatment much more confidently. Randomization is not magic, but it greatly strengthens causal inference.

Random assignment should not be confused with **random sampling**. Random sampling helps generalize from a sample to a wider population; random assignment helps identify causal effects within the sample. A study can have one without the other, and the two questions it raises, whether the effect is real here and whether it holds elsewhere, are separate.

Expectations are another source of error. Patients may report feeling better because they know they received the treatment, and researchers may read ambiguous results in the direction they hope for. **Blinding** reduces these effects: in a single-blind design the participants do not know who received what, and in a double-blind design neither participants nor the researchers who interact with them know. Blinding matters most when outcomes involve judgment. It is closely tied to the **placebo effect**. Belief, expectation, context and care can change symptoms and behaviour, and these changes are not necessarily imaginary, since psychological processes can cause real physiological effects. A placebo control separates the specific effect of a treatment from the effect of being treated.

Experiments also defeat **confounders**, factors that influence both the supposed cause and the outcome. If coffee drinking is linked with a disease, but smokers also drink more coffee, smoking may explain part of the link. Assigning the exposure at random largely removes this problem; observational studies must address it with careful design and statistics. Finally, researchers need to check that the intervention actually did what it was supposed to do. If an experiment aims to raise stress, did stress rise? If a reaction condition was altered, was the concentration right? Without such a **manipulation check**, a null result may only mean the manipulation failed.

## Numbers, Noise and the Temptation to Find Something

One experiment rarely settles a question. Random fluctuations happen, hidden biases creep in, and equipment fails. A finding becomes reliable knowledge when it is reproduced across laboratories, populations, conditions and measurement methods. The stakes became clear in 2015, when a large project called the Open Science Collaboration repeated 100 published psychology studies. Almost all the originals had reported statistically significant results; only about 36 percent of the repetitions did.

Part of the problem is size. Small experiments give unstable estimates: effects can look large by chance, and rare confounders may end up unbalanced between groups. Large samples improve precision, but they cannot repair a flawed design, and a large bad experiment can be confidently wrong. **Statistical power** is the probability that a study will detect an effect of a given size if the effect is real. Low-powered studies cause two problems. They miss real effects, and when they do reach significance, the estimated effect tends to be exaggerated. Power should be calculated before data are collected.

Another part of the problem is flexibility in analysis. If researchers try enough analyses, some will cross a significance threshold by chance, and reporting only those is called **p-hacking**. It can happen without bad intent: measuring many outcomes and highlighting the one that worked, stopping data collection when the result looks good, excluding awkward cases, testing many subgroups, or switching statistical models until something appears. The arithmetic is simple. If a single test has a 5 percent false-positive rate, the chance of at least one false positive among $$n$$ independent tests is $$1 - 0.95^{n}$$, which is already about 64 percent for twenty tests. Statistical corrections for **multiple comparisons** and confirmatory replication address this. Large datasets make the risk greater, not smaller, because they offer more chances for accidental patterns.

**Pre-registration** is one response. Researchers record their hypotheses, outcomes and analysis plan before seeing the results. This does not forbid exploration; it separates confirmatory tests from discoveries made after the fact, and it makes storytelling after the data harder.

Even a clean study can fail quietly by testing the wrong thing. The working definition of a concept may be poor, the manipulation may affect several mechanisms at once, the outcome measure may be too insensitive, or the participants may be unrepresentative. Rigour begins before statistics, with the design of the question itself.

## Settings, Validity and Limits

Where an experiment takes place shapes what it can show. Laboratories allow precise control over temperature, lighting, concentration, timing and stimuli, which makes mechanisms easier to isolate. Physics pushes this furthest, with particle beams, vacuum chambers, laser pulses and cryogenic equipment, though even there results depend on detector calibration, background estimates and theory-guided reconstruction of events. Biology is messier: organisms vary, environments interact with genes, and different pathways can produce the same trait. Biological experiments therefore need larger samples, controls, randomization and careful statistics. That does not make biology less scientific; it changes the design.

Artificial conditions can limit generalization, because behaviour in the laboratory may differ from behaviour in natural settings. **Field experiments** intervene in the real world instead, for example in education programmes, ecological manipulations, markets or public-health messaging. They gain realism and lose control. No setting is perfect, and experimental design is always a trade-off.

Two kinds of validity capture the trade-off. **Internal validity** asks whether the experiment correctly identifies the causal effect in the setting studied; it is threatened by confounding, participants dropping out, contamination between groups, measurement error and bias. **External validity** asks whether the result generalizes: to other hospitals and countries, to other age groups, outside the laboratory, over longer periods. A result can be causally correct in one place and fail in another, and generalization needs its own evidence.

Experiments can reveal more than whether X affects Y; they can show how. By disabling a pathway, changing one component or measuring intermediate states, a mechanistic experiment takes a causal chain apart, which often explains more than an average effect does.

Some of the most informative experiments would be unethical. We cannot expose people to serious harm just to test a cause. Ethical limits are not obstacles to science so much as the definition of legitimate research. Where direct intervention is unacceptable, scientists turn to observational studies, animal models, simulations and **natural experiments**, situations in which nature or society creates variation that resembles an experimental design. The classic case is John Snow's study of cholera in London in 1854. Two water companies served intermixed houses in the same districts of south London; one drew its water from a stretch of the Thames polluted by the city's sewage, the other had moved its intake upstream. Snow compared deaths among their customers and found far higher cholera mortality among those supplied with sewage-polluted water. No one assigned the households, but the comparison was nearly as clean as a trial. Today researchers use policy changes, geographic borders, historical accidents, natural disasters and genetic variants in the same way.

Experiment is also not the only route to knowledge. Astronomers cannot manipulate galaxies, evolutionary history cannot be rerun, and geologists cannot restart the Earth. These fields remain scientific because strong conclusions can come from observation, prediction, model comparison and natural variation. In every field, a sound conclusion rarely rests on one ideal study. Confidence grows when experiments, observational studies, known mechanisms, theory and replication all point the same way. Evidence works as a network.

Still, the deepest power of experiment is intervention. If changing X changes Y under controlled conditions, the experiment does more than describe a pattern; it probes the structure that produces it. That is why experimentation transformed modern science. And a good test of a theory is built around expectations stated in advance: what should happen if one theory is right, and what should happen if a rival is right instead. Those expectations are predictions, which give scientific ideas the chance to fail before the data arrive.
