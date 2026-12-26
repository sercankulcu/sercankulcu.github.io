---
title: 'Context'
date: 2026-02-24
description: "Indirect speech acts, Grice's implicatures, the checker-shadow illusion, the divers' memory study and decoy pricing show context helping to make meaning."
permalink: /nature/258-context/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 258
tags:
   - context
   - cognition
   - meaning
   - perception
   - reasoning
---

Nothing is interpreted in isolation. A word gets its meaning from a sentence, a sentence from a situation, and an action from the goals and history behind it. **Context** is the background structure that changes what a signal, an event or a representation means. Most of the time we do not notice it, because it works silently. We notice it when it changes, or when two people turn out to have been assuming different ones.

Take the sentence "It's cold." It might report a low room temperature, comment on unusual weather, or describe someone's distant behaviour. The words stay the same; the context selects the meaning. The rest of this essay follows that simple observation through language, perception, memory, decision, the brain, machines and science.

## Context in language

At the simplest level, neighbouring words disambiguate each other. "Bank" means something different in "she deposited money at the bank" and "they fished from the bank", and readers usually pick the right sense without being aware of any choice.

Meaning also depends on the situation in which something is said. "Can you pass the salt?" is literally a question about ability, but at a dinner table nobody answers "yes" and keeps eating. John Searle called such utterances **indirect speech acts**: the speaker performs one act (a request) by means of another (a question). Words such as "I", "here", "now" and "this", which philosophers call **indexicals**, cannot be understood at all without context, because their reference changes with the speaker, the place and the time. A note on a door reading "Back in ten minutes" is useless if you do not know when it was written.

Conversation rests on **common ground**, the information that speakers believe they share, a notion used by Paul Grice and Robert Stalnaker in philosophy and developed for psychology by Herbert Clark. We leave most of it unsaid. Grice also explained how listeners fill the gaps. He argued that conversation follows a cooperative principle: we assume speakers are trying to be informative, truthful, relevant and clear. When an answer seems to break these expectations, we infer an extra meaning, which Grice called an **implicature**. If someone is asked "Did you like the presentation?" and replies "The slides were colourful", the answer is technically relevant but strangely limited, and the listener concludes that the talk itself was not very good. Nothing negative was said; the context created the message.

## Context in perception and memory

Perception is relational. How bright a surface looks depends on the brightness around it, and its colour depends on the illumination and the colours nearby. Edward Adelson's checker-shadow illusion (1995) shows a checkerboard with a cylinder casting a shadow across it. One square in the shadow looks clearly lighter than a square outside it, although both are printed in exactly the same grey. The visual system is not measuring light; it is estimating surface properties, and it uses the shadow as context to do so. In the Müller-Lyer illusion, two equal lines look different in length because of the arrowheads at their ends. In both cases the visual system interprets rather than records, and the surrounding figure-ground organization, discussed earlier in this series, shapes what we see.

Hearing works the same way. Speech perception relies on expectations about sounds, words and grammar, and the brain fills in gaps. In 1970 Richard Warren played listeners the sentence "The state governors met with their respective legislatures convening in the capital city", with the first "s" of "legislatures" replaced by a cough. Almost no one noticed that a sound was missing, and nobody could say exactly where in the sentence the cough had occurred. This **phonemic restoration** shows context predicting what should be there.

Memory, too, stores context along with content. In a well-known 1975 study, Duncan Godden and Alan Baddeley had divers learn lists of words either on a beach or about six metres underwater. Recall was better when divers were tested in the same environment where they had learned. A repeat of the experiment published in 2021, with sixteen divers, did not find the effect, and context effects on recall now look real but often small. Internal states can act as context as well: mood or physiological condition can influence what is retrieved, a phenomenon called **state-dependent memory**. Memory is indexed not only by what happened but by the circumstances in which it was learned.

Concepts can be relational in a similar way. A "tall child" may be shorter than a "short adult", because "tall" is judged against a comparison class that the context supplies.

## Context in choice and social life

[The essay on reasoning](/nature/257-reasoning/) showed that the same logical problem becomes easier when it is set in a familiar social context, and that the same outcome feels different when described as a gain or a loss. Both effects belong here too: content and wording act as context that activates particular knowledge and particular values.

Preferences themselves shift with the set of options. In the **decoy effect**, first studied by Joel Huber, John Payne and Christopher Puto in 1982, adding an option that nobody wants can change which of two other options people choose. Dan Ariely described a striking example from a magazine advertisement offering a web-only subscription for 59 dollars, a print-only subscription for 125 dollars, and print plus web for 125 dollars. Almost nobody chooses print-only, but its presence makes the combined offer look like a bargain. When Ariely removed the decoy in a class experiment, far more students chose the cheaper web-only option. The effect is less universal than such stories suggest: it is clearest when options are described by numbers, and a large set of studies published in 2014 failed to find it when people could see or taste the options for themselves. Simple economic models assume that the preference between A and B should not depend on whether C is on the menu; human valuation does not always work that way.

Emotion depends on context in the same way. A pounding heart during a run means something very different from the same sensation in a dark alley, because bodily signals are interpreted through appraisal of the situation. Social meaning depends on it even more. A gesture that is friendly in one culture can be offensive in another, so meaning is not carried by the movement alone. Behaviour is judged against roles, institutions and expectations: shouting is normal at a stadium and rude in a library. One person acts differently as a parent, a teacher and a friend, because each role activates different expectations and goals, so even the self is partly sensitive to context.

The mind switches between such contexts constantly, and switching has a price. Cognitive psychologists use the term **task set** for the configuration of rules and goals that a task requires. In experiments such as those of Robert Rogers and Stephen Monsell in 1995, people respond more slowly on trials where the task changes than on trials where it repeats, even when they know the switch is coming. Reconfiguring the mind takes measurable time.

## Context in brains and machines

Neural responses also depend on context. A neuron's firing can vary with the stimulus, the current task, the expected reward and the activity around it, so there is rarely one fixed meaning for one firing pattern. The mixed selectivity [discussed in an earlier essay](/nature/252-neural-activity-and-mental-representation/), in which single neurons respond to combinations of stimulus, rule and context, is one way the brain builds this dependence into its code. Attention adds another layer: it can amplify one signal and suppress another while the physical input stays the same, changing the gain of processing.

In predictive processing accounts, context enters perception as prior expectation. Ambiguous input is interpreted in light of what the system expects. In Bayesian terms, context mainly changes the priors of competing hypotheses, so the probability of a hypothesis given the data,

$$
P(H\mid D,C)
$$

depends on the context $$C$$ as well as on the data $$D$$. Evidence is never evaluated in a vacuum.

Artificial systems face the same problem. A language model of the GPT kind interprets each token using the tokens before it; a vision system uses the layout of a scene; a planner uses the current state and goals. Many language models have an explicit **context window**, a limited number of tokens that can influence the current output, and information outside it no longer has any direct effect, a technical cousin of limited working memory. Retrieval-augmented systems fetch relevant documents and add them to this window, so the same question can receive a different answer because the available background has changed.

Programming languages formalize context very precisely. The same identifier can mean different things in different scopes, and languages manage this through namespaces, environments and bindings, so meaning depends on where an expression occurs. Runtime state adds dynamic context: the same function call can behave differently depending on configuration, permissions or locale. Anyone who has seen a program that works on one machine and fails on another has met context as an operational fact.

## Context in science, ethics and identity

An observation becomes significant only inside a theory. To a chemist of the 1860s a spectral line was the signature of an element; after Bohr's atomic model of 1913 the same line became evidence about energy transitions in atoms. In *Patterns of Discovery* (1958) Norwood Russell Hanson called observations **theory-laden**: background concepts shape what counts as a relevant observation. This does not make evidence arbitrary; it means that seeing scientifically requires a framework. Context also limits how far results travel. A drug that works in one population may behave differently in another, and an intervention can have different effects in different environments. Researchers call the question of whether a finding transfers to other people and conditions **external validity**.

Ethics and law have always recognized context. The same physical act, one person pushing another, can be an accident, self-defence or assault, depending on intention and circumstances. Identity is similar: a person has stable traits, but different settings bring out different roles and capacities. Social media has made this visible. Alice Marwick and danah boyd described **context collapse**, in which online platforms merge audiences that used to be separate, so that a joke written for friends is read by employers or strangers who lack the context to interpret it.

None of this means that anything can mean anything. Context narrows possibilities; it does not make them unlimited. Interpretation remains constrained by structure, convention, evidence and causal history. Many misunderstandings arise because each person assumes the context is shared when it is not, and making assumptions explicit often resolves the conflict.

At a computational level, context acts as a control signal that selects which model applies now, so the same input can be processed differently under different tasks. It also works as compression: because speakers share background, they do not need to state every assumption, and without that sharing every sentence would need an enormous explanation. The price of this flexibility is unpredictability. A rule that works in one setting may fail in another, which makes generalization difficult for people and machines alike. Context, then, is not decoration around meaning. It is part of the machinery that produces meaning, and the same signal, placed in a different world, becomes a different message.
