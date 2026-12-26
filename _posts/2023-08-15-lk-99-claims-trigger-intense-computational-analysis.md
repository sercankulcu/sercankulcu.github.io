---
title: LK-99 Claims Trigger Intense Computational Analysis
excerpt: "The July 2023 LK-99 room-temperature superconductor claim: rapid DFT calculations, failed replications, and lessons about open science and viral claims."
date: 2023-08-15
permalink: /posts/2023/08/lk-99-claims-trigger-intense-computational-analysis/
tags:
  - science
  - computing-history
---

On July 22, 2023, two preprint papers appeared on arXiv from Sukbae Lee and colleagues at the Quantum Energy Research Center in Seoul, claiming that a lead-apatite compound doped with copper — chemical formula Pb₉Cu(PO₄)₆O, dubbed LK-99 — exhibited superconductivity at room temperature and ambient pressure. A video showing a small pellet partially levitating above a magnet (a demonstration of the Meissner effect, in which superconductors expel magnetic fields) spread on social media within days. If true, the claim would be the most significant physics discovery in decades: room-temperature superconductors would transform power transmission, computing, and MRI machines by eliminating the need for liquid helium or liquid nitrogen cooling.

Computational physicists began density functional theory (DFT) calculations within days. Sinéad Griffin at Lawrence Berkeley National Laboratory posted results on July 31, 2023 showing that copper substitution on a specific lead site in the apatite crystal structure created flat electronic bands near the Fermi level — consistent with strongly correlated electron physics that can host exotic phenomena including superconductivity. DFT at this level runs on modern computing clusters in hours, making it a rapid first-pass screening tool. Groups at multiple institutions across China, the U.S., Russia, and India simultaneously synthesized LK-99 samples, racing to confirm or refute the original claim. This experimental rush — many groups posting raw data and synthesis notes publicly as they worked — was itself unusual: the combination of social media virality and ArXiv preprints compressing the normal months-long peer review cycle into days.

By mid-August 2023, multiple independent synthesis attempts failed to reproduce superconductivity. Researchers identified that the partial levitation video was most likely caused by ferromagnetism (a thin ferromagnetic flake can stand up on one edge above a strong magnet), not the Meissner effect; pure LK-99 is a semiconductor or insulator, not a superconductor. A resistance anomaly near 105°C that the original authors cited as a superconducting transition was traced to a Cu₂S impurity phase that undergoes a structural transition at that temperature. The episode is already a case study in the dynamics of rapid open science: preprints and social media enabled remarkable speed but also amplified an extraordinary unverified claim globally before basic replication had occurred.

## Afterwards

The Korean Society of Superconductivity and Cryogenics (the body that reviewed the claim), in December 2023, concluded that there was no evidence of room-temperature superconductivity in LK-99 and found significant problems with the original experimental methodology.

**Sources:** [The First Room-Temperature Ambient-Pressure Superconductor (arXiv)](https://arxiv.org/abs/2307.12008), [Nature news, 16 August 2023](https://www.nature.com/articles/d41586-023-02585-7), [Ferromagnetic half levitation of LK-99-like synthetic samples (arXiv)](https://arxiv.org/abs/2308.03110)
