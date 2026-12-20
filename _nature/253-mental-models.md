---
title: 'Mental Models'
date: 2026-02-19
description: "From Craik's small-scale model and Tolman's cognitive maps to false-belief tasks and Johnson-Laird's reasoning, minds predict by building simplified models."
permalink: /nature/253-mental-models/
chapter: 14
chapter_title: 'Brain, Mind, and Self'
order: 253
tags:
   - models
   - cognition
   - simulation
   - representation
   - reasoning
---

A mind does not merely react; it anticipates. To do that it builds simplified internal models of places, people, causes and possibilities. The Scottish psychologist Kenneth Craik put the idea clearly in *The Nature of Explanation* (1943): an organism that carries a "small-scale model" of the world in its head can try out alternatives before acting and respond to situations before they arise. A mental model is not a perfect copy of reality. It is a working representation used to predict, explain and act, and its value lies in what it lets the mind do.

Suppose you are trying to move a sofa through a narrow doorway. Before lifting anything, you may picture rotating it, tilting it, trying another angle. You are running an internal simulation, and the model you use is selective. You may know the layout of your home well without remembering the texture of the walls, every object in each room or the exact dimensions. The model keeps the structure that matters, such as regularities, causal relations and useful distinctions, and drops the rest. That compression is what makes it usable.

## Models of Space, Cause and Time

The modern study of internal models began with space. In his 1948 paper "Cognitive Maps in Rats and Men," Edward Tolman described rats that, when their usual route through a maze was blocked, chose a new path heading toward the goal. They seemed to have learned the layout of the environment, not just a fixed chain of stimulus and response. Tolman called this a cognitive map. Decades later, place cells, grid cells and related neurons in the hippocampal system provided biological evidence for structured spatial representation, although a cognitive map is a property of the whole system, not of one cell type.

Mental models also represent causes. If we model a switch as controlling a light, we expect that flipping it will change the illumination, and causal knowledge of this kind is what lets us intervene in the world. It also lets us ask counterfactual questions: what would happen if the switch failed, or if I took another route? Models can represent change over time as well, as in the steps of a recipe, the stages of a project or the likely course of a conversation.

## Models of Other Minds and of Ourselves

Humans also build models of other people, inferring their beliefs, goals and intentions in order to predict what they will do. The capacity to represent mental states in others is called theory of mind. It means understanding that another person may know something we do not, believe something false or want something different.

The classic test is the false-belief task. In Heinz Wimmer and Josef Perner's 1983 version, a child watches a puppet put chocolate in one cupboard and leave; while he is away, his mother moves it to another. Asked where the puppet will look, most four-year-olds point to the original cupboard, while most younger children point to where the chocolate really is. Success requires separating my knowledge from their belief, which means running one model inside another. Such nesting can go deeper ("I think that she believes that he intends...") and is central to strategy, deception and cooperation, though each extra level is costly.

The mind models itself too: its body, abilities, personality and intentions. These self-models help coordinate behaviour, even though they are often inaccurate. The body schema is the largely unconscious representation of the body's configuration that lets us move without calculating the position of every limb. Body image is a related but more conscious and evaluative idea, concerning how we perceive and judge our own bodies, and the two can come apart.

Motor control relies on internal models in a precise sense. Researchers such as Daniel Wolpert and Mitsuo Kawato distinguish forward models, which take the current state and a motor command and predict the resulting sensory state, from inverse models, which work out which command would produce a desired outcome. Comparing the predicted outcome with actual input yields a prediction error, which is used to correct both the action and the model. This is one reason you cannot tickle yourself: your brain predicts the sensation of your own movement and dampens it.

## Reasoning With Models

In *Mental Models* (1983), Philip Johnson-Laird argued that people often reason not by applying formal logical rules but by constructing situations in which the premises are true and checking what holds in them. Take the premises "All poets are readers" and "Some teachers are poets." Picture a few teachers, some of whom are poets, and every poet is also a reader. The conclusion "Some teachers are readers" can be read straight off the imagined situation.

The theory also predicts errors. When an argument is consistent with several different situations, people tend to build one plausible scenario and stop, instead of checking all the possibilities, so they accept conclusions that hold only in the first model they imagined. Errors become more common as the number of models needed goes up. Wrong models do wider damage too. Someone convinced that all economic problems come from one cause will force new evidence into that frame, because models guide perception as well as reflecting it. Good thinking therefore depends on revising models when their predictions keep failing, which is theory revision in science on a smaller scale.

## Prediction and the Bayesian Brain

Predictive-processing frameworks place mental modelling at the centre of perception. The brain is said to maintain hierarchical generative models, which describe how hidden causes produce observations, rather than simply mapping each input to a label. A generative model runs from cause to expected data, and that is exactly what allows inference in the other direction, from an observation back to its probable cause.

In this view the brain combines prior expectations with sensory evidence. Bayes' rule gives the formal statement, where $$H$$ is a hypothesis about the world and $$D$$ is the data:

$$
P(H\mid D)\propto P(D\mid H)P(H)
$$

This is a powerful formal analogy, but the brain need not manipulate the equation symbolically. Priors improve perception when the data are noisy, and strong priors can also bias interpretation, so perception is a constant balance between expectation and evidence. Visual illusions expose the assumptions behind it. The visual system makes good guesses based on normal environments, such as the assumption that light comes from above, and in unusual displays those guesses fail in revealing ways.

## Expertise, Learning and the Limits of Models

Experts have richer models. Where a novice sees isolated facts, an expert sees causal structure, dependencies and likely consequences. Learning, accordingly, is less about adding facts than restructuring models. A student can memorize equations and still misunderstand how the concepts relate; real understanding changes the internal map. Scientific models share the main features of mental models, since both simplify, select and predict, but scientific models are public and formalized, while mental models are mostly private and implicit.

A mental model can feel obvious without being true. As Alfred Korzybski put it in 1931, the map is not the territory. The same situation can also support several models. An organization can be seen as a hierarchy, a communication network or a system of incentives, and each view answers different questions. A good thinker asks which model is useful here, not which single model is reality.

## Simulation and Planning

Mental simulation lets us test actions without carrying them out, saving time, energy and risk. It draws on stored experience, recombining remembered elements into possible futures, so memory and imagination are closely linked. In 2007 Demis Hassabis, Eleanor Maguire and colleagues found that patients with hippocampal damage struggled not only to remember the past but also to imagine new scenes in rich detail. Memory, in this light, also serves to construct possible futures.

Planning uses a model to search through possible sequences of actions, so a plan is a route through imagined state space, which links cognition directly to AI planning. Reinforcement learning makes the same distinction formally. A model-based agent learns how the environment changes in response to actions and can evaluate outcomes before acting, much like deliberation. A model-free agent learns values or habits directly from experience without representing that structure. Nathaniel Daw, Yael Niv and Peter Dayan proposed in 2005 that the brain runs both systems and arbitrates between them. Habits are fast and cheap but rigid, while deliberation is flexible but slow and costly, and much of everyday cognition is a negotiation between the two.

Mental models are powerful because they leave out detail, and they are risky because the detail they leave out sometimes matters. We live partly inside models of the world that are never identical to the world itself. All of these models are built from the past, which leads to the next topic: how the mind preserves experience, why it keeps some things and loses others, and why memory is reconstructed rather than replayed.
