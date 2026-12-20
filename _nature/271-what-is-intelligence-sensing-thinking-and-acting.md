---
title: 'What Is Intelligence? Sensing, Thinking, and Acting'
date: 2026-03-09
description: "Intelligence is framed as a closed loop of sensing, thinking and acting toward goals, using Legg and Hutter, search, learning, the g factor and No Free Lunch."
permalink: /nature/271-what-is-intelligence-sensing-thinking-and-acting/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 271
tags:
   - intelligence
   - cognition
   - evolution
   - agency
   - artificial-intelligence
---

Intelligence is one of those words that seems obvious until we try to define it. We call a person intelligent, but also an octopus, a chess program and an ant colony. It is not clear that we mean the same thing each time. This piece argues for one way of holding these cases together: intelligence is the ability of a system to use information about its world to reach its goals, and to keep reaching them when the world changes. On this view, intelligence is not a single faculty but a loop of sensing, thinking and acting, and it is always intelligence about some environment.

## A Loop, Not a Faculty

A widely used family of definitions describes intelligence as the ability to achieve goals across a range of environments. A more intelligent system succeeds more reliably and in more varied situations. Shane Legg and Marcus Hutter, who surveyed dozens of definitions in 2007, found that most share three features: an agent, an environment, and success measured by goals. They then gave a formal version, which they called universal intelligence. An agent $$\pi$$ is scored by its expected performance $$V_{\mu}^{\pi}$$ in every computable environment $$\mu$$, with simpler environments counting more:

$$
\Upsilon(\pi) = \sum_{\mu} 2^{-K(\mu)} V_{\mu}^{\pi}
$$

Here $$K(\mu)$$ is the Kolmogorov complexity of the environment, the length of the shortest program that describes it. Because $$K$$ cannot be computed, the formula is not a practical test, but it makes the core idea precise: intelligence is broad competence, not skill at one task.

Every part of the loop matters. Sensing comes first, through eyes and ears or cameras and microphones, because without information action is blind. But sensing only produces signals. A camera delivers pixels, while an agent needs objects, motion, depth and some sense of what is relevant. Perception is the work of turning signals into this kind of structure. Thinking then covers inference, prediction, problem solving and planning. Finally, intelligence becomes visible only through action. Even a perfect model of the world is useless if it cannot guide what the agent does next.

The loop must also be closed. An intelligent system acts, observes the consequences and updates, and a system that cannot use feedback cannot adapt. This was the central insight of cybernetics, which Norbert Wiener named in 1948 as the study of control and communication in animals and machines. From that angle, intelligence is effective control under uncertainty: keeping a system in desirable states despite noise, change and limited information. The connection between cybernetics and early AI is deep.

## Reacting, Planning and Learning

Not all intelligent behaviour requires deliberation. A fly avoids a swatter through a fast sensorimotor reflex, and a skilled driver reacts before forming any conscious plan. These reactive loops are fast, cheap and often highly adaptive. Deliberative intelligence is slower but more flexible. It uses explicit models, memory and mental simulation to build an action sequence before carrying it out, which requires a model of consequences, a goal and a way to evaluate options. Most capable systems, human and artificial, combine both modes.

Much deliberation can be described as search. A problem exists when the current state and the desired state are separated by steps we do not yet know, and solving it means finding a path through a space of possibilities: chess moves, routes, plans or proofs. The difficulty is combinatorial explosion, since the number of possibilities grows very quickly. Heuristics are what make search feasible. A strong chess player, human or machine, does not examine every move equally but concentrates on the promising ones.

Learning is what separates adaptive intelligence from fixed competence. A learning system changes its future behaviour based on experience, without being reprogrammed for each new case. The real test is generalization: success on cases it has never seen. Memorizing examples is not enough; the system must extract regularities. Transfer goes one step further, carrying knowledge learned in one context into another. Humans are often good at transferring abstract structure, while machine systems vary widely. This is also why intelligence can be described as compression. Instead of storing every case, a powerful learner finds a compact model, and a compact model supports prediction: if I do X, what happens?

The body shapes what all this requires. A bird has to solve flight control, while a human has to solve manipulation and social communication. A capability valuable in one environment may be useless in another, so intelligence should always be judged relative to goals, environment and constraints.

## What Intelligence Is Not

Several things often confused with intelligence turn out to be only ingredients. Knowledge helps, but a database can store vast amounts of information without doing anything intelligent. Speed helps, but a pocket calculator multiplies faster than any person and has no broad cognition. Memory helps, yet perfect memory is neither necessary nor sufficient. Human intelligence depends heavily on abstraction, compression and even forgetting.

Narrow excellence is not general intelligence either. In 1997 IBM's Deep Blue defeated the world chess champion Garry Kasparov, and chess engines now outplay every human, yet they cannot cook a meal or cross a room. General intelligence means competence across many tasks through transfer, abstraction and adaptation, and human intelligence is still unusually general compared with most engineered systems.

Intelligence also differs from rationality and from consciousness. People often break the rules of formal rationality while remaining clearly intelligent. Real agents have limited time, memory and computation, so optimal action is often out of reach. Herbert Simon called this bounded rationality and suggested in 1956 that real agents *satisfice*: they look for a solution that is good enough. That can be the more intelligent choice. As for consciousness, a chess engine performs intelligent tasks without any evidence that it experiences anything. Machines make the question unavoidable. If a system learns, plans and adapts but has no experience, most functional definitions still call it intelligent, and whether it understands what it does remains a separate question.

Language is not required either. Many animals plan and learn without it, although language greatly expands abstraction and communication. Nor is intelligence limited to puzzles. Humans live in social worlds, where intelligence includes cooperation, deception, negotiation, empathy and understanding norms. Emotional intelligence, the recognition and regulation of emotion, is less precisely measured than other abilities, but social and emotional skill clearly affects how well people act. Intelligence can even belong to groups. Scientific communities, markets and teams can outperform their members, and an ant colony finds short routes to food that no single ant knows.

## Measuring It, and Why Environments Matter

Psychology offers the best-studied measures of intelligence, but they are measures for humans. In 1904 Charles Spearman noticed that people who do well on one kind of mental test tend to do well on others, and he called the common statistical factor *g*. This general factor is one of the most robust findings in psychology, but it does not prove that intelligence is a single indivisible faculty. IQ tests are designed to measure specific constructs in human populations and cannot simply be applied to animals or machines. Howard Gardner's theory of multiple intelligences (1983), with linguistic, spatial, musical and other kinds, became very influential in education, but its standing as a psychometric theory is disputed. A cautious view treats intelligence as a structured cluster of abilities, where different systems have different profiles and comparisons need several dimensions.

Mathematics adds an important limit. The No Free Lunch theorems, published by David Wolpert and William Macready in 1997, show that averaged over all possible problems, no optimization algorithm performs better than any other. An algorithm can only do well by fitting the structure of the problems it actually meets. Every intelligent system therefore has inductive biases. Humans bring priors shaped by evolution and development, and machines bring their architectures and training objectives. Learning never starts from complete neutrality.

This brings the argument back to its starting point. Intelligence is the capacity to perceive, learn, model, reason and act under uncertainty and limited resources, and it works only because the world has regularities to exploit. Where there is structure, a model can help; where there is none, there is nothing to learn. Different systems realize this capacity in very different ways, which raises the next problem: how to compare human, animal and machine intelligence without making humans the measure of everything.
