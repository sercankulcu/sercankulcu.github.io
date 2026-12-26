---
title: 'Fuzzy Logic and Degrees of Truth'
date: 2025-12-27
description: "Zadeh's fuzzy sets let truth come in degrees distinct from probability, explained through fuzzy connectives, fuzzy control in the Sendai subway and the sorites."
permalink: /nature/199-fuzzy-logic-and-degrees-of-truth/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 199
tags:
   - truth
   - vagueness
   - logic
   - uncertainty
---

Classical logic treats every proposition as either true or false. Many everyday concepts do not work that way. A person can be barely tall, quite tall or very tall; a room can be warm, rather warm or extremely warm. **Fuzzy logic** was developed to reason with such graded concepts. It was introduced by Lotfi Zadeh, an engineer at the University of California, Berkeley, in a 1965 paper called "Fuzzy Sets", and it went on to have a stranger career than most logics: dismissed by many Western academics, it ended up inside Japanese trains, cameras and washing machines.

## Truth That Comes in Degrees

Instead of restricting truth values to

$$
0
$$

or

$$
1
$$

fuzzy logic allows values in between, such as

$$
0.2,\ 0.6,\ 0.9
$$

so a statement can be true to a degree. The basic tool is the **membership function**. In a classical set an object is either in or out; in a fuzzy set $$A$$, each object $$x$$ has a degree of membership

$$
\mu_A(x) \in [0,1]
$$

Take the predicate "tall". A person who is 150 cm might have membership

$$
0.1
$$

someone who is 180 cm might have

$$
0.7
$$

and someone who is 200 cm might have

$$
0.98
$$

These numbers are illustrations, not facts about human biology; someone has to choose the function. But they capture the idea that a category such as "tall" has no sharp edge. Strictly, a degree of membership in a fuzzy set and a degree of truth of a proposition are different notions, but the step from one to the other is short: "Alice is tall" is true to the degree that Alice belongs to the fuzzy set of tall people.

## Not a Probability

The most important point about fuzzy logic is what it is not. Suppose

$$
\mu_{Tall}(Alice)=0.7
$$

This does not mean there is a 70% chance that Alice is tall. It means that Alice fits the predicate "tall" to degree 0.7. If we do not know Alice's height, we face uncertainty, and probability is the right tool. If we know she is exactly 178 cm but still hesitate to call her tall, we face vagueness: there is no hidden fact left to discover. Probability measures uncertainty about whether something is true; fuzzy membership measures how well a description applies.

The two can appear together. An event may have a probability of 0.2, which is uncertainty, and if it happens it may count as "high risk" to degree 0.7, which is graded classification. The two numbers answer different questions and can be combined in one model.

## Fuzzy Connectives

Once truth values are numbers, the connectives must be redefined. The most common negation is

$$
\mu_{\neg A}(x)=1-\mu_A(x)
$$

so something tall to degree 0.8 is not-tall to degree 0.2. Zadeh's original conjunction takes the minimum,

$$
\mu_{A \land B}(x)=\min(\mu_A(x),\mu_B(x))
$$

so an apple that is red to degree 0.9 and large to degree 0.6 is "red and large" to degree 0.6. Disjunction takes the maximum:

$$
\mu_{A \lor B}(x)=\max(\mu_A(x),\mu_B(x))
$$

These are not the only choices. In general, fuzzy conjunctions are modelled by **t-norms**, functions that behave like "and" on the interval from 0 to 1: they are commutative, associative, increasing, and treat 1 as the neutral value. The minimum is one; the product, which gives 0.9 times 0.6, or 0.54, for the apple, is another; Łukasiewicz's t-norm, max(0, a + b − 1), which gives 0.5, is a third. The dual notion for "or" is the **t-conorm**, such as the maximum or the probabilistic sum a + b − ab. Each choice gives a different logic, and the right one depends on the application. Fuzzy logic is a family of systems rather than one.

One consequence surprises people at first. With the minimum and the standard negation, "A and not A" is not always false: if Alice is tall to degree 0.5, she is also not-tall to degree 0.5, and "tall and not tall" has degree 0.5. For a borderline case this seems right, but it means some classical laws, including the law of non-contradiction in its usual form, no longer hold.

## Fuzzy Control

Fuzzy logic became famous through control engineering, where a machine has to turn measurements into actions. In 1975 Ebrahim Mamdani and Sedrak Assilian in London used fuzzy rules to control a laboratory steam engine. In 1987 the Sendai subway in Japan opened with a fuzzy control system, built by Hitachi, for accelerating and braking its trains smoothly, and a boom in fuzzy consumer products followed: washing machines, rice cookers, camcorders with image stabilisation.

A fuzzy controller uses linguistic variables, labels such as cold, warm and hot, which overlap just as human categories do. A temperature of 28°C might be warm to degree 0.6 and hot to degree 0.7 at the same time. The controller then works in four steps. **Fuzzification** turns the crisp measurement into these membership degrees, so one value can activate several categories. **Rule evaluation** applies rules such as "if temperature is hot and humidity is high, then fan speed is fast", where the strength of each conclusion depends on how strongly its conditions hold. **Aggregation** combines the conclusions of all the rules that fired. **Defuzzification** turns the combined fuzzy output back into one number, for example a fan speed of 72%, often by taking the centre of gravity of the output shape.

The attraction is that an engineer can write down what an expert operator would say ("if the room is very warm, increase cooling a lot") without first building a precise mathematical model of the system. Fuzzy logic connects natural language with numerical control. Today machine learning often learns such input-output mappings from data instead. A neural network might learn the link from temperature to fan speed directly, while a fuzzy system states it as explicit rules like "if hot, then fast". The learned model may be more accurate; the fuzzy one is usually easier to read and check, and hybrid neuro-fuzzy systems try to combine the two.

## Vagueness and Many-Valued Logic

[The earlier essay on vagueness](/nature/191-vagueness/) described the sorites paradox: removing one grain from a heap never seems to destroy it, yet enough removals leave no heap. Fuzzy logic answers by making the boundary a slope instead of a cliff. Each step reduces "heap" a little, and no single grain makes the difference between true and false.

Critics ask whether a degree such as

$$
0.73
$$

describes a real truth value or is only an engineering convenience. The number depends on the chosen membership function and on context, since "tall" for a basketball player differs from "tall" for a child. Fuzzy logic can be very useful even if this philosophical question stays open. It also seems to replace one sharp boundary with another, the precise point where tallness becomes exactly 0.5. One response is **type-2 fuzzy sets**, also proposed by Zadeh in 1975, in which the membership degree is itself fuzzy, allowing uncertainty about the vagueness.

Fuzzy logic belongs to the wider family of **many-valued logics**. The Polish logician Jan Łukasiewicz built a three-valued logic around 1920, partly to handle statements about the future, and later extended it to infinitely many values. His work showed that two truth values are not the only possible architecture for logic, and fuzzy logic later developed its own practical and mathematical tradition on top of it.

Natural language is full of graded words such as near, old, expensive and similar, and fuzzy models can approximate them. They cannot capture everything, because the meaning of such words also depends on context, purpose and culture. Still, fuzzy logic shows that a useful predicate does not need a sharp boundary, and that graded categories can be handled precisely without pretending they are probabilities. Not knowing whether something is true and knowing exactly how far it is true are different situations, and confusing them is behind many of the misunderstandings between the two fields.
