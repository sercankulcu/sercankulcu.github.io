---
title: GPT-4 Is Released
excerpt: "GPT-4's March 2023 release: access and pricing, the technical report that withheld details, delayed image input, and how it spurred LangChain and RAG apps."
date: 2023-03-15
permalink: /posts/2023/03/gpt-4-is-released/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

OpenAI released GPT-4 yesterday, March 14, 2023. ChatGPT Plus subscribers ($20 a month) can use it now, and developers can join a waitlist for the API. Microsoft also confirmed that the new Bing, which it showed on February 7, has been running on GPT-4 all along, so many people have already used the model without knowing its name.

## Better on exams, quiet about itself

OpenAI's numbers are strong. On a simulated bar exam GPT-4 scored around the top 10% of test takers, while GPT-3.5 was around the bottom 10%. It reached the 93rd percentile on SAT reading and writing and the 89th on SAT math. On MMLU, a benchmark of multiple-choice questions in 57 academic subjects, it scored 86.4% against 70% for GPT-3.5. OpenAI also says it spent six months making the model safer, and that GPT-4 is 82% less likely than GPT-3.5 to answer requests for disallowed content and 40% more likely to give factual answers in its internal tests.

The technical report published with the model is unusual. It is long on results and almost silent on method: no parameter count, no training compute, no description of the dataset or the architecture. OpenAI gives the competitive landscape and safety as its reasons. The GPT-3 paper in 2020 described the model's size and training data in detail, so this is a clear change in how OpenAI shares its work. Researchers can now measure what GPT-4 does but cannot study why.

## What developers actually get

The standard model has an 8,192-token context, twice GPT-3.5's 4,096, and a 32,768-token version is available to a limited group. API prices are $0.03 per 1,000 input tokens and $0.06 per 1,000 output tokens for the 8K model, and double that for the 32K model. That is many times the price of gpt-3.5-turbo, so most applications will have to choose where the better model is worth paying for.

GPT-4 can accept images as input, but that feature is not available to the public yet. The only working example is Be My Eyes, an app for blind and low-vision users, which is testing a "Virtual Volunteer" that describes photos. Launch partners include Duolingo, Stripe, Morgan Stanley and Khan Academy. OpenAI is also clear that the model still makes up facts and that its knowledge mostly stops in September 2021.

On the same day, Anthropic opened access to its own assistant, Claude, and Google announced an API for its PaLM model. The race that started with ChatGPT is now happening week by week.

## A new kind of dependency

For software engineers, the interesting question is how this changes the way programs are built. Tasks such as summarizing a document, pulling fields out of an invoice or writing a first draft of code can be handed to the model instead of written by hand. Frameworks like LangChain, first released in October 2022, already connect model calls with search over a vector database, so the model can answer from a company's own documents. People call this retrieval-augmented generation.

The trade-offs are real. A call takes hundreds of milliseconds or more, not microseconds. The same input can give different outputs. There are rate limits, and every token costs money. OpenAI will also update the model over time, which means an application's behaviour can change without any change to its code. Teams will need to version their prompts, check the model's output and keep regression tests, much as they do for any other external service.

My own view is that the exam scores are less important than the step in reliability. GPT-3.5 was impressive but often careless; if GPT-4 is careful enough to trust with routine work, many more products will be built on it. The secrecy around the model is the part I like least.

## Afterwards

On March 23, 2023, OpenAI announced ChatGPT Plugins, a way to connect the model to third-party services, together with OpenAI's own web browser and code interpreter. The June 2023 API update added function calling, which made this kind of tool use standard for developers. Image input became broadly available in ChatGPT only in September 2023, with GPT-4V (GPT-4 with Vision).

**Sources:** [GPT-4 (OpenAI)](https://openai.com/index/gpt-4-research/), [GPT-4 Technical Report (arXiv)](https://arxiv.org/abs/2303.08774), [Confirmed: the new Bing runs on OpenAI's GPT-4 (Microsoft Bing Blog)](https://blogs.bing.com/search/2023/3/Confirmed-the-new-Bing-runs-on-OpenAI%E2%80%99s-GPT-4/)
