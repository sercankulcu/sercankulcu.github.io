---
title: 'Reasoning'
date: 2026-02-23
description: "Deduction, induction and abduction meet the Wason task, the Linda problem, base-rate neglect and motivated reasoning, showing reasoning as bounded."
permalink: /nature/257-reasoning/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 257
tags:
   - reasoning
   - cognition
   - inference
   - rationality
   - decision-making
---

Reasoning connects what we know to what we conclude. We reason whenever we ask what follows from something, what probably happened, what we should do, or which explanation best fits the evidence. Formal logic and probability theory give standards for these moves; human cognition supplies the actual machinery that carries them out. The two are related, but they are not the same thing, and much of the psychology of reasoning is the study of the gap between them.

## Kinds of inference

An inference moves from premises to a conclusion, and the move can take several forms. **Deduction** aims at necessity: if the premises are true and the argument is valid, the conclusion must be true. All mammals are warm-blooded; whales are mammals; therefore whales are warm-blooded. **Induction** generalizes from evidence: every sample of this metal we have tested expanded when heated, so this metal probably expands when heated in general. The conclusion is likely, but not logically guaranteed. **Abduction**, a term from Charles Sanders Peirce, looks for a plausible explanation: the ground is wet, so perhaps it rained. Abduction drives diagnosis, scientific hypothesis and most everyday thinking, and it is always open to rival explanations; a sprinkler also wets the ground. When uncertainty can be measured, **probabilistic reasoning** gives a formal framework, and Bayesian reasoning in particular describes how beliefs should be updated as evidence arrives.

It is important to keep two kinds of theory apart. A **normative** theory says how reasoning ought to work; logic and probability are normative. A **descriptive** theory says how people actually reason, which is the job of psychology. Mixing the two produces errors in both directions: assuming people must think logically because logic is correct, or concluding that logic is irrelevant because people often ignore it.

People are not theorem provers. We rarely derive conclusions by applying formal rules step by step. Instead we use heuristics, examples, analogies and, as Philip Johnson-Laird's theory proposes, mental models: we imagine situations in which the premises are true and accept a conclusion if it holds in all of them. This is efficient, but when we fail to imagine an alternative possibility, we accept conclusions that do not follow.

## Where reasoning goes wrong

A good example is the **Wason selection task**, introduced by Peter Wason in 1966. Four cards show E, K, 4 and 7. Each has a letter on one side and a number on the other. Which cards must you turn over to test the rule "If a card has a vowel on one side, it has an even number on the other"? Most people choose E, or E and 4. The correct answer is E and 7, because only a vowel behind the 7 could break the rule. Yet when the same logical structure is put into a familiar social rule, such as "If a person is drinking beer, they must be over 18", with cards showing "beer", "cola", "25" and "16", most people correctly check the beer drinker and the 16-year-old. Reasoning depends heavily on content.

The underlying logic is the conditional. From

$$
P\rightarrow Q
$$

and $$P$$, we may infer $$Q$$; this is **modus ponens**. From $$P\rightarrow Q$$ and $$\neg Q$$, we may infer $$\neg P$$ (modus tollens), which is exactly the step most people miss with the 7 card. A common invalid move is **affirming the consequent**: from $$P\rightarrow Q$$ and $$Q$$, concluding $$P$$. If it rained, the ground is wet; the ground is wet; so it rained. The sprinkler shows why this fails.

Several other biases are well documented. **Confirmation bias** is the tendency to seek and interpret evidence in ways that support existing beliefs. **Belief bias** is judging an argument by whether its conclusion seems believable rather than whether it is valid: "All flowers need water; roses need water; therefore roses are flowers" sounds fine but is invalid, while a valid argument with an odd conclusion feels wrong. People do better on syllogisms when the content is familiar and when the problem places little load on working memory, which must hold premises, intermediate steps and alternatives at once. Add time pressure or distraction, and reasoning becomes more heuristic. Rationality, in other words, depends on resources, which is the core of Herbert Simon's idea of bounded rationality, already met in [the essay on goals](/nature/255-goals-and-motivation/).

In the 1970s Amos Tversky and Daniel Kahneman catalogued the shortcuts people use when judging probability. With the **availability heuristic**, events that come easily to mind seem more likely, so dramatic accidents are overestimated and common but quiet risks are underestimated. With **representativeness**, people judge probability by similarity to a stereotype, neglecting base rates and sample size. With **anchoring**, an initial number pulls later estimates toward it even when it is irrelevant: in one of their experiments, participants who saw a wheel of fortune stop at 10 gave a median estimate of 25 percent for the share of African countries in the United Nations, while those who saw 65 gave 45 percent.

Their most famous problem describes Linda, a 31-year-old philosophy graduate who was deeply concerned with discrimination and social justice. Asked which is more probable, that Linda is a bank teller or that she is a bank teller and active in the feminist movement, most people chose the second. But a conjunction can never be more probable than either of its parts:

$$
P(A\land B)\leq P(A)
$$

Judging $$P(A\land B)>P(A)$$ is the **conjunction fallacy**. A coherent story overpowered the rules of probability.

**Base-rate neglect** is especially costly in medicine and law. Suppose a disease affects 1 percent of people, a test detects it 90 percent of the time, and it gives a false positive for 9 percent of healthy people. If you test positive, what is the chance that you are ill? Many people, including many doctors in studies by Gerd Gigerenzer and others, answer around 90 percent. Bayes' theorem gives the answer:

$$
P(H\mid D)=\frac{P(D\mid H)P(H)}{P(D)}
$$

Here

$$
P(\text{ill}\mid +)=\frac{0.9\times 0.01}{0.9\times 0.01+0.09\times 0.99}\approx 0.09
$$

so the chance is only about 9 percent. Among 1,000 people, about 9 of the 10 who are ill test positive, but so do about 89 of the 990 who are healthy. The vivid positive result overwhelms the quiet background fact that the disease is rare. The difficulty in real life is usually not the formula but assigning realistic probabilities.

How a choice is described also matters. A treatment with "90% survival" feels better than one with "10% mortality", though they say the same thing. Kahneman and Tversky's **prospect theory** (1979) models one source of such effects, **loss aversion**: losses weigh more heavily than equal gains, so people deviate systematically from the ideal of maximizing expected utility.

## Reasoning in the service of other goals

Reasoning does not always aim at truth. In **motivated reasoning**, people defend their identity, status or earlier commitments, often without noticing, and intelligence can then become a tool for rationalization. In a 2013 study, Dan Kahan and colleagues gave people a tricky table of data. When it described a skin cream, the most numerate participants interpreted it best. When the same numbers described gun control, the most numerate participants were the most polarized, interpreting the data correctly mainly when it supported their political views. Later attempts to repeat the study have had mixed results, but the warning is reasonable. Reasoning ability and intellectual honesty are different things.

Good reasoning is therefore partly a disposition. It includes seeking evidence that could disconfirm a belief, considering alternatives, and evaluating the strongest version of an opposing view rather than a weak caricature, a habit sometimes called steelmanning. Karl Popper's question for scientific theories works for personal beliefs too: what evidence would change my mind? If the honest answer is "nothing", the belief has become insulated from evidence.

Probability gives a precise sense of what counts as evidence. An observation $$D$$ supports hypothesis $$H_1$$ over $$H_2$$ when it is more expected under $$H_1$$, and the **likelihood ratio**

$$
\frac{P(D\mid H_1)}{P(D\mid H_2)}
$$

measures how strongly. A cough is weak evidence for flu over a cold, however common coughing is among flu patients, because colds usually cause coughing too. Comparing hypotheses this way is often more useful than looking at one probability in isolation.

Causal reasoning needs more than association. Correlation does not imply causation, because a third variable can produce an apparent link between two others, a problem called **confounding**. Ice cream sales and drownings rise together because both rise in hot weather. Judea Pearl's work formalized the key question: what would happen if we intervened and set one variable ourselves, instead of only observing it? Counterfactual and interventional reasoning are at the centre of modern causal inference.

## Analogy, expertise and self-monitoring

Analogy transfers structure from a familiar domain to a new one. Teachers often explain electric circuits as water flowing through pipes, with voltage as pressure and current as flow. Dedre Gentner's structure-mapping theory holds that good analogies preserve relations between elements rather than surface features, which is why the same mathematics can describe heat flow and the spread of a rumour. Analogies drive discovery, but they mislead when irrelevant similarities take over. Experts in medicine and law often reason from cases, retrieving similar past problems, so memory becomes a reasoning engine. Experts do not simply know more facts; they organize knowledge differently, which supports faster recognition and better inference.

Good reasoners also watch their own thinking. **Metacognition** means monitoring confidence, uncertainty and error, and asking how sure one is and what one is assuming. A **calibrated** reasoner is right about as often as their confidence suggests: of all the statements they hold with 80 percent confidence, about 80 percent should turn out true. Most people are overconfident, and strong feeling is not strong evidence. Philip Tetlock's long-running forecasting tournaments found that a small group of "superforecasters" achieved much better calibration than others, largely through habits such as breaking questions into parts and updating often in small steps.

## Reasoning together, and with machines

Groups can reason better than individuals when they combine diverse knowledge and independent judgments. In 1906 Francis Galton examined about 800 guesses of the weight of an ox at a country fair and found that the middle estimate was within about one percent of the true weight. Prediction markets and similar mechanisms try to aggregate scattered beliefs in the same way. But groups can also amplify conformity and polarization. Irving Janis made "groupthink" the standard name for what happens in groups that converge too early because disagreement is socially punished, and he used the planning of the 1961 Bay of Pigs invasion as a central example. Consensus can be evidence, or it can be the product of pressure; the structure of the group decides which.

Science is the most successful attempt to design such a structure. It does not rely on individual scientists being unbiased. It builds correction into its institutions through replication, peer review and public criticism, so that the process can succeed even when individuals are fallible.

Machines reason too. AI systems prove theorems, perform probabilistic inference and plan, yet they inherit biases from their training data, objectives and architecture; formal machinery does not guarantee good judgment. Humans and machines can complement each other, with machines offering speed, consistency and search, and humans supplying goals, context and new ways of representing a problem, though the division of labour keeps shifting.

A mature view treats reasoning as the management of limited cognitive resources. An agent has to decide what to think about, how deeply, and when to stop, and these decisions about thinking are part of rationality itself. Reasoning is not one formal procedure but a family of inference processes that run on limited memory and incomplete information, under the influence of goals, emotions and context. Logic tells us what a perfect reasoner would conclude; studying real reasoning tells us how fallible minds can get closer to that standard.
