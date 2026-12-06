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

Stability AI released Stable Diffusion 1.4 publicly on August 22, 2022, making the model weights downloadable under the CreativeML Open RAIL-M license (allowing commercial use with behavioral restrictions, unlike prior generative image models locked behind APIs). The model had been developed by CompVis (Ludwig Maximilian University of Munich, led by Robin Rombach) with funding from Stability AI and collaboration from Runway ML, based on the "Latent Diffusion Models" paper (Rombach et al., arXiv December 2021, CVPR 2022). The training dataset was LAION-5B (5.85 billion image-text pairs scraped from the public web), the largest openly published training dataset at the time, curated by the LAION non-profit organization. The SD 1.x models fit in approximately 4 GB (fp32 weights) or 2 GB (fp16), runnable on consumer NVIDIA GPUs with 6–8 GB VRAM — a stark contrast to DALL-E 2 (OpenAI, April 2022, hosted-only, pay-per-use) and Midjourney (March 2022, Discord bot, subscription, closed source).

The architecture used a three-component pipeline implementing Latent Diffusion: a VAE (Variational Autoencoder) encoder compressed 512×512 RGB images (768KB uncompressed) to 64×64 latent representations (64KB, an 8× spatial reduction in each dimension), reducing the computational space by 64× compared to pixel-space diffusion. A CLIP text encoder (ViT-L/14, from OpenAI's CLIP model) converted the user's text prompt into a 77-token embedding sequence. A U-Net denoiser (the core generative model, ~860M parameters for SD 1.x) iteratively removed noise from the latent representation over 20–50 steps (configurable), conditioned on the text embedding at each step via cross-attention layers. The VAE decoder then expanded the denoised 64×64 latent back to 512×512 RGB.

The open weights let anyone build on the model, which distinguished Stable Diffusion from API-gated competitors.

## Afterwards

The model later became usable on Apple Silicon M1/M2 Macs as well (via PyTorch's MPS backend and Apple's Core ML port, slower but functional without a discrete GPU). DreamBooth (Google Research, arXiv August 2022) enabled subject-specific personalization from 3–5 input images. AUTOMATIC1111 (stable-diffusion-webui, September 2022) provided a feature-rich web UI with img2img (modifying existing images guided by text), inpainting (replacing masked regions using text prompts), negative prompts, LoRA (Low-Rank Adaptation) model fine-tuning support, and ESRGAN upscaling. LoRA fine-tuning (arXiv June 2021 for LLMs, adapted for SD) allowed training a small adapter (10–200MB) that modified Stable Diffusion's outputs using 20–100 labeled images, enabling users to capture specific art styles, characters, or subjects without training the full model. ControlNet (Stanford, arXiv February 2023) added spatial conditioning on depth maps, human pose skeletons, edge maps (Canny/HED), and segmentation masks, giving artists precise compositional control that text prompting alone couldn't achieve.

Getty Images filed a copyright lawsuit against Stability AI in January 2023, citing the inclusion of Getty's watermarked images in LAION-5B's training data. Class-action suits from artists (including Sarah Andersen, Kelly McKernan, and Karla Ortiz) followed in January 2023 and March 2023, initiating the legal debate over whether training on copyrighted images without license or compensation constitutes copyright infringement. The question was still unresolved at the time of Stable Diffusion XL (July 2023) and SD 3.0 (February 2024).

**Sources:** [Stable Diffusion Public Release (Stability AI)](http://stability.ai/news-updates/stable-diffusion-public-release), [High-Resolution Image Synthesis with Latent Diffusion Models (arXiv)](https://arxiv.org/abs/2112.10752), [LoRA: Low-Rank Adaptation of Large Language Models (arXiv)](https://arxiv.org/abs/2106.09685)
