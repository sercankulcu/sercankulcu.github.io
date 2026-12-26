---
title: 'Brain, Mind, and Behavior'
date: 2026-02-11
description: "Behavior underdetermines mechanism, so reverse inference, lesions, double dissociations, TMS and placebo studies are weighed as evidence about minds."
permalink: /nature/245-brain-mind-and-behavior/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 245
tags:
   - neuroscience
   - mind
   - behavior
   - cognition
---

We observe behavior, we measure brains, and we infer minds. The three are connected, but they are not interchangeable, and much of the work of psychology and neuroscience consists in working out exactly how one can be used as evidence about the others. This essay looks at that problem of inference: what behavior can tell us about minds, what brain data can tell us about both, and where the usual shortcuts go wrong.

## From Behaviorism to Cognitive Science

Behavior is the most accessible of the three. Movements, speech, choices and reaction times can be measured directly, while mental states cannot. This asymmetry shaped the history of psychology. In 1913 John B. Watson argued that psychology should give up talk of consciousness and study only observable behavior, and B. F. Skinner later built a detailed science of how rewards and punishments shape what animals and people do. Behaviorism brought real experimental rigor to a field that had relied heavily on introspection.

Its limits showed most clearly with language, planning and internal representation. In his 1959 review of Skinner's *Verbal Behavior*, Noam Chomsky argued that children produce and understand sentences they have never heard, which reinforcement history alone cannot explain. More generally, the same behavior can come from different internal states, and the same intention can produce different behavior under different constraints. The cognitive revolution of the 1950s and 1960s brought the mind back into science, describing it in terms of information, representation and computation. Behavior was no longer the subject itself but evidence about hidden mechanisms. Neuroscience then added another layer, aiming to connect these cognitive functions to their biological implementation. David Marr's three levels, the problem being solved, the procedure used and the physical realization, describe this division of labour neatly, and behavior alone cannot settle all three.

The central difficulty is that behavior underdetermines mechanism. A calculator and a person can both answer

$$
17+28=45
$$

but one uses binary circuits and the other may carry the one in her head. Two systems that agree on every test we have run may still differ inside, which is why behavioral science, neuroscience and computational modeling have to work together.

## What Brain Data Can and Cannot Show

Brain measurements seem to promise a more direct view, but they bring their own pitfalls. If a region becomes active during memory retrieval, that does not show that memory is located in that region. It shows a relationship, and a coarse one, since a similar activity pattern may take part in different tasks depending on surrounding activity, goals and history. One neural signal rarely has one universal psychological meaning.

A common mistake in interpreting brain scans runs as follows: region X is active; region X has been associated with emotion; therefore the person is feeling emotion. Russell Poldrack, in a 2006 paper, called this **reverse inference** and pointed out that it is only as strong as the region's selectivity. The amygdala, for example, responds to fear, but also to novelty, to surprise and to many emotionally neutral but relevant stimuli, so its activity alone says little about what someone feels.

Localization is real. Damage to particular regions can selectively disrupt speech, memory or movement. But complex functions usually depend on networks of regions working together, so neuroscientists increasingly study how regions are connected. *Structural connectivity* refers to physical anatomical links; *functional connectivity* refers to statistical relationships between activity in different regions; and *effective connectivity* tries to estimate directed causal influence of one region on another within an explicit model. The three are related but not the same, and only the last tries to move beyond correlation.

## Testing Causes

The strongest evidence comes from intervention. If changing neural activity changes behavior or experience, a causal interpretation becomes much more credible. In the 1930s to 1950s, the neurosurgeon Wilder Penfield stimulated the exposed cortex of awake patients during epilepsy surgery and found that stimulating motor cortex made limbs twitch while stimulating some temporal areas could, in a minority of patients, evoke sounds or vivid scenes that seemed to come from their past. Today **transcranial magnetic stimulation** (TMS), first demonstrated by Anthony Barker and colleagues in 1985, can temporarily disrupt or enhance processing in a region of cortex through the skull, allowing researchers to test causal hypotheses in healthy volunteers. It is not a switch that turns off a single mental module; its effects depend on context and on the state of the wider network. Drugs that act on particular neurotransmitter systems offer another form of intervention.

Brain lesions provide natural experiments. If damage disrupts one capacity and spares others, that region or pathway is probably necessary for normal performance, although reorganization and compensation complicate the conclusion. It is also important to separate necessity from sufficiency. If region X is necessary for task Y, damaging X impairs Y, but activating X may not be enough to produce Y.

The most convincing lesion evidence is the **double dissociation**: patient A loses ability X but keeps Y, while patient B loses Y but keeps X. This suggests that X and Y rely on at least partly separate mechanisms. Language provides the classic case: in Broca's aphasia speech production is badly impaired while comprehension remains relatively intact, and in Wernicke's aphasia speech is fluent but comprehension is poor. Memory research shows the same logic. Henry Molaison, after losing much of his hippocampus on both sides, could not form new memories of events, yet in Brenda Milner's experiments he improved day by day at drawing a star while watching it only in a mirror, without remembering that he had ever practised. Such results showed that memory is not one unified faculty.

## Behavior Has Many Causes

Behavior is the endpoint of many interacting systems, and a single choice may depend on perception, memory, motivation, social context and motor ability. It should not be traced to one cause too quickly. Mental explanations still have a place in this picture. If someone opens an umbrella, saying that she believes it will rain and wants to stay dry is informative even if we also knew the full neural story, because the two explanations answer different questions. Whether reasons are genuinely causes is part of the mind–body problem: many philosophers hold that beliefs and desires do cause actions, while others worry that if physics already explains every movement, nothing is left for mental causes to do.

Some of the most interesting findings concern influence that seems to run from mind to body. Attention changes activity in sensory areas, and expectations shape perception. Placebo effects are a striking example: the expectation of relief can reduce pain, and in 1978 Jon Levine, Newton Gordon and Howard Fields showed that this placebo pain relief can be blocked by naloxone, a drug that blocks opioid receptors. This is sometimes described as "mind over matter", but a better reading is that expectations are themselves implemented in brain mechanisms, here the brain's own opioid system, which then act on the body. Psychological stress similarly affects hormones, immune function and heart activity. Such "top-down" effects need not break any physical law; they describe higher-level organization shaping lower-level dynamics.

Behavior also depends on things outside the brain. The geometry of the arm constrains how we reach, and a person finding the way through a city uses signs, landmarks and a phone, so cognition is spread across these interactions. James Gibson's concept of **affordances** captures this: an environment offers possibilities for action relative to a particular organism, so that a chair affords sitting and a handle affords grasping. His ecological psychology argued that perception often picks up such information directly from the environment rather than rebuilding the world inside the head. Predictive-processing theories take a different route, describing perception as a negotiation between incoming signals and the brain's prior predictions, with action used to sample the world and reduce uncertainty. Its extension, active inference, says that organisms also act to bring their sensory input closer to the states they expect or prefer.

Learning from outcomes gives one of the clearest bridges between neuroscience and computation. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed that dopamine neurons in monkeys behave much like the *reward prediction error* signal in reinforcement-learning algorithms: they fire more when a reward is better than expected, stay at baseline when it is fully predicted, and dip when an expected reward fails to arrive. Ideas such as value, prediction error and policy now pass back and forth between neuroscience and artificial intelligence. Still, dopamine is not a simple "pleasure molecule", and biological learning is richer than standard algorithms. Choice itself seems to emerge from competition among goals, values, habits and constraints, spread over time, without a single moment or place where a unified inner self decides. Benjamin Libet's experiments in 1983, which recorded brain activity building up before people reported deciding to move, are often read as a challenge to free will, but what they show remains disputed and will be [examined in a later essay](/nature/325-neuroscience-and-the-libet-experiments/).

## Inferring Minds from the Outside

Consciousness research depends heavily on reports such as "I saw the stimulus", which researchers then relate to brain activity. But a report requires language, memory, decision and movement, so it is hard to separate the neural basis of experience from the neural basis of reporting it. "No-report" paradigms try to infer what a person perceives from indirect measures, such as eye movements, without asking for explicit reports. The problem is still methodologically difficult.

Animals cannot give spoken reports at all, so their mental capacities have to be inferred from behavior, physiology and similarities in brain structure. Such inference must be cautious, but it cannot be avoided. The same issue now appears with machines that produce human-like answers. Does that imply intelligence, understanding or consciousness? Alan Turing's 1950 test deliberately focused on behavior and asked whether we could deny intelligence to a machine whose conversation is indistinguishable from a person's. That question returns in the section on artificial intelligence. Behavior is evidence, but it is not identity.

Claims about reading minds from brain activity deserve the same caution. Statistical decoders can recover limited information under controlled conditions, such as which of several images a person is viewing or a rough paraphrase of a story they are listening to, but they depend on large amounts of training data from the same person, on the task and on the limits of the measurement. General mind reading remains an exaggeration, and predicting behavior from neural data is probabilistic because brains are noisy, adaptive and sensitive to context. Researchers must also avoid circular reasoning: defining a mental state by a behavior and then claiming that the behavior proves the state. Operational definitions are useful only when they are linked to independent evidence.

The way forward is triangulation. When behavior, neural data, computational models and interventions point the same way, an explanation becomes strong, and each level can constrain the others: a behavioral theory can predict how the brain should be organized, and a neural discovery can force a cognitive theory to change. A mental process may depend entirely on neural processes and still be indispensable as a higher-level concept, just as temperature depends on molecular motion while thermodynamics remains essential. Behavior gives us evidence, brains give us mechanism, and mental concepts give us the organization that makes both intelligible; none of them is enough alone. The brain itself, however, is not one flat mechanism. It is organized across many scales, from molecules and synapses to neurons, circuits, regions and large networks, so "the brain did it" is rarely a complete explanation of anything a person does.
