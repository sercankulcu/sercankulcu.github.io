---
title: 'Neural Activity and Mental Representation'
date: 2026-02-18
description: "Receptive fields, population vectors and concept cells show how neurons carry information, while Dretske and Millikan ask what makes it a representation."
permalink: /nature/252-neural-activity-and-mental-representation/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 252
tags:
   - representation
   - mental-states
   - neuroscience
   - encoding
   - cognition
---

A neuron fires. What does that firing mean? Does it stand for a line, a face, a place or a decision? Neuroscientists speak easily of neural representation, and the phrase is useful, but it hides a philosophical problem. A neuron whose activity goes up and down with something in the world is correlated with it. Whether it represents that thing is a further and harder question. This essay looks first at what neuroscience has learned about how information is carried in neural activity, and then at what more is needed before we can call that activity a representation.

## How Neurons Carry Information

A neural code is a mapping between patterns of neural activity and variables that matter to the organism, such as the orientation of a stimulus, the animal's location or the direction of a movement. The classic starting point is the receptive field, the range of inputs that influence a neuron. In 1959 David Hubel and Torsten Wiesel found neurons in the cat visual cortex that responded strongly to an edge at a particular orientation in a particular part of the visual field, work that later won them the 1981 Nobel Prize. In the same year Jerome Lettvin and colleagues published "What the Frog's Eye Tells the Frog's Brain," describing retinal cells that responded to small, dark moving objects like insects. Such cells were called feature detectors.

The idea is useful, but it does not scale to higher cognition in a simple way. The famous caricature is the "grandmother cell," a single neuron that represents your grandmother, so that if it died the concept would vanish. Brains probably do not work like this. Information is usually spread across populations of neurons, and that gives three advantages: capacity, because each neuron can take part in many representations; robustness, because losing a few cells does little harm; and generalization, because similar things produce overlapping patterns. Sparse coding sits in between. A representation uses relatively few active neurons, but a sparse code is still a population code, not one neuron per concept.

A clear example of population coding comes from motor cortex. In the 1980s Apostolos Georgopoulos showed that individual neurons are only broadly tuned to the direction of an arm movement, but the weighted sum of many neurons' preferences, the "population vector," points accurately in the direction the monkey actually moves. No single neuron determines the movement; the pattern carries the information.

Neurons can also signal through different features of their firing. In rate coding, more spikes in a time window stand for a larger value. In temporal coding, precise spike timing matters, so two patterns with the same average rate can carry different information. Synchrony among neurons may mark coordinated processing, though it is not a universal code. The navigational system shows how rich these codes can be. Hippocampal place cells fire at particular locations, grid cells in the entorhinal cortex fire on a periodic lattice across space, and head-direction cells fire according to which way the animal is facing. Together they form a distributed spatial code, yet even place cells change their activity with context and task. Across colour, motion, pitch and touch, coding is often nonlinear and context-sensitive, and there is no general one-variable, one-neuron scheme.

Some codes preserve spatial structure directly. Retinotopic maps in visual cortex keep neighbouring points of the visual field next to each other, and somatotopic maps preserve aspects of body layout, as Wilder Penfield's stimulation studies in the 1930s and 1940s showed. Such maps are useful because nearness in the world corresponds to nearness in the brain. But a representation need not resemble its object, just as the word "cat" does not look like a cat. Higher cognition mostly uses more abstract distributed codes.

## Populations, Geometry and Mixed Selectivity

Neurons in regions such as the prefrontal cortex often respond to combinations of variables, for instance a stimulus, the current task rule and the context together. This is called mixed selectivity. Individual neurons become hard to interpret, but in 2013 Mattia Rigotti, Stefano Fusi and colleagues argued that mixed selectivity gives the population a high-dimensional code in which many task states become linearly separable, so that simple downstream readers can tell them apart. The meaningful unit is the population, not the cell. A related phenomenon in artificial networks is superposition, in which one unit takes part in encoding several features at once. This makes the code more efficient but harder to interpret, and the brain may use something similar.

This shift has led researchers to study representational geometry: the distances and directions between population states. Similar stimuli form clusters, and abstract relationships can appear as geometric structure. Large populations also tend to occupy lower-dimensional regions of their enormous possible state space, called neural manifolds, which help describe coordinated activity.

The most striking single-cell findings fit this population picture. In 2005 Rodrigo Quian Quiroga and colleagues recorded from neurons in the human medial temporal lobe and found cells that responded to one particular person, for example the actress Jennifer Aniston, across different photographs and even to the written name. These "concept cells" sound like grandmother cells, but each one responds to more than one thing, and they work within large distributed networks.

## Decoding Is Not Understanding

Researchers often train statistical models to predict a stimulus or behaviour from neural activity. Successful decoding shows that the signals contain usable information. It does not prove that the brain itself uses that code. Encoding models run in the other direction, predicting neural activity from known stimuli; the two approaches complement each other.

Correlation is the weaker standard. Suppose a neuron fires whenever an animal is hungry. It might represent hunger, or it might simply sit downstream of some other process. The case becomes stronger if manipulating the activity, for example by stimulation, changes perception, decision or action in ways that fit the supposed content. Causal involvement is better evidence than correlation.

## What Makes Something a Representation?

Philosophers have proposed several answers. Information-theoretic accounts, developed by Fred Dretske in *Knowledge and the Flow of Information* (1981), start from statistical dependence between a state and its cause. But information in this sense is everywhere: a shadow carries information about an object's shape without representing it in any mental sense. Consumer-based accounts add that a signal represents something partly because downstream systems use it as carrying that information. Teleosemantics, associated with Ruth Millikan's 1984 book *Language, Thought, and Other Biological Categories*, links content to biological function: a signal represents what it was selected by evolution to indicate.

What these approaches try to capture is that a representation can be wrong. A belief can misrepresent the world. If an animal mistakes a harmless shape for a predator, its neural state still represents a predator even though none is present. Representation therefore involves conditions of correctness, and pure correlation cannot explain error. How neural activity acquires content such as "there is food over there" remains a major open problem.

Two further puzzles show how much remains to be explained. The first is binding. If colour, shape and location are encoded in separate areas, how does the brain represent this red ball here? Attention seems to play a role, but no single mechanism has been established. The second concerns memory. When a stimulus disappears, information about it can persist through sustained firing, but recent theories propose that it can also be held in "activity-silent" synaptic or dynamic states that are later reactivated. A representation need not always appear as obvious ongoing activity. Many researchers also argue that representations look forward, encoding expected future states, and that they are organized around action, so that an object is represented partly by what can be done with it.

Representation is also not the same as consciousness: much visual processing happens without awareness. And the neural code for a given thought may differ across tasks, contexts and individuals. If different patterns can implement the same cognitive state, representation is partly abstract, much as the same software can run on different hardware configurations, though biological detail still matters.

These questions are no longer purely academic. As decoding improves, brain data raise real issues of consent, inference and privacy. Brain recordings are not a transparent window onto exact thoughts, but increasingly powerful inference makes the concern serious. Neural representation turns out to be not one code but many: firing rates, spike timing, population patterns, topographic maps and high-dimensional geometry. What turns any of these into a representation is not correlation alone but its functional and causal role in what the organism perceives, predicts and does, and the next essay asks how such representations are assembled into working models of the world.
