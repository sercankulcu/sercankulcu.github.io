---
title: Google Announces the PaLM 2 Model
excerpt: "Google's PaLM 2 announcement at I/O 2023: the four model sizes, MMLU and Med-PaLM 2 results, Codey and Sec-PaLM, and how it powered Bard before Gemini."
date: 2023-05-15
permalink: /posts/2023/05/google-announces-the-palm-2-model/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Google's I/O keynote on May 10, 2023 mentioned AI so many times that people counted. Under the noise there was one real piece of news: PaLM 2, the new language model behind almost everything Google showed on stage. Google says more than 25 of its products and features already use it.

## One family, four sizes

PaLM 2 replaces PaLM, the 540-billion-parameter Pathways Language Model from April 2022. It comes in four sizes named after animals: Gecko, Otter, Bison and Unicorn. Gecko is small enough to run on a phone, even offline, and Unicorn is the largest. Google has not given parameter counts for any of them.

The point of the size range is practical. A company that serves billions of users cannot run its largest model for every request. With one family, Google can use a small model where speed and cost matter and a large one where quality matters, and train them with the same data and methods.

## What changed inside

The technical report is short on details but says three things clearly. First, the training data is much more multilingual than before, covering more than 100 languages, and includes a lot of source code. Second, Google followed the "compute-optimal" idea from DeepMind's Chinchilla paper of 2022: for a given training budget, a smaller model trained on more data beats a bigger model trained on less. Google says the largest PaLM 2 is significantly smaller than the original PaLM but performs better. Third, the model was trained with a mix of objectives rather than only next-word prediction.

On MMLU, the standard benchmark of exam questions in 57 subjects, the largest PaLM 2 scores 78.3% with five examples. That is a clear step up from PaLM, but below the 86.4% OpenAI reported for GPT-4 two months ago. Google's own demos focused on reasoning, translation and coding rather than on that comparison.

## Specialised versions

Much of the announcement was about versions tuned for particular fields:

- **Med-PaLM 2**, tuned on medical knowledge, scores above 85% on questions in the style of the US medical licensing exam, up from 67.6% for the first Med-PaLM. Google calls this expert level and is giving a small group of healthcare customers access.
- **Sec-PaLM**, for security work, helps analyse malicious scripts and threat reports.
- **Codey**, for programming, powers code completion in Google Colab and Studio Bot, a new assistant inside Android Studio.

## Where people will meet it

Bard, Google's chatbot, opened to the public in March on a lightweight version of LaMDA and later moved to PaLM. It now runs on PaLM 2, and at I/O Google removed the waitlist and opened it in 180 countries. In Workspace, "Help me write" in Gmail and Docs uses PaLM 2 under the Duet AI name. Developers can reach the models through the PaLM API and Vertex AI on Google Cloud.

Google also said its next model, Gemini, is already in training. That makes PaLM 2 feel like a bridge rather than a final answer.

## My view

PaLM 2 looks less like a breakthrough than a sign of how Google wants to compete: not with one giant model, but with a family that fits into phones, search, email, cloud and medicine. That is a real advantage, because few companies have so many places to put a model. The weak point is the same as with GPT-4: we are given results but very little about the data and size, so outside researchers can test the product but not understand it.

## Afterwards

PaLM 2 served as the production model for Bard and Workspace AI until Gemini was announced in December 2023 and the move to the Gemini family began. Bard was renamed Gemini in February 2024.

**Sources:** [Google PaLM 2 AI large language model (Google Blog)](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/), [PaLM 2 Technical Report (arXiv)](https://arxiv.org/abs/2305.10403)
