---
title: 'Morphogenesis: How Form Builds Itself'
date: 2025-12-04
description: "Wolpert's French flag, Turing's reaction-diffusion, cell sorting, apoptosis and Hox genes show bodies being built by local processes rather than a stored plan."
permalink: /nature/176-morphogenesis-how-form-builds-itself/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 176
tags:
   - development
   - order
   - turing
   - self-organization
---

An embryo begins as a small cluster of nearly identical cells. Some weeks later it has a head and a tail, limbs, organs, a left and a right side, and sharp boundaries between tissues. Where does this geometry come from? [The essay on genotype and phenotype](/nature/175-genotype-and-phenotype/) argued that DNA contains no literal picture of the body. Form therefore has to be generated, step by step, by the cells themselves. The study of how biological form arises is called **morphogenesis**, and its central lesson is that a body is built by many local processes interacting, not copied from a stored plan.

## Form Is Made, Not Unfolded

For a long time many naturalists favoured **preformationism**, the idea that the organism already exists in miniature inside the egg or sperm, and development merely enlarges it. In 1694 the Dutch microscopist Nicolaas Hartsoeker drew a tiny curled human figure inside a sperm cell, an image that has become the emblem of this view. The rival idea, **epigenesis**, goes back to Aristotle and was argued on observational grounds by Caspar Friedrich Wolff in 1759: form develops through a sequence of interactions, with new structures appearing that were not there before. Modern embryology settled firmly on the side of epigenesis. Development is a dynamic process of growth, cell division, movement, chemical signalling and mechanical force, and complex structure is produced over time through coordinated local interactions.

## Knowing Where You Are

To build a pattern, cells need to know, in some sense, where they are. A common way to supply that information is a chemical gradient. A group of cells at one end of a tissue releases a signalling molecule, which spreads and decays, so its concentration is high near the source and low far away. Cells read the local concentration, and different thresholds switch on different sets of genes. Such a molecule is called a **morphogen**. The first one to be identified with certainty was Bicoid in the fruit fly: in 1988 Wolfgang Driever and Christiane Nüsslein-Volhard showed that Bicoid protein forms a gradient from the head end of the early embryo and that the amount of it decides how much of the embryo becomes head.

Lewis Wolpert gave this idea its best-known picture in 1969, the **French flag model**. Imagine a row of cells along a gradient. Cells above a high threshold become blue, cells between two thresholds become white, and cells below the low threshold become red. One smooth signal and two thresholds produce three sharply bounded regions. No cell needs a map of the whole organism. Each responds to nearby signals, its own internal state and its mechanical surroundings, and the global pattern emerges from these local responses.

## Patterns from Instability

A gradient needs a source to start from. Alan Turing asked how a pattern could arise even without one, in a tissue that starts out uniform. In his 1952 paper "The Chemical Basis of Morphogenesis" he proposed a mathematical theory of **reaction–diffusion**: two or more chemicals react with each other and diffuse at different rates. A simplified system has the form

$$
\frac{\partial u}{\partial t}=D_u\nabla^2u+f(u,v)
$$

$$
\frac{\partial v}{\partial t}=D_v\nabla^2v+g(u,v)
$$

where $$u$$ and $$v$$ are concentrations, $$D_u$$ and $$D_v$$ their diffusion rates, and $$f$$ and $$g$$ describe the local reactions. The surprising result is that diffusion, which normally smooths differences away, can destabilise a chemical mixture that would be perfectly stable if it were well stirred. This is the **Turing instability**.

The mechanism is easiest to see in the activator–inhibitor form that Alfred Gierer and Hans Meinhardt developed in 1972. Suppose $$u$$ is an activator that promotes its own production and also produces $$v$$, an inhibitor that suppresses $$u$$. Suppose too that the inhibitor diffuses much faster, so $$D_v$$ is much larger than $$D_u$$. Where a random fluctuation raises $$u$$ slightly, the activator amplifies itself locally, while the inhibitor it produces spreads out and suppresses activation in the surrounding ring. The result is a peak of activity surrounded by a zone of quiet, and further away, beyond the inhibitor's reach, another peak can form. Short-range activation and long-range inhibition turn a uniform state into spots or stripes with a characteristic spacing, set by the rates of reaction and diffusion rather than by any template.

Reaction–diffusion mechanisms have been studied in animal pigmentation, the spacing of hair follicles and feathers, and the spacing of digits. In 1995 Shigeru Kondo and Rihito Asai showed that the stripes of the angelfish *Pomacanthus* do not simply grow with the fish: as the fish gets larger, new stripes appear between the old ones, rearranging in the way a Turing model predicts. Not every biological pattern is a pure Turing pattern, and many combine gradients, reaction–diffusion and mechanics, but Turing's framework showed that order can come from instability.

## Cells That Move, Push and Die

Chemistry alone does not make a shape. Cells also migrate, rearrange and fold as sheets. During **gastrulation**, the early embryo undergoes dramatic rearrangements that set up its body layers and main axes; a famous remark credited to Wolpert says that it is not birth, marriage or death but gastrulation that is the most important time in one's life. Cells exert force, adhere to one another, pull on their neighbours and change shape, and tissue mechanics contributes directly to form. The influence runs both ways: genes affect mechanics, and mechanics affects gene activity. A signalling pathway changes the shape of a cell, the new shape alters the stress on the tissue, and the stress in turn changes signalling. Development contains feedback across molecular and physical levels.

Simple preferences of individual cells can create organised tissues. In the 1950s Philip Townes and Johannes Holtfreter mixed dissociated cells from different amphibian tissues and watched them sort themselves back into layers. Malcolm Steinberg's **differential adhesion hypothesis** of 1963 explained this in physical terms: cells that stick more strongly to each other gather in the interior, like the more cohesive of two liquids that do not mix, and less adhesive cells end up outside. Tissue organisation emerges without a central organiser.

Construction also requires destruction. Programmed cell death, **apoptosis**, removes cells where they are not wanted. In the developing human hand the digits first form within a paddle, and the tissue between them dies away to separate the fingers; in a duck's foot much of that tissue survives and becomes the web. Morphogenesis is partly sculptural.

Organs such as lungs and kidneys grow by repeated branching: a bud extends, splits, and each branch repeats the process. In the human lung the airways divide roughly twenty-three times between the windpipe and the air sacs. Finite local rules produce recursive geometry, the same theme met earlier in the essays on fractals and L-systems. The branching resembles a fractal and greatly increases surface area and transport efficiency, but it has a finite number of levels and is shaped by developmental constraints, so it is not an ideal mathematical fractal.

## Breaking Symmetry and Reusing Tools

A fertilised egg can be nearly symmetric, yet the embryo must develop a head-to-tail axis and, in many animals, consistent differences between left and right. The heart of a human is on the left, the liver on the right. Something must break the symmetry and do it reliably. In mammals one well-studied step involves tiny rotating cilia in a small pit of the early embryo called the node. Their tilted rotation drives a leftward flow of fluid, which Shigenori Nonaka and colleagues described in mice in 1998, and the flow triggers left-specific gene activity. A small, consistent bias is amplified into large-scale organisation.

Behind these events lie gene regulatory networks, genes that control other genes. Such networks behave like dynamical systems, with stable states that correspond to different cell types and developmental programs, and form is generated by transitions between those states. The **Hox genes** are a famous part of this machinery. First studied through mutations in fruit flies, such as Edward Lewis's work on flies with an extra pair of wings, they specify the identity of regions along the body axis in a wide range of animals. They do not encode body parts directly; they tell cells which region they belong to, and other genes do the building. Remarkably, the order of Hox genes along the chromosome generally matches the order of the body regions they control. Lewis shared the 1995 Nobel Prize in Physiology or Medicine with Nüsslein-Volhard and Eric Wieschaus for this line of work on the genetics of early development.

Evolution often reuses such developmental toolkits. Similar signalling pathways help build limbs, eyes and segments in animals that last shared an ancestor hundreds of millions of years ago, and new forms often arise by changing when and where old mechanisms operate rather than by inventing new genes. **Evolutionary developmental biology**, or evo-devo, studies how changes in developmental systems produce evolutionary change. Evolution, in this view, modifies the rules that generate form.

## Robust Form Without a Blueprint

So where is the information for shape? Not in one place. It is distributed across the genome, gradients, signalling, mechanics, the geometry of the tissue so far and the history of the embryo. No cell holds a master three-dimensional plan and directs the others. Development is decentralised: local rules and feedback produce coherent global form, which makes it a clear example of self-organization.

This organisation is also surprisingly robust. In 1891 Hans Driesch separated the two cells of an early sea urchin embryo, and each developed into a complete, smaller larva instead of half an animal. Embryos can often compensate for lost or disturbed cells if the change happens early enough. Classical embryology described such self-regulating regions as **developmental fields**, and in 1924 Hans Spemann and Hilde Mangold showed that a small piece of tissue transplanted into a newt embryo, now called the organizer, could induce a second body axis in its host. The molecular details known today are much richer, but the systems idea remains useful. One way to think about it is that certain forms act like attractors in a high-dimensional state space of development: many different starting conditions and perturbations still converge on similar outcomes.

Morphogenesis therefore shows that form can be produced without a stored picture. The genome supplies molecular resources and regulatory structure, physics supplies constraints, cells interact, and the body emerges from all of these together; it is generated rather than printed. Morphogenesis still depends on living cells and genetic regulation, though, and nature also builds ordered structures, from crystals to membranes and molecular complexes, with no living builder at all. An embryo makes use of the same physics, but it adds cells that respond to what has already been built.
