---
title: 'Fractals in Nature'
date: 2025-10-08
description: "Lungs, trees, river networks, random aggregation and clouds show how transport, erosion, sticking and turbulence make fractal forms over limited ranges."
permalink: /nature/119-fractals-in-nature/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 119
tags:
   - fractals
   - scaling
   - complexity
---

Trees, rivers, clouds, lungs, lightning and mountain ranges all look fractal, and earlier essays in this chapter have used them as examples. Natural fractals, however, differ from mathematical ones: they are finite, approximate, noisy and limited to a range of scales. Listing more examples does not help much. A more useful question is why such forms appear, and the answer usually comes down to a few kinds of process. Looking at these processes also shows where the fractal description works and where it is only decoration.

## Networks That Distribute and Collect

Many natural fractals are transport networks. A tree must connect roots to soil and leaves to sunlight, and it does this by branching: trunk to limbs, limbs to branches, branches to twigs. Roots branch in the soil for the same reason, balancing the area they explore against the cost of carrying water back. Growth history, wind, light and damage make each tree different, so the self-similarity is approximate, but the logic is the same in every species.

The human lung shows how far such branching can go. In Ewald Weibel's classic 1963 model, the airway divides about 23 times between the trachea and the tiny air sacs, the alveoli. Each division roughly doubles the number of tubes, so a single pipe becomes millions of small ones, and the total exchange surface reaches tens of square metres inside a chest of a few litres. Blood vessels do the same in reverse, dividing from the aorta through arteries and arterioles down to capillaries, so that almost every cell in the body is within a short distance of a capillary. In 1997 Geoffrey West, James Brown and Brian Enquist proposed that the geometry of such space-filling networks explains why an animal's metabolic rate grows roughly as the three-quarter power of its body mass. The theory remains debated, but it shows how network geometry can be tied to a measurable biological law.

A caution belongs here. Branching networks reduce transport costs while covering a large volume, which looks like optimization, but real organisms are limited by development, evolutionary history and materials. They are compromises, not perfect optima, and not every fractal-looking form in biology is an adaptation. Some are simply by-products of how cells grow. Neurons, whose branching dendrites collect signals from thousands of other cells, and coral colonies, whose branches respond to water flow, light and competition, show fractal features, but no single rule describes them all.

## Networks Carved by Feedback

River networks are also branching, but nobody designs them. Rain falls on a slope, water collects in small hollows, and flowing water erodes its channel, which then collects more water and erodes faster. Small differences in terrain decide where channels start, and feedback reinforces the routes that win. The result is a hierarchy of streams joining larger channels. In 1945 the hydrologist Robert Horton showed that the numbers and lengths of streams at each level of this hierarchy follow regular ratios, and in 1957 John Hack found that the length of the main stream grows roughly as the 0.6 power of the basin area. Because 0.6 is more than one half, the main stream gets relatively longer as basins get bigger, so large basins are not simply enlarged copies of small ones; they tend to be more elongated.

Mountains and coastlines are shaped by similar competition between processes: uplift raises terrain, while rain, frost, rivers, waves and sea-level changes wear it down. Terrain surfaces show roughness over a range of scales, and digital elevation models are routinely analyzed with fractal measures. Cracks belong here too. A crack grows where stress is concentrated, and in a material that is not uniform, small weak spots decide where it turns or splits, leaving fracture surfaces that are rough over several scales.

## Growth by Random Sticking

A third process needs only randomness and stickiness. In 1981 Thomas Witten and Leonard Sander described **diffusion-limited aggregation**. A single particle sits at the center. Another particle wanders randomly until it touches the first and sticks. Then another wanders in, and so on. Because a wandering particle is much more likely to hit the tips of the cluster than to find its way into the inner gaps, tips grow faster than hollows, and the cluster becomes a branching, feathery shape. In two dimensions its fractal dimension is about 1.71. The same shapes appear in metal deposits grown by electrolysis, in mineral "dendrites" on rock surfaces, in the fingers that form when air is pushed into a thin layer of oil, and in the branching of electrical breakdown. Lightning, which follows unstable paths through air where small irregularities decide each fork, resembles trees and rivers for a similar reason, even though the physics is completely different.

Snowflakes grow by a related mechanism. The tips of a growing ice crystal reach further into the humid air and grow faster, which produces branches, while the hexagonal structure of ice sets their directions. The result can look fractal, but a snowflake has only a few levels of branching, not an endless series. Fractals of this kind are random: the rule fixes a distribution of shapes and a dimension, not one exact form.

## Turbulence and Clouds

Clouds owe their shapes to turbulence, in which large eddies feed smaller ones and the boundaries between moist and dry air are constantly stretched and folded. In 1982 Shaun Lovejoy compared the areas and perimeters of rain and cloud regions in radar and satellite images, covering sizes from about one square kilometre to over a million. The relationship followed a single power law, corresponding to a perimeter dimension of about 1.35, across that whole range. This was one of the first convincing demonstrations of fractal scaling in the atmosphere.

Turbulence also shows the limits of a single number. Its intensity is patchy: in some regions energy is dissipated far more strongly than in others, and different regions scale differently. Such systems are called **multifractal**, and they need a whole spectrum of exponents rather than one dimension.

## Looking Fractal Is Not Enough

Romanesco broccoli, with its cones made of smaller spiraling cones, and fern fronds made of leaflets shaped like the whole frond, are the most popular images of natural self-similarity. They are striking, but both repeat for only a few levels before biology imposes a limit. Every natural fractal has cutoffs. At large scales the boundary changes character; at small scales the discrete structure of cells, grains or molecules takes over. A scientific claim should therefore say "fractal over this range", never "fractal forever".

Fractal analysis is used in geology, biology, materials science and image processing to quantify roughness and branching. Yet a dimension describes a pattern; it does not explain it. A form that looks fractal to the eye may not follow any robust scaling law, and visual resemblance is subjective. The mechanisms above, transport networks, erosion feedback, random aggregation and turbulent cascades, are what turn the fractal idea from decorative language into science. In each case, a simple local rule applied again and again generates structure across many scales, and the next essays make such generating rules explicit, starting with the transformations that can draw a fern.
