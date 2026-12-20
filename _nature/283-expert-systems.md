---
title: 'Expert Systems'
date: 2026-03-21
description: "DENDRAL, MYCIN and XCON show rule-based expert systems capturing specialist knowledge and explaining themselves, then failing on brittleness and upkeep."
permalink: /nature/283-expert-systems/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 283
tags:
   - expert-systems
   - artificial-intelligence
   - knowledge-representation
   - inference
   - symbols
---

What if intelligence is not mainly about general reasoning, but about knowing the right things? Early AI hoped that general problem-solving procedures, like those of the Logic Theorist and the General Problem Solver, might be enough. Real expertise turned out to look different. A doctor, an engineer or a geologist does not solve problems from logic alone. They rely on specialised concepts, known exceptions and rules of thumb built up over years. In the 1970s and 1980s this insight drove one of the most important phases of artificial intelligence: **expert systems**, programs that tried to capture the knowledge of specialists in a form a machine could use. Edward Feigenbaum, one of the field's founders, called this the knowledge principle: a system's power comes mainly from the specific knowledge it holds, not from its reasoning method.

## How an Expert System Works

A classical expert system has three main parts: a knowledge base, an inference engine and a user interface, often with modules for explanation and for handling uncertainty. The knowledge base stores facts and, above all, IF–THEN rules. A simplified medical rule might read:

```text
IF fever
AND cough
THEN consider respiratory infection
```

Real rules were much more detailed and carried conditions, exceptions and degrees of confidence. Such rules are called production rules, and the production-system architecture, which matches conditions against a working memory and fires actions, also became a standard model in cognitive science.

The inference engine decides which rules apply. With forward chaining it starts from the known facts and keeps firing rules until it reaches a conclusion or no new facts appear, which is data-driven reasoning. With backward chaining it starts from a hypothesis and asks what would have to be true for it to hold, then tests those conditions in turn, which is goal-driven reasoning. When several rules match at once, the engine needs a conflict-resolution strategy, for example preferring the more specific rule, the one triggered by the most recent fact, or the one with the highest confidence. In large rule bases this ordering can quietly change the system's behaviour.

## Three Famous Systems

DENDRAL, begun at Stanford in 1965 by Edward Feigenbaum, Joshua Lederberg and Bruce Buchanan with the chemist Carl Djerassi, helped chemists work out molecular structures from mass spectrometry data. Its strength came from the chemists' knowledge about which fragments a molecule is likely to produce, not from clever generic search. It established the central idea of the field: domain knowledge can matter more than search power.

MYCIN, developed at Stanford in the 1970s mainly by Edward Shortliffe, advised on bacterial blood infections and meningitis and recommended antibiotic treatment. It used several hundred rules and reasoned mostly by backward chaining, asking the physician questions as it went. Because medical evidence is uncertain, MYCIN combined degrees of support using **certainty factors**. These were not standard probabilities but a practical engineering device, and later analysis showed they could behave inconsistently. In a 1979 evaluation, in which outside experts judged treatment recommendations without knowing their source, MYCIN's choices were rated as acceptable at least as often as those of the Stanford infectious-disease specialists. Yet it was never used in routine clinical care, partly because of legal and ethical questions about responsibility and partly because entering data at a terminal was slow in the hospitals of the time.

XCON, originally called R1, was written by John McDermott at Carnegie Mellon University for Digital Equipment Corporation and went into use around 1980. It configured orders for DEC's VAX computers, choosing compatible cabinets, cables and components, a task that had caused costly errors when done by hand. It grew to thousands of rules and became the best-known commercial success of the field, showing that expert systems could leave the research lab.

## Explanation as a Strength

A major advantage of expert systems is that they can explain themselves. A system can report which rules fired and which facts supported a conclusion: conclusion C was reached because rule 17 applied to facts A and B. In high-stakes domains such as medicine, this trace lets a professional check the reasoning rather than accept a bare verdict, and symbolic rules remain far easier to inspect than the weights of a neural network.

Transparency, however, does not guarantee correctness. A clearly stated bad rule is still a bad rule. An expert system is only as good as its knowledge, the way that knowledge was encoded and the validity of its inference, so interpretability is no substitute for testing. Formalising expertise also does not make it neutral. If human experts hold outdated assumptions or institutional biases, a rule base can preserve them in a form that looks objective. On the positive side, encoded rules act as institutional memory: when experienced staff retire, their procedures stay in the system.

## Why the Boom Ended

Building an expert system meant extracting knowledge from specialists, a process called **knowledge engineering**. The knowledge engineer had to find out which rules experts use, which exceptions matter and how decisions are justified. This proved slow and expensive, because experts often cannot say what they know. A senior clinician may recognise a pattern instantly without being able to list every cue behind the judgement. This difficulty became known as the knowledge acquisition bottleneck.

Even when rules could be written down, they did not stay manageable. In rich domains rules interact; one exception requires a new rule, and then an exception to that exception appears. Large rule bases can contain contradictions, with one rule supporting a conclusion and another its negation. Domains also change: medical guidelines are revised and product lines are replaced, and XCON needed a permanent team just to keep its rules up to date. A static system quietly goes out of date.

The deepest problem was brittleness. Expert systems could perform at a high level inside their encoded domain and fail abruptly at its edges, because they assumed that their knowledge base contained everything that mattered. A medical system might know a great deal about infections but nothing about everyday physical facts or a patient's social situation, which any human doctor takes into account. Its symbols also had meaning only through the person typing in the data: if an input was misclassified, perfect inference over the wrong symbols still produced the wrong answer. A rule that works in one hospital may also fail in another with a different population or workflow, because expertise is tied to its context.

During the 1980s expert systems attracted heavy commercial investment, and many companies set up AI departments. By the end of the decade high maintenance costs, brittleness and inflated expectations had produced widespread disappointment. The collapse of the specialised Lisp machine market in 1987 is often taken as the start of the second AI winter. The failure did not show that symbolic reasoning was useless. It showed that hand-coded knowledge scales poorly, that open worlds are hard to describe in advance and that systems need to adapt. Those lessons pushed the field towards machine learning, which asks whether a system can discover useful patterns from data instead of being told them.

## The Legacy Today

The ideas behind expert systems have not disappeared; they have been absorbed into hybrid designs. Explicit rules are still the right tool for regulatory compliance, safety constraints and business logic, where decisions must be predictable and auditable. Many enterprise systems combine knowledge graphs, rule engines and machine learning, for example a neural model that extracts facts from documents and a rule engine that checks them against constraints. Modern clinical decision support systems mix guidelines, rules and statistical models, and they follow MYCIN's practical lesson that supporting a clinician is far easier to justify than replacing one.

Expert systems taught AI that intelligence depends on large amounts of structured knowledge, and they also showed the limits of writing that knowledge by hand. Rules work well when the world is narrow, stable and well understood. The tension they exposed, between the clear explanations of rules and the flexibility of learned models, is still unresolved, and much current research is an attempt to get both at once.
