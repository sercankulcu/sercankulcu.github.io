---
title: 'Patternicity and Pareidolia'
date: 2026-05-14
description: "Signal detection, the face area, the birthday problem, the Texas sharpshooter, the hot hand and overfitting show how to tell real patterns from accidental ones."
permalink: /nature/337-patternicity-and-pareidolia/
chapter: 18
chapter_title: 'Belief, Patterns, and Uncertainty'
order: 337
tags:
   - psychology
   - uncertainty
   - perception
   - cognitive-bias
---

A face looks out from a cloud, a power socket or the front of a car. A string of numbers on a receipt seems to mean something. Two unrelated events happen on the same afternoon and feel connected. [The previous essay](/nature/336-why-humans-believe-strange-things/) argued that the mind's talent for finding patterns is also a steady source of error. This one looks more closely at how that happens, first in perception and then in reasoning about data, and at the tools we have for telling a real pattern from an accidental one.

A pattern, in the useful sense, is a regularity that lets us compress, predict and explain. Instead of remembering every sunrise, we remember a rule. This is why pattern finding sits so close to the centre of intelligence, in animals, in people and in machines. The difficulty is that noise also contains apparent regularities, and nothing in the raw data labels which ones are real.

## Signal and Noise

Signal detection theory, which grew out of radar research during and after the Second World War and was later applied to psychology, gives a precise way to think about this. Whenever a detector decides whether a signal is present, there are four possible outcomes:

| Reality | Response | Outcome |
|---|---|---|
| Signal present | Detect signal | Hit |
| Signal present | Miss signal | Miss |
| Signal absent | Detect signal | False alarm |
| Signal absent | Reject signal | Correct rejection |

No real detector can avoid both misses and false alarms. Making it more sensitive catches more true signals but also produces more false alarms; making it stricter does the reverse. Where to set the criterion depends on what each error costs. A rustle in the grass that turns out to be wind costs a moment of fear, while a missed predator may cost a life, so a liberal criterion, "better safe than sorry", makes sense. The same holds for social signals. Missing a face, an angry expression or someone's intention can be costly, so we are tuned to detect them readily and accept the false alarms that come with it.

## Seeing Faces Everywhere

Pareidolia is the perception of a familiar form in an ambiguous stimulus: animals in rock formations, figures in damp stains, the "Man in the Moon". The stimulus is real; the interpretation adds more structure than is there. Faces are the strongest case. Two dots above a horizontal line are often enough, which is why emoticons work at all. Faces carry information about identity, emotion and where someone is looking, so fast face detection is worth a great deal. In 1997 Nancy Kanwisher and her colleagues identified a region of the fusiform gyrus, the "fusiform face area", that responds strongly to faces, and brain imaging studies have found that face-like objects can recruit parts of the same face-processing network.

Perception is not a passive recording of the senses. The brain combines incoming data with expectations and prior knowledge, which is why an ambiguous drawing such as the duck–rabbit can flip between two readings while the lines on the page stay the same. Predictive processing theories go further and describe perception as inference: the brain constantly predicts the causes of its input and corrects those predictions using error signals. When the input is weak or noisy, the prior counts for more. If you half expect a face and the visual evidence is vague, the system may settle on "face". In that sense pareidolia is not a failure of reasoning but roughly what a Bayesian system ought to do when evidence is poor and faces are important.

Pareidolia should be kept apart from hallucination. In pareidolia a real stimulus is misread; a hallucination is a perception with no matching external stimulus at all. Hearing can be fooled in the same way as sight. People hear words in white noise, voices in radio static and messages in records played backwards, and expectation plays a large role. Listeners who are told in advance what phrase to listen for in reversed or degraded audio often suddenly hear it clearly, while people without the cue hear only noise. The suggestion reshapes the perception itself.

## Coincidence and the Missing Denominator

Patternicity, Michael Shermer's term, extends this tendency from perception into belief: finding meaning in random or weakly related events. A typical case is thinking of a friend you have not heard from in months and then receiving a call from them a few minutes later. It feels remarkable. But how many times have you thought of someone who did not call? Memory keeps the hits and discards the misses, so we never see the denominator, and without it coincidences look far rarer than they are.

The birthday problem shows how badly intuition handles this. In a group of only 23 people, the chance that at least two share a birthday is just over 50 per cent. It sounds too high because we instinctively think of someone matching *our* birthday, when the question is about *any* pair, and 23 people form 253 pairs. Persi Diaconis and Frederick Mosteller called the general principle the law of truly large numbers: with a large enough number of opportunities, almost any outrageous thing is likely to happen. With eight billion people each living through thousands of moments a day, million-to-one coincidences happen to someone every day.

Numbers invite the same mistake. Dates, licence plates and prices can be added, reversed and compared in so many ways that some combinations are bound to look meaningful. Statistics knows this as the multiple comparisons problem: test twenty hypotheses that are all false at the usual 5 per cent level, and on average one will come out "significant" by chance alone.

## Drawing the Target After Shooting

The Texas sharpshooter fallacy describes a man who fires at the side of a barn, then paints a target around the tightest cluster of holes and calls himself an excellent shot. The same thing happens whenever we look at data first, find an interesting cluster, and then present it as if it had been predicted. The pattern is partly created by the act of selecting it. Large datasets make this especially easy, because they always contain clusters somewhere. In research, the problem appears as p-hacking: trying different variables, exclusion rules and models until something crosses the threshold. It can happen without any intention to deceive, which is why pre-registration, stating hypotheses and methods before seeing the data, has become an important safeguard.

Correlation is another place where patterns mislead. Two variables can move together because one causes the other, because both share a cause, or by pure chance. Ice cream sales and drownings both rise in summer, not because one causes the other but because hot weather drives both. Variables that simply grow over time, such as population, prices and internet use, will correlate with each other whatever their relationship, so time series need detrending before any conclusion is drawn.

Randomness itself does not look the way people expect. We imagine it as evenly mixed, but real randomness is clumpy and full of streaks; this is the clustering illusion. Many people see HTHTHTHT as a typical random sequence and HHHHTTTH as suspicious, yet for a fair coin both exact sequences have the same probability, $$(1/2)^8 = 1/256$$. The mirror image is the gambler's fallacy: after a run of heads, tails feels "due". For independent fair flips,

$$
P(T \mid \text{previous sequence})=0.5
$$

and a coin has no memory of its debts. The story of the "hot hand" in basketball is a useful warning in both directions. In 1985 Thomas Gilovich, Robert Vallone and Amos Tversky concluded that the hot hand was largely an illusion. In 2018 Joshua Miller and Adam Sanjurjo showed that the original analysis contained a subtle statistical bias, and once it was corrected, some evidence for a real hot hand appeared. The lesson is not that streaks are always imaginary, but that they must be tested properly.

## Overfitting, in Minds and Machines

Machine learning offers a clear vocabulary for these problems. A model that fits its training data too closely memorises the noise along with the signal, and it fails on new data. This is overfitting, and human beliefs can overfit too, when we build an elaborate story from a handful of events. The standard remedy is out-of-sample testing: fit on one dataset, test on data the model has never seen. A pattern that only works looking backwards deserves suspicion. Simpler patterns tend to generalise better, which links this to Ockham's razor, although simplicity should never override evidence.

Machines also show that pattern errors do not need a mind behind them. In a 2018 paper, Sara Beery and colleagues showed that classifiers trained on camera-trap photos of animals did poorly at new locations, and the authors suspected that they leaned on the background. Their illustration was a cow on a beach, which a model may fail to recognise because cows usually appear on grass. Accuracy looks high until the context changes. Adversarial examples, images altered by tiny changes invisible to people, can fool a classifier completely, partly, it seems, because the features it learned are not the ones humans use. This is patternicity without any illusion or desire, which suggests the problem lies in learning from limited data itself.

The same thinking explains why some appealing patterns feel more convincing than they are. A conspiracy theory can compress hundreds of unrelated events into one story, and the compression feels powerful. But a real regularity must also predict new events, and these stories rarely do. Astrology and personality readings work through a related route. In 1948 Bertram Forer gave his students what he said was a personalised personality profile; it was the same text for everyone, taken largely from an astrology book, and they rated it as highly accurate. This acceptance of vague, generally true statements as personal is now called the Barnum or Forer effect. Gambling environments use pattern hunger deliberately: a near miss on a slot machine feels like progress, though it brings the player no closer to winning than any other loss.

## Testing Before Trusting

Over-detection is not all bad. Artists and scientists often find something new by noticing an unexpected similarity, and loose association is part of creative thinking. The key distinction is between generating a pattern and confirming it. We can afford to be imaginative when producing hypotheses, as long as we are strict when testing them. Science begins with someone noticing that something repeats, and then adds controlled experiments, statistical tests and replication to discipline that natural hunger.

Base rates matter here more than intuition suggests. Suppose real hidden signals occur in only 1 per cent of cases, and a detector catches 90 per cent of them while raising a false alarm on 10 per cent of the noise. Out of 1,000 cases, 10 contain a signal and 9 of those are detected; of the 990 that are pure noise, 99 trigger a false alarm. So only about 9 of 108 alarms, roughly 8 per cent, are real. A detector that sounds quite good is wrong most of the time when the thing it looks for is rare, which is why claims of rare events need strong evidence. This calculation returns in detail in [the essay on probability](/nature/339-probability-bayesian-reasoning-and-uncertainty/).

A good detector also knows its own error rate, and people usually do not. We feel certain without ever seeing our record of false alarms. A simple personal remedy is to write predictions down before the outcome is known; it reveals the misses that memory would quietly drop. Pre-registration does the same for science, and replication filters out structures that were accidental. The strongest case for a pattern combines three things, each imperfect on its own: a statistical regularity, a plausible mechanism and independent replication. A mind sensitive enough to find faint signals will always produce false alarms. What it needs is a second step after the first impression, one that asks whether the pattern still stands when it meets new data.
