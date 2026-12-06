---
title: 'Generative Image Models Are Getting Hard To Ignore'
excerpt: "How text-to-image systems such as DALL-E 2 improved by 2022, where they still fail, and the questions they raise about artists and copyright."
date: 2022-05-15
permalink: /posts/2022/05/generative-image-models-are-getting-hard-to-ignore/
tags:
  - artificial-intelligence
  - machine-learning
---

Image generation from text has improved remarkably quickly. In January 2021 OpenAI showed the first DALL-E, whose small, blurry images were interesting mainly as a research result. Last year, people on Twitter shared strange, dreamlike pictures made by combining a GAN called VQGAN with CLIP, a model that scores how well an image matches a sentence. Then, on April 6 this year, OpenAI announced DALL-E 2, and the pictures stopped looking like experiments.

## What changed with DALL-E 2

DALL-E 2 produces 1024×1024 images from a short written description, and many of them are coherent enough to pass for photographs or illustrations at first glance. The examples OpenAI published include an astronaut riding a horse in a photorealistic style and teddy bears doing AI research underwater with 1990s technology. It can also edit part of an existing image from a text instruction and create variations of a picture.

Technically, it combines CLIP with a diffusion model. A diffusion model learns to remove noise from images; to generate, it starts from pure noise and removes it step by step, guided by a representation of the text. The approach is newer than GANs, and it seems to give more varied and more stable results.

Access is limited. There is a waitlist, and OpenAI is admitting a small number of users at a time. Its content policy forbids violent and sexual images and realistic images of real people's faces. Midjourney, a smaller independent lab, is running a closed beta of a similar tool through Discord, with a more painterly style.

## Where it still fails

The models are still imperfect, and the failures are informative. Hands often have the wrong number of fingers. Text inside images comes out as convincing nonsense letters. OpenAI's own paper notes that DALL-E 2 has trouble binding attributes to objects: ask for a red cube on top of a blue cube and you may get the colors swapped. Counting objects and placing them in exact positions are unreliable. A beautiful result can fall apart when you look closely.

Still, a year ago these failures were the whole image. Now they are details. The rate of progress makes them difficult to dismiss.

## The questions that are harder than image quality

Training requires enormous collections of images and text taken from the web. Artists may reasonably ask whether their work was included, whether they should have been asked, and what happens to their income when anyone can request an image "in the style of" a living illustrator.

Copyright law is not designed for this. Copyright traditionally protects specific works, not styles, and it assumes a human author. In February, the US Copyright Office refused to register an image created by an AI system, because the work lacked human authorship. That answers one narrow question, but leaves open the more common case where a person writes the prompt, chooses among dozens of outputs and edits the result.

## My view

I do not think this makes human creativity unnecessary. A model has no childhood, personal memory or intention in the human sense. But it can become a new creative tool, and tools change professions even when they do not replace the people using them. Photography did not end painting, but it changed what painters were paid to do.

The most valuable skill may become describing and selecting rather than drawing every element directly. That could lower the barrier for people who have ideas but not the hand skill, and it could create real anxiety for people who earn a living from commissions and stock images.

We are early enough that confident predictions are risky. The images are impressive. The social consequences are much harder to generate.
