---
title: Stable Diffusion Opens a New Era of Generative Images
excerpt: "Stable Diffusion's 2022 open release: how its latent diffusion pipeline works, the community tools built on it, and the copyright lawsuits that followed."
date: 2022-08-22
permalink: /posts/2022/08/stable-diffusion-opens-a-new-era-of-generative-images/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Today Stability AI made Stable Diffusion 1.4 public. Anyone can now download the model weights, about 4 GB, and run a text-to-image model on their own computer. Until this week, good image generation meant someone else's server: OpenAI's DALL-E 2 (announced in April, still a limited beta with paid credits) or Midjourney (a Discord bot with a subscription, in open beta since July). Neither lets you see or change the model.

## Where it comes from

The model was built by the CompVis group at LMU Munich (Björn Ommer's lab, with Robin Rombach as lead author) together with Runway, with Stability AI paying for the compute. It is based on the paper "High-Resolution Image Synthesis with Latent Diffusion Models", posted in December 2021 and presented at CVPR this year. Training used subsets of LAION-5B, an open dataset of about 5.85 billion image-text pairs collected from the public web by the LAION non-profit. The model card reports about 150,000 hours of A100 GPU time.

The weights are released under the CreativeML Open RAIL-M license. It allows commercial use but forbids a list of harmful uses, such as harassment or creating misinformation. The official release also ships with a safety filter and an invisible watermark on outputs, although with open code anyone can switch both off.

## How it works

Diffusion models learn to remove noise. During training, noise is added to images and the network learns to predict it; during generation, it starts from pure noise and removes a little at each step until an image appears. The trick in Stable Diffusion is to do this in a compressed space rather than on pixels:

- A **VAE encoder** turns a 512×512 colour image into a 64×64×4 latent, about 48 times fewer values. The diffusion process works only on these small latents, which is why it fits on a consumer GPU.
- A **CLIP text encoder** (OpenAI's ViT-L/14) turns the prompt into a sequence of 77 token embeddings.
- A **U-Net** of about 860 million parameters removes noise from the latent over a configurable number of steps, usually 20 to 50. At each step, cross-attention layers let it look at the prompt embeddings.
- The **VAE decoder** turns the final latent back into a 512×512 image.

Stability says it runs on consumer graphics cards with less than 10 GB of video memory and makes an image in a few seconds. In practice that means a mid-range NVIDIA gaming card is enough.

## What is uncertain

The open release is the real news. When a model is behind an API, the company decides what people can do with it. With open weights, people can fine-tune it, connect it to other tools and run it offline. The same openness means the safety filter is only a suggestion.

There are also open questions about the training data. LAION collected images from the web without asking the people who made them, and the model can imitate the style of living artists by name. Whether that is legal, and whether it is fair, has not been tested yet.

My view: this feels like the moment image generation stops being a demo you look at and becomes a tool you can take apart. I expect a lot of good and some bad to come from that, and quickly.

## Afterwards

The model later became usable on Apple Silicon M1/M2 Macs as well (via PyTorch's MPS backend and Apple's Core ML port, slower but functional without a discrete GPU). DreamBooth (Google Research, arXiv August 2022) enabled subject-specific personalization from 3–5 input images. AUTOMATIC1111's stable-diffusion-webui, started in late August 2022, grew into a feature-rich web UI with img2img (modifying existing images guided by text), inpainting (replacing masked regions using text prompts), negative prompts, LoRA support and ESRGAN upscaling. LoRA (arXiv June 2021 for language models, adapted for Stable Diffusion by the community later) allowed training a small adapter (10–200 MB) from a few dozen images, so users could capture specific art styles, characters or subjects without training the full model. ControlNet (Stanford, arXiv February 2023) added spatial conditioning on depth maps, human pose skeletons, edge maps and segmentation masks, giving artists compositional control that text prompting alone could not.

In January 2023 three artists, Sarah Andersen, Kelly McKernan and Karla Ortiz, filed a class-action suit against Stability AI and others, and Getty Images began legal action against Stability AI over the use of its watermarked photos in the training data. The question was still unresolved at the time of Stable Diffusion XL (July 2023) and Stable Diffusion 3 (announced February 2024).

**Sources:** [Stable Diffusion Public Release (Stability AI)](http://stability.ai/news-updates/stable-diffusion-public-release), [High-Resolution Image Synthesis with Latent Diffusion Models (arXiv)](https://arxiv.org/abs/2112.10752), [LoRA: Low-Rank Adaptation of Large Language Models (arXiv)](https://arxiv.org/abs/2106.09685), [Stable Diffusion v1-4 model card (Hugging Face)](https://huggingface.co/CompVis/stable-diffusion-v1-4)
