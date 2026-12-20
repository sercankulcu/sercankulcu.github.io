---
title: 'The Turing Test'
date: 2026-03-14
description: "Turing's imitation game turned a vague question into a behavioural test, but deception, the Chinese Room, Blockhead and fluent chatbots expose its limits."
permalink: /nature/276-the-turing-test/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 276
tags:
   - turing-test
   - turing
   - artificial-intelligence
   - intelligence
   - behavior
---

Can machines think? Alan Turing suspected that the question was too vague to answer, because both "machine" and "think" could be defined in endless ways. So he replaced it with another: can a machine behave in conversation so much like a human that a judge cannot reliably tell the difference? This replacement question became known as the **Turing Test**, and seventy-five years later it is still argued about.

## The Imitation Game

Turing set out the idea in "Computing Machinery and Intelligence", published in the journal *Mind* in 1950. He began with a party game: an interrogator exchanges typed messages with a man and a woman in another room and tries to work out which is which, while one of them tries to mislead. Then he asked what would happen if a machine took the place of one of the players. Would the interrogator be wrong as often as before?

The use of text was deliberate. Typed messages remove appearance, voice and movement, so the judge has only the conversation to go on. And conversation demands a great deal. A good participant needs language, general knowledge, memory, reasoning and a feel for what the other person means but does not say. Turing's bet was that success across open conversation would be evidence of broad intelligence.

The real brilliance of the proposal lies in what philosophers call operationalisation. Instead of asking "what is intelligence really?", we ask "what observable performance would count as evidence for it?". A metaphysical question becomes something close to an experiment. The test belongs to the "acting humanly" tradition in AI: it does not care whether the machine thinks like a human inside. The machine could run on symbolic rules, neural networks, search or memorised responses, and if the conversation succeeds, the test cannot tell them apart. This is both its strength and its weakness.

Turing also had a fair point about how we treat each other. We never observe another person's consciousness directly; we infer it from their speech and actions and from their similarity to us. This is the classic problem of other minds. If behaviour is good enough evidence for other humans, why demand a different standard for machines? The reply is that our inference about other humans also rests on shared biology, shared development and the same kind of body. A machine offers none of these extra clues, so behavioural evidence carries more weight and has to be examined more carefully.

Turing even made a prediction. He thought that in about fifty years, by around 2000, computers would play the game so well that an average interrogator would have no more than a 70 per cent chance of identifying them correctly after five minutes of questioning. Whether and when this came true depends heavily on the conditions: how long the conversation lasts, how expert and how suspicious the judges are, and what the machine is allowed to pretend to be.

## What the Test Gets Wrong

The test asks the machine to convince a judge that it is human, and this makes it partly a test of deception. Suppose the judge asks what $$917 \times 643$$ is. A computer can answer 589,631 instantly; almost no human can. To pass, the machine must pause, hesitate, perhaps get it wrong. A very capable machine could fail because it is too accurate. What is being tested is imitation, not intelligence at its highest level.

A related criticism is that the test treats human behaviour as the measure of all intelligence. A dolphin would fail a typed conversation, but that does not make dolphins unintelligent. An intelligent machine might think in ways quite unlike ours and fail for the same reason. The test measures one particular, human-compatible form of intelligence. It is also narrow in another sense: a system could converse brilliantly and still be weak at physical reasoning, perception or planning. Stevan Harnad proposed a **Total Turing Test** that adds vision and the ability to manipulate objects, so that the system must deal with the world as a human does. Behind the proposal is the view that human intelligence is embodied, and that words gain meaning through contact with things.

The philosophical attacks go deeper. John Searle's Chinese Room argument (1980) imagines a person in a room who follows a rulebook for answering Chinese messages without understanding a word of Chinese. From outside, the answers are perfect; inside, there is only symbol manipulation. If this is possible, passing a conversational test would not establish understanding. Defenders give two main replies. One is the systems reply: the person does not understand, but the whole system of person, rulebook and room might. The other is behavioural: if a system behaves appropriately across a wide enough range of situations, refusing to call it understanding starts to look arbitrary. At bottom, the dispute is about what kind of evidence understanding requires.

Ned Block sharpened the problem in 1981 with what is now called the Blockhead argument. Imagine a vast table that stores a sensible reply for every possible conversation up to a certain length. Such a machine could pass the test without reasoning at all, simply by looking things up. The table would be astronomically large and could never be built, but the argument tests the concept, not the engineering. If the only difference between Blockhead and a thinking machine lies inside, then behaviour alone cannot be the whole definition of intelligence. What matters is whether the system generates its answers or just retrieves them. That is why stronger tests probe novel situations, where memorisation cannot help, and why skilled judges deliberately ask about contradictions, unusual scenarios and world knowledge. Even so, no finite conversation can test everything.

## Judges, Prizes and Language Models

Results depend on the people doing the judging. Judges vary in expertise, patience and expectations, so there is no single pass mark that holds in every context. A test can produce false positives, where a judge mistakes a weak system for a human. That says as much about human credulity as about the machine. It can also produce false negatives, where a genuinely intelligent system fails because its style is unusual. Failing to imitate us would not prove a lack of intelligence.

History offers warnings on the first point. In the 1960s ELIZA convinced some users that it understood them, using nothing but pattern matching. The Loebner Prize, held annually from 1991 to 2019, invited chatbots to fool judges in short conversations; many researchers saw it as rewarding tricks such as typing errors and changes of subject rather than progress in AI. In 2014 a chatbot called Eugene Goostman, presented as a 13-year-old Ukrainian boy writing in his second language, was claimed to have passed after convincing a third of the judges at an event in London. Most experts rejected the claim, since the persona excused almost every strange answer.

Large language models have made the test newly relevant. They sustain fluent conversation on almost any topic, and in a 2025 study by Cameron Jones and Benjamin Bergen at UC San Diego, judges in a three-party version of the game picked GPT-4.5, prompted to adopt a human persona, as the human 73 per cent of the time, more often than the real human participants. Linguistic imitation turned out to be easier than earlier generations expected. Yet fluency is not proof of human-like cognition. A system can produce convincing text and still fail at consistency, at connecting words to the world, or at reasoning reliably. The lesson of ELIZA survives even though today's systems are far more capable: how plausible a system's language sounds can run ahead of what it actually understands.

Turing's method lives on in modern AI's benchmark culture, which judges systems by observable performance. But researchers now use many tests, of reasoning, coding, vision, planning and robotics, because no single test defines intelligence. Benchmarks have their own problems. A model may have seen similar questions during training, so scores can overstate its ability to generalise, and evaluators need hidden or genuinely new tasks. Turing's format had one advantage that static benchmarks lack: it was interactive. A conversation can show whether a system adapts, asks for clarification and corrects itself, and a long one shows whether it keeps track of memory, goals and consistency over time. Conversation also tests social abilities such as politeness, humour, implication and seeing another person's point of view, which are genuine parts of intelligence.

## Behaviour, Mind and Responsibility

Turing never claimed that passing his test would prove consciousness. Nothing in it measures subjective experience. A philosophical zombie, a being that behaves exactly like a person but has no inner experience, would pass by definition. On the other side, a conscious machine with a very different language or very different goals might fail completely. Consciousness and imitation are logically separate questions.

The test also tells us something about ourselves as observers: at what point are we willing to attribute intelligence, understanding or a mind? This has practical consequences. People who find a machine human-like tend to trust it, form attachments to it and tell it private things, whether or not anything is experienced on the other side. Human-like behaviour brings ethical responsibilities for those who design it, quite apart from questions of machine consciousness.

As a universal measure of AI, the Turing Test is no longer enough. But Turing's move was profound. He forced vague claims about thinking into observable criteria, and he anticipated behavioural evaluation, benchmarks and the study of human-computer interaction. His test does not settle what intelligence is; it changes the question to what observable behaviour ought to persuade us. Its strength is that clarity, and its weakness is that imitation may hide the mechanism, the understanding and the consciousness we most want to know about. That leaves a question worth asking on its own: how much can behaviour really tell us?
