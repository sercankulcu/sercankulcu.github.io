---
title: 'Embodied, Extended, and Predictive Minds'
date: 2026-03-08
description: "Embodied cognition, the extended mind and predictive processing each remove a wall from the classical picture of a mind sealed inside the skull."
permalink: /nature/270-embodied-extended-and-predictive-minds/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 270
tags:
   - mind
   - philosophy-of-mind
   - predictive-processing
   - perception
   - cognition
---

The traditional computational picture places the mind inside the skull. The brain receives input, computes, and sends output. Several modern approaches challenge this simple pipeline. They give a larger role to the body, the environment, prediction and action, and they suggest that the mind is less like isolated software and more like a process coupled to the world. Three of these approaches are often grouped together: embodied cognition, the extended mind, and predictive processing. They are not one theory, and they sometimes disagree, but each removes a different wall from the classical picture.

## The Body in the Mind

Embodied cognition argues that thinking depends on the form and abilities of the body. A human mind develops in a body that reaches, walks, looks and handles objects, and its concepts may inherit that sensorimotor structure. Brain imaging studies have reported that reading action words such as "kick" or "pick" activates motor areas linked to the leg or hand, and that a word like "cinnamon" activates regions involved in smell. The size and meaning of these effects are debated, but they suggest that concepts are at least partly grounded in bodily experience. In *Metaphors We Live By* (1980), George Lakoff and Mark Johnson went further and argued that abstract thought is organized by bodily metaphors. We speak of a mood being "up" or "down" and of friends being "close". Their strongest claims remain controversial, but the influence of the body on language is hard to deny.

The body can also do part of the work that would otherwise need central control. In 1990 Tad McGeer built a passive dynamic walker, a pair of legs without motors or computers that walks down a gentle slope using only gravity and the geometry of its limbs. A compliant limb that absorbs bumps without any calculation shows the same idea, sometimes called morphological computation. Not every useful computation has to happen in a central processor.

The psychologist James Gibson approached perception from a similar direction. In his ecological psychology, perception exists to guide action, and organisms pick up *affordances*, the opportunities for action that the environment offers. A chair affords sitting to an adult human but not to an ant, and a handle affords grasping to a creature with hands. Affordances are relations between organism and environment, so they are neither purely objective nor purely subjective. Enactivism, developed by Francisco Varela, Evan Thompson and Eleanor Rosch in *The Embodied Mind* (1991), builds on such ideas. It holds that the mind does not passively reconstruct a ready-made world but brings forth meaningful structure through interaction. Kevin O'Regan and Alva Noë applied this to vision in 2001: seeing is not having an inner picture but knowing how sensory input will change as the eyes, head and body move.

None of this requires denying that the brain matters or that it uses representations. The dispute concerns how much explanatory weight belongs to brain, body and environment, and the balance may differ from task to task.

## Minds That Reach Beyond the Skull

The extended mind thesis, proposed by Andy Clark and David Chalmers in 1998, goes a step further. It claims that some external objects can become literal parts of cognitive processes. Their example is Otto, a man with memory problems who carries a notebook everywhere and writes down useful facts. When he wants to visit a museum, he looks up its address in the notebook as automatically as another person, Inga, recalls it from biological memory. Clark and Chalmers ask why Inga's memory should count as part of her mind while Otto's notebook does not. Their *parity principle* says that if an external process plays the same functional role as an internal cognitive process, we should not exclude it merely because it lies outside the skull.

The smartphone makes the question familiar. Many people keep contacts, routes and reminders on their phones rather than in their heads. Whether the phone counts as part of the mind depends on how tightly it is integrated. Clark and Chalmers required that the resource be reliably available, used automatically and trusted more or less without question. A random library book does not meet these conditions. Critics such as Fred Adams and Kenneth Aizawa reply that a tool can causally support cognition without being part of it. My calculator helps me think, but that does not make it part of me. They call the move from causal coupling to constitution a fallacy, and extended-mind theorists must explain why some couplings cross the boundary while others do not. Without such criteria, the theory threatens to absorb the whole internet.

A weaker claim is much less controversial. People clearly offload cognition onto paper, calculators and diagrams, and external structure reduces the load on internal memory and calculation. Writing may be the most powerful cognitive technology humans have invented, since it stores memory outside the body and makes long reasoning and revision possible. In *Cognition in the Wild* (1995), Edwin Hutchins studied how the crew of a US Navy ship navigates. Bearings are taken by different people, passed along, and plotted on charts with specialized tools, so that no single brain contains the whole computation. Institutions work the same way: one person knows law, another engineering, another finance, and the collective solves problems no individual could.

## The Predictive Brain

Predictive processing challenges the input-output model from inside the head. On this view, the brain does not wait for sensory input and then process it. It continuously generates predictions about what input it should receive, using a generative model of the hidden causes in the world. Perception becomes a form of inference. When the predicted input differs from the actual input, the difference is a prediction error, which is used to update the model. The models are usually hierarchical. Higher levels represent abstract, slowly changing causes, and lower levels represent detailed sensory features. Expectations flow downward and mismatches flow upward until the two are reconciled. Rajesh Rao and Dana Ballard proposed an influential model of this kind for the visual cortex in 1999.

The framework is often expressed in Bayesian terms. The brain combines a prior belief about a hidden cause $$H$$ with the likelihood of the sensory data $$D$$ under that cause, giving a posterior estimate:

$$
P(H \mid D) \propto P(D \mid H)\,P(H)
$$

Not every prediction error deserves equal trust. *Precision weighting* represents the expected reliability of a signal, and attention may partly work by adjusting it. When sensory evidence is treated as precise, error signals dominate; when a strong prior dominates, perception becomes driven by expectation. Many visual illusions can be read as sensible inferences under unusual conditions, where the brain applies priors that normally work to a stimulus designed to break them. Some researchers model hallucinations as perception in which expectations outweigh sensory evidence too much. That is a useful idea, though real clinical conditions are more complex than a single parameter.

Prediction errors can also be reduced by acting. If you expect to be near food, you can move toward food, and so make the prediction come true. This idea, called active inference, joins perception, prediction and action into one loop rather than a one-way chain. Karl Friston's free energy principle offers a broad mathematical framework for it, in which organisms stay within the narrow range of states compatible with life by minimizing a quantity related to surprise. The principle is ambitious and influential, but its scope and testability are still debated. Its link to the body is direct. An organism expects its temperature, blood glucose and bodily integrity to stay within certain ranges, and it acts to keep them there. Signals from the heart, gut and lungs are predicted and regulated as well, and researchers such as Anil Seth have modelled emotion partly as inference about these interoceptive signals. External tools fit in too: a calendar reduces uncertainty about future obligations, and a map reduces uncertainty about where you are.

## A Plural Picture

The three approaches pull in different directions. Classical computationalism stresses internal representation, and some enactivists reject it. Predictive processing relies heavily on internal models, while the extended mind moves some processing outward. There is no consensus on how much representation cognition needs. What they share is the rejection of cognition as isolated symbol processing inside the skull. Embodiment also grounds agency, since an agent with a body has needs and possibilities for action, and its goals arise from its interaction with an environment.

Artificial intelligence puts these theories to the test. A large language model shows impressive abilities without a human-like body. Does that prove embodiment unnecessary, or does its training text carry traces of embodied human experience? The question is open. Robots that perceive, act and learn in physical environments offer a stronger test, and agents in simulated worlds, with sensors, actions and constraints, raise the question of whether a body must be physical at all. Modern generative models literally predict their next input, but the shared word "prediction" does not show that they share the brain's architecture.

The strongest conclusion here is not that the mind extends everywhere. It is that the skull may be an arbitrary boundary for explaining some cognitive tasks, and that the unit of analysis should fit the mechanism, whether that is a brain region, a body in motion or a crew with its charts. This closes a long path through the brain, thought, memory, emotion, the self and theories of mind, and it leaves us ready for a broader question: what intelligence itself is, and whether it is best described as sensing, thinking, acting or achieving goals.
