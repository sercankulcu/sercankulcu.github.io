---
title: Google Releases Gemini
excerpt: "Google's Gemini launch in December 2023: the Nano, Pro and Ultra sizes, native multimodal training, benchmark claims and the DeepMind and Brain merger."
date: 2023-12-15
permalink: /posts/2023/12/google-releases-gemini/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Google introduced Gemini on December 6, 2023. It is the first model family from Google DeepMind, and since May it has been the answer Google kept promising to ChatGPT and GPT-4. Nine days later, the picture is more mixed than the launch suggested.

## Three sizes, three release dates

Gemini comes in three sizes, and only two are available:

- **Nano** is small enough to run on a phone. It runs on the Pixel 8 Pro, where it powers features such as summaries in the Recorder app and suggested replies.
- **Pro** is the mid-sized model. Since launch day it has been running inside Bard, in English, in about 170 countries. On December 13 it became available to developers through Google AI Studio and Google Cloud's Vertex AI.
- **Ultra** is the largest model and the one behind the headline numbers. Google says it needs more safety testing and will reach users early next year, in a product called Bard Advanced.

Google trained the models on its own TPU chips, and on the same day it announced a new generation, the Cloud TPU v5p. Owning the whole stack, from chip to app, is one advantage OpenAI does not have.

## What "natively multimodal" means

Many earlier systems handled images by connecting a separate vision model to a language model. Google says Gemini was trained from the start on interleaved text, images, audio and video, so one model can reason across them in a single pass. This is a real design choice, and it should help with tasks like reading a chart or following a diagram. Whether it gives a large practical advantage over GPT-4 with vision is still unclear, because most people cannot try Ultra yet.

## Reading the benchmark claims carefully

Google's main claim is that Gemini Ultra scored 90.0% on MMLU, a test of 57 subjects, making it the first model to pass the 89.8% human expert score. GPT-4 had reported 86.4%. It also scored 59.4% on MMMU, a newer test of college-level problems that combine images and text.

The details matter here. Google's 90.0% used a method called CoT@32: the model writes 32 chain-of-thought answers and the most common one is used if enough of them agree; otherwise it falls back to its single best answer. GPT-4's 86.4% came from the standard 5-shot setting, where the model sees five examples and answers once. In Google's own technical report, Ultra scores about 83.7% in the 5-shot setting, below GPT-4. The comparison in the launch chart was therefore not like for like. Google did say in a footnote that the prompting methods differ, but the headline left that out. Gemini Pro, the model people can actually use today, is compared mostly with GPT-3.5, not GPT-4.

The launch video caused a second problem. The "Hands-on with Gemini" video showed the model reacting smoothly, in real time, to a person drawing and moving objects. Google later confirmed that the video was edited: the model was given still frames and written prompts, and responses were shortened. Google says the prompts and outputs were real. Still, it gave a more impressive picture than the actual interaction.

## Behind the release

Gemini is also a test for Google's own reorganisation. In April 2023, Google merged DeepMind with Google Brain, the team behind the Transformer, LaMDA and PaLM, into a single unit called Google DeepMind. That unit now has to do frontier research and ship it inside Search, Android, Workspace and Google Cloud at the same time. A standalone lab with one chatbot has an easier job.

My view: Gemini shows that Google can build a model in the same class as GPT-4, which was not obvious a year ago. But the way the benchmark numbers and the video were presented hurts trust at the exact moment Google needs it. I will judge Ultra when it is actually released.

## Afterwards

Gemini Ultra launched publicly as Gemini Advanced on February 8, 2024, through a $19.99/month Google One AI Premium subscription, replacing the Bard brand entirely.

**Sources:** [Introducing Gemini: our largest and most capable AI model - Google](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/), [Fortune: Google VP on the Gemini demo video (11 December 2023)](https://fortune.com/2023/12/11/google-vp-gemini-ai-demo-video-completely-real-brainstorm-ai)
