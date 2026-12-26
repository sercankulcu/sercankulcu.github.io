---
title: 'Information and Interpretation'
date: 2025-10-26
description: "Interpretation is split into an operational sense, found in thermostats, processors and cells, and real understanding, with notes on grounding and inference."
permalink: /nature/137-information-and-interpretation/
chapter: 8
chapter_title: 'Information and Representation'
order: 137
tags:
   - information
   - interpretation
   - meaning
   - context
   - representation
---

A signal arrives. What does it say? The question already assumes that someone or something will interpret it. [The previous essay](/nature/136-why-the-same-bits-can-mean-different-things/) showed that the same bits can mean different things depending on the system that reads them. This essay asks about the reader. What counts as interpreting a signal? Does it require a mind, or can a thermostat, a processor or a cell interpret too? The answer depends on which sense of "interpretation" we mean, and keeping those senses apart removes much of the mystery.

## Measuring Without Understanding

Shannon's theory, introduced at the start of this chapter, measures information without any interpretation in the rich sense. A receiver must be able to tell which of the possible messages arrived, and probabilities determine how much information that choice carries. No one needs to know what the messages mean. This is a strength, not a weakness: it is why the same mathematics applies to telephone lines, hard drives and genomes.

Semantic interpretation asks different questions. What does the signal refer to? What does it imply? What should be done about it? These questions need a mapping between the signal and something beyond the sequence of symbols, a temperature, a danger, a request. Shannon information and semantic information are related, but they are not the same thing.

## Two Senses of Interpretation

It helps to separate two senses. In the **operational** sense, a system interprets a signal when it maps different inputs systematically to different internal states or actions. In the sense of **semantic understanding**, an agent grasps what the signal means, can reason about it and could explain it. The first is everywhere in machines and living things. The second is philosophically much harder and may be limited to minds like ours.

A smoke alarm interprets in the operational sense. It reacts to particles in the air and its alarm can be read as "possible fire", but it does not understand fire. A thermometer reading carries information about temperature because three things hold together: the instrument responds systematically to heat, the scale has been calibrated, and users know the mapping. The first two are operational; the third involves human understanding.

A processor is a more elaborate operational interpreter. For one bit pattern it adds, for another it jumps to a different part of the program. It implements a stable mapping from code to operation without understanding anything. Meaning builds up in layers above it: bits represent instructions, instructions manipulate values, and values represent application data such as text, images, bank accounts or locations on a map. At each higher level, the "meaning" is richer, but at no level does the processor need to know what a bank account is.

## Interpretation in Cells

Living cells offer a striking case of interpretation without a mind. When adrenaline is released into the blood, it binds to receptors on many kinds of cells. In liver cells, the binding starts a chain of chemical reactions inside the cell that ends with glucose being released into the blood; in heart muscle, a similar receptor makes the heart beat faster and more strongly. The same molecule produces different responses because different cells are organised to respond differently. The molecule functions as a signal only because the cellular machinery reacts to it selectively. No tiny reader sits inside the cell; the interpretation is distributed through the mechanism.

The genetic code is the classic case. A codon is matched by a transfer RNA, which carries a specific amino acid to the ribosome. The mapping exists only because these molecular structures implement it, so the genetic code is best seen as a convention-like regularity built into chemistry. How could such a system arise without a designer? Evolution can stabilise any signal-response relation that helps an organism survive and reproduce. Over many generations, responses that happen to be useful become fixed, and interpretation-like behaviour appears through selection rather than intention.

## Where Do the Rules Come From?

Every decoder needs prior rules. To read UTF-8, a program needs the standard; to understand English, a speaker needs years of learning; to use a map, a reader needs to know its conventions. But this raises a puzzle. If interpreting one code requires another code, and that code requires yet another, we face an infinite regress. Somewhere the chain must end in something that is not itself a code waiting to be interpreted.

The usual answer is that interpretation is anchored in physical interaction, learned practice, biological function and bodily action. This is the symbol grounding problem from an earlier essay seen from the reader's side. A child does not learn "red" from a dictionary definition but from seeing red things while hearing the word, in the company of other speakers. Theories of embodied cognition go further and argue that even abstract concepts such as "up", "heavy" or "near" are rooted in sensorimotor experience; we speak of prices rising and arguments having weight. Meaning is also social. A word means what a community of speakers uses it to mean, legal documents have force because institutions stand behind them, and money works only through shared expectations.

Human communication adds another layer still. What a speaker intends often goes beyond the literal words, and context, shared knowledge and conversational norms fill the gap. That topic, pragmatics, is treated in detail later in this chapter. Here the important point is simply that decoding the words is only part of understanding the message.

## Interpretation as Inference

An effective interpreter does more than look up a mapping; it infers. A doctor interprets symptoms by asking which illness best explains them. A scientist interprets data by comparing them with competing hypotheses. A machine-learning model classifies an image by finding the category that best matches statistical patterns it has learned. One general way to describe this is as matching an incoming pattern against internal models and asking, explicitly or implicitly, which model best explains the signal. Some neuroscientists believe the brain does this continuously, an idea known as predictive processing that a later chapter returns to.

Because interpretation is inference, it can fail. The code may be wrong, context may be missing, assumptions may be false, or the signal may be buried in noise. It can fail in two opposite directions. Humans readily see faces in clouds, patterns in coincidences and hidden messages in noise; the writer Michael Shermer called this tendency "patternicity", and later essays examine it as a source of bias. The opposite failure is to ignore a meaningful signal, dismissing a faint warning as noise. Good interpretation is largely a matter of deciding which differences matter, a problem of relevance.

## Information for Whom?

The same signal carries different information for different receivers. A medical scan tells a radiologist much more than an untrained viewer. Classic experiments by William Chase and Herbert Simon in 1973 showed that a chess master could reconstruct much of a position from a real game after looking at it for only five seconds, far better than a beginner. With pieces placed at random, the master's advantage almost disappeared. The master was not better at remembering in general; knowledge of the game revealed meaningful structure that the beginner could not see. Information always interacts with what the receiver already knows.

This suggests that information has both objective and relational aspects. Some informational relations can be measured objectively: one variable predicts another regardless of who is looking. But whether a signal is useful or meaningful depends on a system that can decode and act on it. A forgotten hard drive in a drawer still contains structured bits, and in Shannon's sense it still contains information. Whether it contains meaning depends on whether some system could ever read and use it, and different definitions answer that differently.

Interpretation matters, in the end, because it changes behaviour. A red light stops a driver, an evacuation warning empties a building, adrenaline speeds up a heart. The safest conclusion is that "interpretation" names a range of processes rather than one thing. Simple mechanisms map signals to responses without any awareness. Organisms with nervous systems interpret through learned models of their world. Humans add explicit meanings, intentions and the ability to reflect on their own interpretations. Confusing these levels makes cells seem like little readers and people seem like mere decoders, and both pictures are wrong. Keeping them apart also prepares the next step: a message can carry many bits and still mean nothing, and a short message can mean a great deal.
