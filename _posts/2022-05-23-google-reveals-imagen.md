---
title: Google Reveals Imagen
excerpt: "Google's 2022 Imagen paper: a frozen T5 text encoder with cascaded diffusion models, its DrawBench results, and the open image models that followed."
date: 2022-05-23
permalink: /posts/2022/05/google-reveals-imagen/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Almost seven weeks after OpenAI announced DALL-E 2, Google Research has answered with Imagen, a text-to-image model described in a paper and on a website full of examples. You cannot try it. Google has released no model, no code and no public demo, and the paper explains why: the researchers are worried about misuse and about the biases the model has learned.

What makes the paper worth reading is less the pictures, impressive as they are, than one surprising result about where the quality comes from.

## How Imagen works

Imagen has two parts. The first reads the prompt. The second turns that reading into pixels.

For the reading part, Google did not train a special image-and-text model, as OpenAI did with CLIP. It used T5-XXL, an existing 4.6-billion-parameter language model trained only on text, and kept it frozen: its weights are not changed while the image model is trained.

The image part is a chain of three diffusion models. A diffusion model learns to remove noise from an image; to generate, it starts from random noise and cleans it step by step, guided by the text encoding. The first model produces a small 64×64 image. The second enlarges it to 256×256, and the third to 1024×1024, adding detail at each stage. Generating a small image first and then enlarging it is cheaper than working at full resolution from the start, and it lets each model specialize.

The paper also introduces some engineering details. One is "dynamic thresholding", a way to keep pixel values in range when the model is pushed hard to follow the text, which otherwise produces oversaturated, unnatural images. Another is a more efficient U-Net design for the upscaling models.

## The main finding: language matters most

The central result is that making the text encoder larger improves the images more than making the image model larger. A frozen language model that has never seen an image still gives better prompt understanding than CLIP's text encoder, which was trained on image-text pairs.

In plain terms, a model that understands sentences well is better at drawing "a blue cube on top of a red sphere, to the left of a dog" than one that has only learned which captions go with which pictures. Large language models, built for text, turn out to be useful parts of systems that have nothing to do with text output.

## How Google measured it

Image generators are hard to compare, so the team built DrawBench, a set of about 200 prompts in 11 categories. They test things models often get wrong: counting, colors, spatial relations, rare words, misspelled prompts and text inside images. Human raters compared Imagen's outputs with those of DALL-E 2, GLIDE, VQGAN+CLIP and Latent Diffusion, and preferred Imagen for both image quality and match with the prompt.

On the standard COCO benchmark, Imagen reached a zero-shot FID score of 7.27, the best reported so far, although the model was never trained on COCO images. FID measures how close the statistics of generated images are to real ones; lower is better.

## What the paper admits

The limitations section is unusually direct. The training data includes LAION-400M, a large dataset collected from the web, which the authors say contains inappropriate content, including pornographic images, racist slurs and harmful social stereotypes. They found that Imagen reproduces social biases, for example in how it depicts people in different professions, and that it is weaker at generating images of people in general. Together with the risk of misuse, these are the reasons they give for not releasing it.

## My view

I find the decision not to release Imagen understandable, but it also makes the paper hard to judge. Every image we see was chosen by Google, and DrawBench was designed by the same team that built the model. The scientific result about text encoders is convincing and will probably influence other systems. The question of who gets access to these models is still open. For now, the most capable image generators are being shown to the public through carefully chosen examples rather than placed in the public's hands.

## Afterwards

Stable Diffusion, released on August 22, 2022 by Stability AI, used a Latent Diffusion Model architecture from the CompVis lab and LAION-5B training data, and published open weights that anyone could run locally. OpenAI opened DALL-E 2 to the public, without a waitlist, in September 2022. Google later made Imagen available to enterprise customers through Vertex AI. Within roughly half a year, from April to September 2022, text-to-image generation moved from a research topic to a widely available creative tool.

**Sources:** [Imagen: Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding (arXiv)](https://arxiv.org/abs/2205.11487)
