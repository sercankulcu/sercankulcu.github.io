---
title: 'Measurement: Turning Nature into Numbers'
date: 2025-08-05
description: "From the lost Mars Climate Orbiter to the 2019 redefinition of the kilogram, the essay explains units, calibration, error, uncertainty and Goodhart's warning."
permalink: /nature/055-measurement-turning-nature-into-numbers/
chapter: 4
chapter_title: 'Knowing and the Philosophy of Science'
order: 55
tags:
   - measurement
   - scale
   - uncertainty
   - scientific-method
---

Science does not only observe; it measures. Measurement turns features of the world into quantities that can be compared, modelled, tested and shared. But a measurement is not just a number. On its own, "12.4" means almost nothing. Twelve point four what? Measured how, with which instrument, under what conditions, and with what uncertainty? A scientific measurement is a structured relationship between the world, a procedure, a reference standard and a numerical result.

## Deciding What Is Being Measured

Before we can measure something, we have to decide what the quantity means. Length seems obvious, yet even length needs a procedure: between which points, at what moment, in which frame of reference? Temperature seems obvious too, but it is not "how hot something feels". It is a physical quantity connected to the statistical behaviour of matter, defined in practice through calibrated thermometers.

Scientists often handle this with operational definitions, which say how a quantity is determined in practice. Reaction time might be defined as the time between a stimulus and a button press, blood pressure by a fixed clinical protocol, and the brightness of a star by a detector's response in a particular band of wavelengths. Operational definitions make abstract ideas testable. They can also oversimplify, if the operation captures only part of what we care about.

Behind all this lies a principle that gets its own essay later in this part: the map is not the territory. A thermometer reading is not temperature, a ruler mark is not length, and a detector count is not a particle. Measurements are representations that stand in a calibrated relationship to physical properties. The aim is not to confuse the number with nature but to build a reliable bridge between them.

## Units and Their Standards

Numbers become useful when they carry units, because units make quantities comparable across laboratories and countries. The cost of getting this wrong can be very concrete. In 1999 NASA lost the Mars Climate Orbiter because one team's software reported thruster impulse in pound-force seconds while another team's software expected newton-seconds. The spacecraft came in too low and was destroyed in the Martian atmosphere. Metrology, the science of measurement, exists largely to keep this shared language consistent.

The International System of Units, or SI, has seven base units: the second, metre, kilogram, ampere, kelvin, mole and candela. Their history shows a steady move away from particular objects toward universal constants. In the 1790s the metre was defined as one ten-millionth of the distance from the North Pole to the equator along the meridian through Paris. Later it was the length of a metal bar kept near Paris. Since 1983 it has been defined through the speed of light, which is fixed at exactly

$$c = 299\,792\,458\ \text{m/s},$$

so a metre is the distance light travels in $$1/299\,792\,458$$ of a second. The second itself is defined by atoms: it is the duration of exactly 9,192,631,770 cycles of the radiation from a particular transition in caesium-133 atoms. Atomic clocks rely on the fact that every caesium atom behaves the same way, so ordinary timekeeping now rests on quantum physics rather than on the rotation of the Earth.

The last big step came in 2019. Until then the kilogram was defined by a single platinum-iridium cylinder kept in a vault at Sèvres, near Paris, and copies of it had slowly drifted by tens of micrograms over a century. Now the kilogram is defined by fixing the value of Planck's constant, and the kelvin by fixing Boltzmann's constant. In principle, any well-equipped laboratory anywhere can realise these units without visiting a vault.

## Accuracy, Precision and Error

Standards mean little unless instruments are compared with them, and this is calibration. If a scale reads 100 grams when a certified 100-gram mass is placed on it, we have reason to trust it. But calibration is not a one-time ritual. Instruments drift, sensors age and conditions change, so precise work needs regular checks. Good laboratories go further and keep traceability, a documented chain of calibrations linking each result back to recognised standards. That chain is what lets a blood test in one hospital be compared with one in another, or a climate record from the 1970s with one from today.

Accuracy and precision are often confused. Accuracy is how close a measurement is to the true or accepted value. Precision is how tightly repeated measurements cluster. A scale that always reads 2 grams too high can be very precise and still inaccurate. This difference matches the two main kinds of error. Random errors, from thermal fluctuations, electronic noise or small sample sizes, scatter results in both directions, and averaging many measurements reduces them. Systematic errors, from a miscalibrated instrument, a biased sample, a wrong background subtraction or a flawed assumption in the analysis, push every result the same way. Repeating a biased measurement a thousand times does not fix it. Systematic errors are often the more dangerous kind, because they produce results that look precise but are wrong.

For this reason a scientific measurement should state its uncertainty, as in

$$L = 10.2 \pm 0.3\ \text{cm}.$$

The uncertainty is not an admission of carelessness. It describes the limits of the measurement process and may combine statistical scatter, calibration error, systematic effects and assumptions in the model. A number without its uncertainty can hide more than it reveals.

The digits we write carry the same message. If a ruler is marked only in millimetres, reporting a length as 12.345678 centimetres claims a precision the ruler never had, and the honest report is something like 12.3 or 12.35 centimetres. Every digit is a small claim, and unjustified digits express unjustified confidence. Scientific notation helps make this explicit for very large or small numbers: writing $$1.20 \times 10^{3}$$ rather than 1200 shows that the zero after the 2 was actually measured.

## What an Instrument Can and Cannot Do

Each instrument also has a characteristic range of what it can do. Resolution is the smallest difference it can distinguish: a digital thermometer may show tenths of a degree, and a camera has a finite number of pixels. If two states differ by less than the resolution, the instrument treats them as the same, even though nature may not. Sensitivity is how strongly the output changes when the measured quantity changes, which is not the same thing, since a display may show many digits while responding only sluggishly. Dynamic range sets the span of values an instrument can handle: a detector built for faint starlight may saturate when pointed at something bright. Finally there is the detection limit. A chemical test has a minimum concentration it can detect, and below that limit a negative result does not mean the substance is absent. Choosing an instrument with the right characteristics is part of designing an experiment.

Measuring also disturbs what is measured. A thermometer takes heat from the liquid it is placed in, a probe changes the current in a circuit, and a microscope beam can damage a sample. This becomes especially important at quantum scales, but it is not unique to quantum physics, because every measuring device is itself a physical system interacting with another.

## Measuring Through Models

Many modern measurements involve a model between the signal and the quantity we want. A detector records a voltage but we want a particle's energy; a telescope records photon counts but we want a star's temperature; a medical scanner records raw signals and then reconstructs an image. At very small scales, properties of particles are inferred from scattering patterns, decay products and spectra. At very large scales, astronomers build a distance ladder: parallax for nearby stars, standard candles such as Cepheid variables and certain supernovae for more distant galaxies, and the relationship between redshift and distance beyond that. Each rung is calibrated by the one below. Measurement can even reach into the past, since the light of a distant galaxy left it long ago, radioactive isotopes record the age of rocks, and tree rings record past climate.

Some quantities depend on models much more than others. A detector count is close to raw observation, while the mass of a galaxy depends on a theory of gravity. The Hubble constant, which measures how fast the universe is expanding, shows what this can mean in practice. Measurements built on the distance ladder give about 73 kilometres per second per megaparsec, while values inferred from the cosmic microwave background give about 67, and the disagreement has persisted for years. Either some systematic error is hiding in one of the chains, or the standard cosmological model is missing something. Model-dependent measurements are still scientific, but their uncertainty includes their theoretical assumptions.

## When Numbers Mislead

Not everything can be measured. Some quantities have no simultaneous sharp values in quantum theory, some regions lie beyond causal horizons, and some events left no traces. Measurement greatly expands what we know without making reality transparent. Numbers can also mislead by looking more objective than they are. A badly defined quantity can produce precise nonsense: an index may squeeze several different things into one score, a psychological trait may be measured through a weak proxy, and a ranking may depend heavily on arbitrary weights.

Measurement also shapes what gets studied. Easy quantities attract research while hard ones are neglected, and once people are rewarded for hitting a number, they change their behaviour to hit it. The economist Charles Goodhart made this point about monetary targets in 1975, and the anthropologist Marilyn Strathern later put it in its best-known form: when a measure becomes a target, it ceases to be a good measure. A good measurement, then, defines what is being measured, ties it to a reproducible procedure and reports the result with an honest uncertainty. That does not remove interpretation, but it disciplines it. Even then, a number does not settle a scientific question by itself. The same measurement may strongly support one theory, weakly support another and say nothing about a third, and it is that relationship between data and competing claims that turns measurement into evidence.
