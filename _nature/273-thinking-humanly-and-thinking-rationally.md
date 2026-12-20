---
title: 'Thinking Humanly and Thinking Rationally'
date: 2026-03-11
description: "Cognitive models like ACT-R and Soar aim to think like people, while logic and decision theory aim at ideal reasoning, and bounded rationality joins them."
permalink: /nature/273-thinking-humanly-and-thinking-rationally/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 273
tags:
   - artificial-intelligence
   - rationality
   - cognition
   - logic
   - thought
---

What should artificial intelligence imitate: human thought, or ideal rational thought? The two are not the same. Humans are intelligent, but also biased and limited. A machine built to think exactly like us may inherit our mistakes, while a machine built to reason perfectly may stop resembling us at all. Stuart Russell and Peter Norvig's standard textbook, *Artificial Intelligence: A Modern Approach*, organizes the history of the field around four goals: thinking humanly, thinking rationally, acting humanly and acting rationally. This essay looks at the two that concern thought. The difference between them is the difference between describing how minds work and prescribing how they ought to work.

## Thinking Humanly: AI as Cognitive Science

Thinking humanly asks how people actually think. The goal is descriptive: build models that reproduce human cognitive processes. A good cognitive model does not only give the right answer. It also predicts how long people take to decide, which mistakes they make and which choices they prefer. Success means resemblance to human cognition, not perfect performance. Human error therefore becomes data. If people make a systematic mistake, a human-like model should sometimes make it too, even though an ideal reasoner would avoid it.

Mental arithmetic is a simple example. People do not multiply large numbers with exact, unlimited-precision arithmetic. We use learned procedures, hold a few digits in working memory and take shortcuts, and we make more errors and take longer as the numbers grow. A psychologically realistic model should show the same limits. This is why AI in this tradition overlaps with psychology and uses experiments, behavioural data and neuroscience to constrain its models. Allen Newell and Herbert Simon worked this way in the late 1950s with their General Problem Solver. They were less interested in whether the program solved puzzles than in whether its step-by-step reasoning matched the transcripts of people thinking aloud while solving the same puzzles.

This approach later produced cognitive architectures, which try to capture the general structure of the mind in one system. ACT-R, developed by John Anderson at Carnegie Mellon University, models cognition as a set of interacting modules for memory, goals and perception, coordinated by production rules of the form "if this condition holds, do this". It is designed to predict the timing of behaviour and the course of learning, and it has been fitted to many laboratory tasks. Soar, created by John Laird, Allen Newell and Paul Rosenbloom in the early 1980s, aims more broadly at general intelligent behaviour. It represents every task as search in a problem space and learns by storing the results of its own problem solving as new rules.

Thinking humanly can also mean modelling the brain itself. Artificial neural networks were originally inspired by neurons, although modern networks are often much less biologically faithful than their name suggests. This raises the question of levels. A model can be human-like at the level of behaviour, at the level of cognitive algorithms, or at the level of neural mechanisms, and these need not coincide. A model that reproduces behaviour but relies on mechanisms no brain could use may be good psychology and poor neuroscience.

## Thinking Rationally: From Logic to Decision Theory

Thinking rationally asks a different question: what conclusions should a correct reasoner draw? The goal is normative, and the classical ideal is logic. Aristotle's syllogisms already captured valid patterns of reasoning: from "All humans are mortal" and "Socrates is human" it follows that "Socrates is mortal", whatever the subject matter. In 1854 George Boole called his algebra of logic *The Laws of Thought*. Early AI researchers such as John McCarthy took up the same hope. If knowledge could be written in formal logic, a machine could derive valid conclusions automatically. Logic offered precise standards of validity, consistency and proof, which made it very attractive.

But logic is not all of rationality. Real decisions involve uncertainty, incomplete information and changing goals. If the clouds are dark, will it rain? Logic cannot settle the question, but probability can say how likely rain is. Bayesian reasoning provides a normative framework for updating degrees of belief in the light of evidence, and it broadens rational thinking beyond deduction. Rational thought must also lead to choices, and decision theory combines probabilities with utilities to evaluate actions by their expected consequences. In a simplified form:

$$
EU(a)=\sum_s P(s\mid a)U(s)
$$

The expected utility of an action $$a$$ is the sum, over possible outcomes $$s$$, of the probability of each outcome given the action times its utility. The rational choice is the action with the highest expected utility.

The trouble is that perfect rationality is expensive. Computing the best action may require enormous search, exact probabilities and complete utilities, and no real system has these. Herbert Simon's idea of bounded rationality applies to machines as much as to people: both have finite time, memory and computing power. A more realistic ideal, which Samuel Gershman, Eric Horvitz and Joshua Tenenbaum described in 2015 as *computational rationality*, is to choose the best reasoning strategy given those limits, treating thought itself as an action with a cost. A rational system must then reason about its own reasoning. How long should it think? Is more computation worth it? A perfect analysis that arrives too late can be the irrational choice.

## Where the Two Ideals Meet

Bounded resources bring the two ideals closer. People use heuristics because exhaustive reasoning is costly, and some of our biases may be side effects of strategies that work well under limited resources. Gerd Gigerenzer and his colleagues have argued that simple heuristics can be *ecologically rational*. The recognition heuristic, for instance, says that if you recognize one of two cities and not the other, you should guess that the recognized city is larger. In environments where recognition correlates with size, this rule performs about as well as far more complex methods. A heuristic is not automatically irrational; whether it works depends on the structure of the environment. Rationality, in other words, has several senses. A system can break a formal norm and still succeed in practice, while a formally perfect system may be useless if it cannot act in time.

Still, the two goals answer different questions, and the same behaviour can count as success under one and failure under the other. In Amos Tversky and Daniel Kahneman's famous 1983 experiment, people read about Linda, a former philosophy student concerned with social justice, and many judged "Linda is a bank teller and active in the feminist movement" more probable than "Linda is a bank teller". That is impossible, since a conjunction can never be more likely than one of its parts. A model that reproduces this conjunction fallacy is a success for cognitive psychology and a failure for a decision-support system. Evaluation depends on purpose.

Equally, a machine can solve a problem with a method no human could follow in their head. If the answer is correct and efficient, the method is rational without being human-like, and AI does not need to imitate cognition to succeed. Yet radically nonhuman reasoning can be hard for people to understand, and in medicine, law and science people need to check and trust the reasoning, not only the output. Correct inference is not the only design value.

Rationality is also relative to goals. A rational agent does not need to know everything; it needs to make good use of the evidence it has. But a perfectly logical system pursuing a bad objective can behave disastrously, and good inference cannot replace the choice of good values. An action can be instrumentally rational and still morally wrong, because maximizing a goal does not tell us which goals are worth maximizing. That question lies outside rationality in the narrow sense.

Thinking humanly is mostly a scientific project, aimed at understanding minds, while thinking rationally is mostly an engineering project, aimed at building good reasoners, and AI contains both. Modern AI has moved away from strict logical deduction toward probabilistic inference, optimization and learning, and some systems try to be both psychologically plausible and rationally effective, with the balance set by the application. Humans are adapted, bounded reasoners who only approximate the norms that formal systems describe. A machine can imitate us, improve on us, or follow another design entirely. Both of these approaches judge a system by its thinking, however. The other two goals in Russell and Norvig's scheme judge it by what it does.
