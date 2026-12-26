---
title: James Webb Telescope Images Showcase Massive Scientific Computing
excerpt: "How JWST's first images of July 2022 were made: the calibration pipeline at STScI, the drizzle algorithm, public data in MAST, and operating a telescope at L2."
date: 2022-07-15
permalink: /posts/2022/07/james-webb-telescope-images-showcase-massive-scientific-computing/
tags:
  - technology
  - computing-history
  - history
---

On July 12, NASA released the first full-colour science images from the James Webb Space Telescope. President Biden had shown one of them a day earlier at the White House: SMACS 0723, a deep field full of galaxies bent and stretched by the gravity of a foreground cluster. The pictures are beautiful, but what interests me as a computer engineer is how much software stands between a detector in space and a picture on my screen.

## Six months of setup

JWST launched on December 25, 2021, on an Ariane 5. Over about two weeks it unfolded its sunshield and its 18-segment gold mirror, and on January 24 it reached its orbit around the Sun-Earth L2 point, about 1.5 million kilometres from Earth on the side away from the Sun. Mirror alignment finished on April 28, and the last of the 17 observing modes of the four science instruments was declared ready on July 10.

The first release covered five targets. The SMACS 0723 deep field shows galaxies whose light left them more than 13 billion years ago. The Carina Nebula image looks through dust that hides young stars from visible-light telescopes. For the exoplanet WASP-96b, Webb produced a spectrum rather than a picture, with a clear signature of water vapour and evidence of clouds and haze. The Southern Ring Nebula appears in both NIRCam and MIRI images, and Stephan's Quintet is a group of five galaxies, four of which are interacting with each other.

## A photograph that is really a measurement

None of these is a photograph in the usual sense. The near-infrared instruments use mercury cadmium telluride (HgCdTe) detectors, and MIRI uses arsenic-doped silicon. They count photons at wavelengths our eyes cannot see. Turning those counts into science data is the job of the calibration pipeline written at the Space Telescope Science Institute (STScI) in Baltimore, which runs Webb's science operations for NASA. The pipeline is open-source Python, and it works in three stages:

1. **Detector level.** The detectors are read many times during each exposure, so the software fits a slope to each pixel's rising signal. Along the way it subtracts bias and dark current, corrects for non-linearity, flags saturated pixels and detects the sudden jumps caused by cosmic rays.
2. **Single exposure.** Flat-fielding evens out pixel-to-pixel differences in sensitivity, flux calibration converts counts into physical units (images are given in megajanskys per steradian), and each image gets an exact map from pixel to sky position that includes the instrument's optical distortion.
3. **Combined product.** Webb usually takes several exposures with small pointing offsets, called dithers. The pipeline aligns them, rejects outlier pixels that appear in only one exposure, and resamples everything onto a common grid with the drizzle algorithm. Drizzle was developed by Andrew Fruchter and Richard Hook to combine the dithered Hubble Deep Field images, and it recovers detail finer than a single detector pixel.

The colours come last. Image processors at STScI assign visible colours to infrared filters, keeping the order (shorter wavelengths blue, longer wavelengths red), so the colour still means something even though it is chosen by people.

## Open data and a remote machine

All this data goes to the Mikulski Archive for Space Telescopes (MAST), which already holds Hubble, Kepler and TESS data. The first-image observations were public at once, and normal observing programmes usually have a 12-month exclusive period before their data opens to everyone. Files come in the standard FITS format, and most astronomers read them with Astropy, the community Python library.

Operating the telescope is a software problem too. Observations are planned with STScI's Astronomer's Proposal Tool. Webb collects about 57 GB of science data a day and sends it to the Deep Space Network over a Ka-band link of up to 28 Mbit/s. Light takes about five seconds each way, so nobody can steer it in real time. The observatory runs pre-planned observation scripts on board, and its fault protection has to put it in a safe state by itself if something goes wrong.

My view: the mirror gets the headlines, and it deserves them. But the images we saw this week also depend on decades of careful, mostly invisible software work, much of it open and reused from Hubble. That is a good argument for writing scientific code as if other people will build on it for the next twenty years.

**Sources:** [Webb's First Images (NASA)](https://science.nasa.gov/mission/webb/webbs-first-images), [James Webb Space Telescope (NASA)](https://science.nasa.gov/mission/webb/), [JWST Science Calibration Pipeline (STScI)](https://jwst-docs.stsci.edu/jwst-science-calibration-pipeline), [JWST/NIRCam Coronagraphy: Commissioning and First On-Sky Results (arXiv)](https://arxiv.org/abs/2208.00998)
