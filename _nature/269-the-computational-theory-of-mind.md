---
title: 'The Computational Theory of Mind'
date: 2026-03-07
description: "Fodor's language of thought, symbol systems, the implementation problem, the Chinese Room and Penrose's Gödel argument test whether thinking is computation."
permalink: /nature/269-the-computational-theory-of-mind/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 269
tags:
   - mind
   - cognition
   - representation
   - functionalism
   - artificial-intelligence
---

Computers transform representations according to rules. Minds also seem to transform representations: we perceive, we infer, we plan. This analogy became one of the founding ideas of modern cognitive science, the Computational Theory of Mind. In its broad form the theory says that cognition consists of computational operations over mental representations. It does not say that the mind is a desktop computer. The claim is more abstract: whatever the brain is made of, what it does when it thinks is a kind of computation.

## Symbols, Rules and the Language of Thought

The theory needs two ingredients. The first is representation. A mental state is about something, in the way a map represents a territory or a belief about rain is about rain. The second is computation, which works on the form of these representations. A formal system manipulates symbols according to their syntactic shape without looking at what they mean, just as a logic program applies a rule because a string has the right structure. The trick of the theory is to have both at once. If the syntax is set up correctly, then purely formal operations will respect the meaning: true premises lead to true conclusions.

A simple case shows how this works. From "All birds have wings" and "A robin is a bird", a symbolic system can derive "A robin has wings" by matching patterns, without knowing anything about birds. In general, reasoning can be modelled as a transformation in which rules produce a new representation from existing ones:

$$
R_1,R_2 \rightarrow R_3
$$

Planning fits the same picture. Given an initial state, a set of actions and a goal, the system searches for a path, which is exactly how AI planners work. Memory stores representations and retrieval feeds them into ongoing computation. Perception turns ambiguous sensory input into structured internal estimates, and motor control turns goal representations into motor commands. Cognition links input to output through internal states.

The classical version of this picture was shaped by early AI. Allen Newell and Herbert Simon built symbolic programs for problem solving, such as the Logic Theorist and the General Problem Solver. In their 1975 Turing Award lecture, published in 1976, they stated the *physical symbol system hypothesis*: a physical symbol system, made of symbol structures and processes that operate on them, has the necessary and sufficient means for general intelligent action. It was a bold claim, and it guided decades of AI research.

The philosopher Jerry Fodor gave the classical view its most influential form. In *The Language of Thought* (1975) he argued that thinking takes place in an internal language, sometimes called Mentalese, with its own syntax and compositional structure. Spoken languages express thoughts that are encoded more fundamentally in this inner code. Compositionality is the key property. A thought such as "John loves Mary" is built from reusable parts for John, loving and Mary. This explains two striking facts about human thought. One is productivity: from finite parts we can form an unlimited number of new thoughts. The other is systematicity, which Fodor and Zenon Pylyshyn stressed in 1988: anyone who can think "Alice admires Bob" can also think "Bob admires Alice". A symbolic architecture explains both by recombination.

## What It Takes to Implement a Computation

It helps to separate two versions of the theory. The weak version says that computational models are useful tools for explaining cognition. The strong version says that cognition literally is computation. The difference matters. A weather model computes, but the weather is not a computer. A successful computational model of memory does not by itself prove that memory is computation.

For the strong version, the brain must actually implement computational states and transitions, and this raises the implementation problem. Searle once claimed that, under some labelling, even the molecules in a wall could be described as running a word processor. If any physical system can be mapped onto any computation, then saying the brain computes says nothing. The standard answer is that implementation requires more than a labelling. The causal organization of the physical system must map onto the formal state transitions, and the mapping must hold under counterfactual conditions: the system would have behaved correctly on other relevant inputs too, not just on the one history that happened. A wall does not meet that standard; a working computer, and arguably a brain, does.

David Marr's three levels, from his 1982 book *Vision*, give a useful way to think about this. A neural circuit can be described at the computational level (what problem is being solved and why), the algorithmic level (which representations and procedures are used), and the implementation level (how neurons carry it out). These descriptions complement one another rather than compete.

## Challenges from Networks, Bodies and Meaning

Artificial neural networks challenged the classical picture in the 1980s. They store information in distributed numerical patterns rather than discrete symbols, and they compute through matrix operations, nonlinear transformations and dynamical updates. A concept becomes a vector-like pattern of activity. Yet networks are still computational systems, so the computational theory can survive without classical symbol manipulation. Human cognition may well combine symbolic structure, distributed representations and analog dynamics, and the theory need not insist on one format.

A more radical objection comes from dynamical systems theory, which describes cognition as continuous interaction in time rather than as discrete steps. Real-time motor coordination is its favourite example. The contrast may be overstated, since every physical computer is also a dynamical system. The real question is which description captures the relevant organization, and sometimes the dynamical one is more illuminating. Embodied and enactive theories go further. They point out that classical computationalism can make thought look detached from the body, and they stress sensorimotor loops, body shape and the environment. Some enactivists reject internal representation as the core of cognition altogether, arguing that meaning comes from skilled engagement with the world.

The deepest challenge concerns meaning itself. If symbols are defined only in terms of other symbols, where does their meaning come from? Stevan Harnad called this the *symbol grounding problem* in 1990, and embodiment is one proposed answer. John Searle's Chinese Room argument (1980) pressed the point earlier. A person who speaks no Chinese sits in a room and follows a rulebook for matching Chinese symbols to other Chinese symbols. To people outside, the answers look fluent, but the person understands nothing. Searle concluded that syntax is not sufficient for semantics, and that simulating a mind is not the same as having one. Defenders offered several replies. The *systems reply* says that the person does not understand Chinese, but the whole system of person, rulebook and room might. The *robot reply* says that real understanding requires perception, action and causal contact with the world, so a symbol manipulator inside a robot might understand in a richer sense. The *brain simulator reply* asks what happens if the program simulates every relevant brain process. Searle rejected all three, and the debate shows how far intuitions about understanding diverge.

Consciousness is a further question. Even if all cognition is computational, computation may explain report, reasoning and access to information without explaining subjective experience. Some theories identify consciousness with computational functions such as global availability or self-monitoring; others think something is still left out.

## Limits and Lasting Value

The strong computationalist holds that the right computation is sufficient for mind, which implies substrate independence: a digital system could, in principle, think. A separate question is whether computation is necessary for mind, and whether some minds could arise from noncomputational physical processes. That remains speculative. If cognition is Turing-computable, then a universal computer could in principle simulate it, but such a simulation might be astronomically expensive. Computability does not imply feasibility.

Some philosophers have argued that human minds are not computable at all. J. R. Lucas in 1961, and Roger Penrose in *The Emperor's New Mind* (1989), used Gödel's incompleteness theorems: a consistent formal system with rules a computer could check and enough arithmetic cannot prove its own Gödel sentence, yet a human mathematician can supposedly see that it is true. Critics answer that humans are not known to be consistent, and that we cannot know the consistency of whatever formal system describes us, so the argument does not go through. Penrose's further suggestion that the brain uses noncomputable quantum processes has no established evidence behind it. Ordinary neuroscience does not need hypercomputation.

Despite these disputes, computational models have explained real phenomena. Reinforcement learning models describe how dopamine neurons signal prediction errors, models of sensory coding describe how the visual system compresses information, and decision models predict reaction times and choices. The theory's lasting contribution is to treat cognition as the structured transformation of information, which made mental processes something science could model and helped to launch cognitive science. Its limits are just as clear. Brains are embodied, plastic, metabolic and developing, and a simple computer metaphor can hide all of this. Modern computational approaches, from probabilistic inference and predictive processing to neural networks and dynamical models, are far broader than the symbolic AI where the theory began. The open questions concern meaning, the body and consciousness, and they lead naturally to theories in which the thinking system extends beyond the brain into the body and the world.
