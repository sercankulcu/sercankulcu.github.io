---
title: OpenAI Releases GPT-2 in Stages
excerpt: "OpenAI's staged GPT-2 release in 2019, how next-token prediction produced surprising abilities, and the open versus closed model debate that followed."
date: 2019-11-05
permalink: /posts/2019/11/openai-releases-gpt-2-in-stages/
redirect_from:
  - /posts/2019/08/openai-releases-gpt-2-in-stages/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Today, November 5, 2019, OpenAI released the full 1.5-billion-parameter version of GPT-2, nine months after it first described the model and said it was too risky to publish in full. With this release the staged experiment is over, and it is a good moment to look at what was learned.

## The model

GPT-2 was introduced in February 2019 in a paper titled "Language Models are Unsupervised Multitask Learners". The idea is simple. A transformer network with 48 layers was trained on WebText, about 40 GB of text from roughly 8 million web pages that had been linked from Reddit posts with at least three karma. The only training task was to predict the next word piece, given all the previous ones.

What surprised people was how much came out of that one objective. Without being trained for any specific task, the model could continue a story in a consistent style, answer some factual questions, translate a little, and summarise an article if you added "TL;DR:" after it. These abilities were weak compared with specialised systems, but they appeared with no task-specific training at all, and they improved as the model grew. That is the most important scientific result of GPT-2, and it suggests that even larger models will keep getting better.

## The staged release

In February, OpenAI published only the smallest model, with 124 million parameters (first reported as 117 million). It said the full model could be used to produce fake news, spam and impersonation at scale, and that it wanted time to see how the technology would be used. Larger versions followed: 355 million parameters in May, 774 million in August, and now 1.5 billion.

The decision was widely criticised. Some researchers called it a publicity stunt, since the method was described in the paper and anyone with enough computing budget could repeat it. Indeed, independent groups did: in August, two graduate students released their own 1.5-billion-parameter reproduction, trained on an open copy of the WebText recipe. Others defended OpenAI for at least starting a conversation about responsible publication, which is normal in fields like computer security but was almost absent in machine learning.

## What the nine months showed

The report published with today's release gives some numbers. Researchers at Cornell University asked people to rate the credibility of news-like texts written by the model. The 1.5B model scored 6.91 out of 10, only slightly above 6.72 for the 774M model, which is one reason OpenAI felt the last step added little extra risk. OpenAI also released a detection model, which identifies text from the 1.5B model about 95 percent of the time. OpenAI itself says that is not accurate enough to use alone; at internet scale, 5 percent errors are a lot of messages.

Most importantly, OpenAI says it has seen no strong evidence of misuse so far. There was talk of spam and phishing, but no confirmed cases. The Middlebury Institute studied whether extremist groups could fine-tune the model to produce propaganda, and found that it was possible, which shows the risk is not imaginary even if it has not yet appeared.

## My view

I think both sides were partly right. The danger in February was overstated; the model writes fluent paragraphs but loses the thread over longer texts, and people producing disinformation do not need a neural network to write lies. On the other hand, the idea that labs should think about misuse before publishing is reasonable, and someone had to try it. The real question is what happens with the next, much larger model. GPT-2 was more than ten times the size of GPT-1 and became noticeably more capable; if that trend continues, the decision to publish will not be easy to settle with a nine-month experiment.

## Afterwards

The debate intensified substantially when larger models arrived: GPT-3 (175B parameters, June 2020) was never released as open weights, and the open vs. closed model debate continued through the LLaMA releases of 2023–2024.

**Sources:** [Better language models and their implications (OpenAI)](https://openai.com/index/better-language-models/), [GPT-2: 1.5B release (OpenAI)](https://openai.com/index/gpt-2-1-5b-release/)
