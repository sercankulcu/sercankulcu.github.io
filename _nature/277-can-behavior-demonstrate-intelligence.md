---
title: 'Can Behavior Demonstrate Intelligence?'
date: 2026-03-15
description: "Clever Hans, shortcut learning and benchmark contamination show that behaviour is necessary evidence of intelligence but rarely enough on its own."
permalink: /nature/277-can-behavior-demonstrate-intelligence/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 277
tags:
   - intelligence
   - behavior
   - artificial-intelligence
   - cognition
---

We never observe another mind directly. We see speech, actions, mistakes and changes of course, and from these we infer intelligence. The previous piece showed how Turing built a whole test on that inference. This one asks how strong the inference really is. Can behaviour demonstrate intelligence, or can intelligent-looking behaviour be produced without anything we would want to call understanding?

## Evidence Is Not Identity

Behaviour clearly matters. A system that cannot learn, solve problems, adapt or respond sensibly is hard to call intelligent, so observable performance is indispensable evidence. But evidence is not the same thing as what it is evidence for. The same output can come from very different mechanisms, and a memorised answer can look exactly like a reasoned one.

Philosophers call this underdetermination. Suppose two systems answer every question on a test correctly. System A reasons from a general model of the subject; system B retrieves stored answers. Their outputs match, but their competence does not. Block's imagined lookup table, discussed with the Turing Test, is the extreme case: perfect conversation with no reasoning behind it. Behaviour on a fixed set of questions underdetermines the mechanism that produced it.

The way out is not to give up on behaviour but to ask more of it. What separates A from B is what would happen on questions that were not on the test. A system that really understands should cope with new combinations, changed rules, missing information and situations unlike its training. All of these are ways of asking one question: does the competence extend beyond the cases we happened to observe? Philosophers would say intelligence is a disposition, a capacity to behave well across many possible situations, not only the actual one. Calling someone intelligent does not mean they are solving a problem right now; it means they could. Any test is a small sample of that capacity, and the art of evaluation lies in choosing the sample well. Sometimes a single observation is enough. If an agent solves a genuinely new and difficult problem with no chance of having seen it before, that one success says a lot. Context, not quantity, decides how much a piece of behaviour proves.

## How Tests Mislead

The best-known warning comes from a horse. In Berlin in the early 1900s, Clever Hans appeared to do arithmetic, tapping out answers with his hoof while his owner, Wilhelm von Osten, asked the questions. In 1907 the psychologist Oskar Pfungst showed that Hans was reading tiny, unintentional changes in the questioner's posture and face: he stopped tapping when the people watching relaxed. When the questioner did not know the answer, or Hans could not see him, the arithmetic vanished. Nobody was cheating. The behaviour was real, but its explanation was not the one everyone assumed. The lesson for animal research was experimental control: to attribute intelligence, rule out the simpler explanations first.

Machine learning has its own Clever Hans cases. Image classifiers have been found to recognise wolves by the snow in the background, or to rely on watermarks and hospital-specific markings in medical scans rather than the object or disease itself. Researchers call this **shortcut learning**: the system finds a feature that predicts the label more easily than the intended concept does. On the test set, accuracy looks excellent. On new data without the shortcut, it collapses. The behaviour was right for the wrong reason.

Benchmarks create a second trap. When developers optimise directly for a benchmark, scores can rise without the broader ability improving, an example of Goodhart's law: a measure that becomes a target stops being a good measure. Modern language models add contamination, since benchmark questions or close variants may have appeared in their training data, turning a test of reasoning into a test of recall. Private test sets help, but secrecy alone does not guarantee that the test measures what it claims. Psychometrics calls this construct validity, and a "reasoning benchmark" may partly measure vocabulary, memory or skill with answer formats. Good evaluators therefore act like Pfungst. They search for failure on purpose, with edge cases, contradictions and new combinations, and they look beyond final accuracy at learning curves, confidence and the pattern of errors. Two systems with the same score can fail in revealing ways. Human errors tend to cluster where the load on memory and attention is high or the question is ambiguous, while machine errors often cluster around unfamiliar data or small changes in wording.

## Looking Inside

Behaviour can be supplemented by looking at mechanism. Interpretability methods try to show whether a model relies on relevant features or on accidental correlations. Causal intervention goes further: change an internal component and see whether the behaviour changes as predicted. This is stronger evidence than passive observation, and the combination of behavioural testing, internal analysis and causal experiment mirrors the methods of cognitive neuroscience. None of these tools is perfect, but together they narrow the gap between what a system does and why it does it.

The history of psychology shows why both sides are needed. Classical behaviourism tried to build a science from observable behaviour alone. It gained rigour but struggled to explain memory, language and planning, and cognitive science brought internal states back. Functionalism offers a middle position: a mental state is defined by its causal role, by how it connects inputs, other internal states and future behaviour. On this view behaviour matters a great deal, but as part of a structure, not as a list of outputs. Chomsky's distinction between competence and performance in linguistics points the same way. A person may know a language perfectly and still stumble when tired, distracted or under stress. A machine, too, may have abilities hidden by a poor interface or limited resources. What we observe always mixes ability with circumstance.

There is also the question of where intelligence sits. Intelligent agents use tools: they search, calculate and write code, and this should not count against them, since humans think with notebooks, calculators and books. But if one component of a system does all the hard reasoning, credit belongs there or to the whole architecture. An ant colony finds efficient routes although no ant understands the route, and a team can solve problems no member could solve alone. Human intelligence is also scaffolded by language, culture and institutions, so a test of an isolated individual may underestimate what that person can really do.

## Understanding and Consciousness

Does intelligent behaviour prove understanding? Not necessarily. Understanding seems to require robust representations, a model of causes and some connection between symbols and the world, and these too can only be inferred, from behaviour and from mechanism. For consciousness, behaviour is even less decisive. A system might act intelligently without any subjective experience, and performance alone gives no direct access to what, if anything, it is like to be that system.

We do infer consciousness in other humans from behaviour, but there the inference is supported by shared biology, development and evolutionary history. With animals we have some of that support, and behavioural evidence has become scientifically powerful, as long as experiments rule out the Clever Hans explanations. With machines the architecture may be completely different, so behavioural similarity counts for less and calls for more caution. This suggests that intelligence attribution should be graded rather than all-or-nothing. A system can show narrow competence, broad competence or robust adaptation, and our confidence should grow with the evidence.

So behaviour is necessary evidence for intelligence but rarely sufficient on its own. The useful question is not only what a system did, but what capacity made the behaviour possible, and whether that capacity holds up when the situation changes, the shortcuts disappear and someone looks inside. One of the earliest capacities AI tried to build was the ability to search through possible actions without checking every one, and that is where the next piece begins.
