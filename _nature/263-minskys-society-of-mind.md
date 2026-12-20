---
title: 'Minsky''s Society of Mind'
date: 2026-03-01
description: "Minsky's 1986 book explains intelligence through many simple agents, with K-lines, frames, difference engines and B-brains, and its limits are weighed."
permalink: /nature/263-minskys-society-of-mind/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 263
tags:
   - mind
   - artificial-intelligence
   - cognition
   - agency
---

What if intelligence does not come from one intelligent thing inside the head, but emerges from many simpler processes, none of which is intelligent on its own? This is the central idea of Marvin Minsky's **Society of Mind**. The mind, on this view, is a society whose members are small, specialised and individually rather stupid.

Minsky was one of the founders of artificial intelligence. He helped organise the 1956 Dartmouth workshop that gave the field its name, co-founded the MIT Artificial Intelligence Laboratory with John McCarthy, and worked for decades on knowledge representation, learning, robotics and vision. His 1986 book *The Society of Mind* gathered his view of intelligence into a long series of essays, most of them a single page, each describing one small mechanism. The form of the book matched its argument: no single page contains the theory, which emerges only from how the pieces fit together.

## Intelligence from Non-Intelligence

Minsky called the small processes **agents**. An agent performs a limited job, such as detecting a feature, comparing two values or activating a goal. Most agents understand nothing. The striking move is to explain intelligence without placing a miniature intelligent person inside the brain. Many non-intelligent processes, suitably connected, produce intelligent behaviour. This avoids the regress of the homunculus, the little inner observer who would need an observer of its own.

A human society works in a similar way. No one person grows all the food, builds all the roads and teaches every child; organisation coordinates specialised roles. Minsky's agents likewise combine into larger groups he called **agencies**, which may handle something like vision, language or planning. Agents can be arranged in hierarchies, with one process activating several sub-processes that recruit others in turn. Control is distributed. What looks like a central executive may be nothing more than the outcome of competition and cooperation among lower processes. There is no final inner boss.

His own example was a child building a tower of blocks. A "Builder" agent calls on agents for beginning, adding and ending; "Add" calls on agents for finding a block, getting it and putting it in place; and these call on agents for seeing, grasping and moving. None of them knows what a tower is, yet the tower gets built.

## Memory, Frames and Goals

Several of Minsky's specific mechanisms have had a long life. In a 1980 paper he proposed the **K-line** (knowledge line) as a theory of memory. When a group of agents solves a problem, a K-line attaches to the agents that were active. Later, activating the K-line partly re-creates that mental state. Memory, on this account, is not a stored copy but a partial reinstatement of a configuration, which is why recall can vary with context. This fits the modern evidence that remembering is reconstructive rather than playback.

Earlier, in 1974, Minsky had introduced **frames**, structures that organise stereotyped knowledge into slots with default values. A "room" frame expects walls, a floor, a door and probably a window. Defaults let the mind assume normal conditions unless evidence says otherwise, which makes reasoning fast while still allowing exceptions. Frames influenced later work on object-oriented programming and knowledge representation, and they fit naturally into the society picture, since a concept need not live in one place but can emerge from relations among perceptual, memory and language agents.

Goals were handled by what Minsky called **difference engines**, an idea he took from Allen Newell and Herbert Simon's General Problem Solver. A difference engine compares the current state with a desired state and activates processes that reduce the difference. Complex goals break down into subgoals: making tea requires getting a cup, boiling water and finding the tea, each of which may need its own subgoals. Problem solving becomes coordination among knowledge, goals and strategies rather than the application of one universal rule.

## Conflict, Emotion and Reflection

Agents need not agree. One process says "eat the cake", another says "protect long-term health", and behaviour comes from how the conflict is resolved. Goals can be treated as competing processes, with the strongest coalition taking temporary control. There is no need for one indivisible will. Minsky also described **censors** and **suppressors**, mechanisms that learn to block lines of thought that have failed or caused trouble before, rather like learned inhibition. Learning, in this framework, changes which agents activate, inhibit and associate with one another, so that a successful strategy becomes easier to recruit next time.

To explain reflection, Minsky proposed layers of control. A "B-brain" watches the "A-brain", which deals with the world, and intervenes when it notices that the A-brain is stuck in a loop or confused. Higher layers could in principle watch the B-brain. This was an attempt to explain self-reflection and the learning of strategies without a mysterious inner observer.

Minsky rejected a sharp line between emotion and thinking. Emotional states, he argued, are large-scale modes that change which agents are active: a mood alters attention, memory retrieval and the strategies one tries. He developed this idea at length in his later book *The Emotion Machine* (2006). The self, similarly, becomes one more emergent pattern built from memories, goals and self-models, with no single self-agent at the centre. On consciousness Minsky was sceptical of any mysterious extra ingredient and preferred to look for ordinary cognitive processes, but the Society of Mind did not offer a full theory of subjective experience.

He was also deeply concerned with **commonsense knowledge**. A child knows that cups hold liquid, that objects fall and that people have goals, yet these facts are almost never stated explicitly. Minsky believed that formal AI systems failed largely because they lacked this vast background, and that useful knowledge is usually represented in several ways at once (verbal, visual, procedural) so that when one fails, another can take over.

## Strengths, Limits and Legacy

The theory emerged in the age of symbolic AI, and its agents are conceptual modules rather than neural units. Modern deep learning works very differently, yet both approaches share the rejection of one central intelligent unit. Minsky's agents also differ from Jerry Fodor's modules, described in *The Modularity of Mind* (1983). Fodor's modules were few, domain-specific and informationally sealed off, such as early vision; Minsky's agents were numerous, broad and constantly interacting. Neither should be confused with today's "AI agents", which are autonomous software systems with goals, tools and memory. Minsky's agents are subpersonal components inside one mind.

That distinction between levels matters. At the personal level, a person believes, decides and acts. At the subpersonal level, mechanisms process information. Explaining a decision through agents does not make the personal explanation useless: "the student studied because she wanted to pass" remains true even when we also describe the mechanisms underneath.

The theory's strength is that it makes distributed intelligence, the combination of specialised processes and internal conflict all seem natural. Its weakness is that decomposition can become arbitrary. How many agents are there, and what counts as one? An agent might be neuron-sized, circuit-sized or the size of a whole cognitive system, and Minsky's agents were functional abstractions rather than claims about anatomy. Without operational detail, the theory is hard to test. It also leaves open how so many agents coordinate and how information becomes widely available. Some AI systems, beginning with the Hearsay-II speech-understanding project of the 1970s, used a shared **blackboard** where specialised modules post partial results for others to read. Later theories of consciousness, such as Bernard Baars's global workspace theory (1988), propose something similar in the brain. The overlap with Minsky is conceptual; the theories are distinct.

The Society of Mind never became a unified theory of neuroscience, and few of its specific mechanisms have been confirmed in the brain. Its lasting contribution is a method. Do not explain intelligence by hiding another intelligence inside it. Break it down, and let the mind emerge from the interactions of processes simple enough to understand. The next essay takes this idea beyond Minsky's own architecture and asks how such a society might actually cooperate, compete and hold together.
