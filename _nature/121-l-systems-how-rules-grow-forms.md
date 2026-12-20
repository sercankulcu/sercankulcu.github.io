---
title: 'L-Systems: How Rules Grow Forms'
date: 2025-10-10
description: "Lindenmayer's rewriting rules turn a seed string into Fibonacci counts and turtle-drawn plants, treating growth as a procedure, not a blueprint."
permalink: /nature/121-l-systems-how-rules-grow-forms/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 121
tags:
   - generativity
   - recursion
   - development
   - grammar
   - fractals
---

A tree does not grow by drawing itself from the outside. It grows by applying local rules again and again: tips extend, buds form new branches, and the pattern spreads through development without any part of the plant holding a picture of the whole. This idea inspired a mathematical framework called an **L-system**, short for **Lindenmayer system**. L-systems show how simple rules for rewriting symbols can generate complex forms, and they connect recursion, formal languages, biology and computer graphics.

## Rewriting Symbols

The Hungarian biologist Aristid Lindenmayer introduced L-systems in 1968, while studying how simple multicellular organisms such as algae grow. His goal was biological rather than graphical: he wanted a precise way to describe development as a sequence of local changes, cell by cell. Only later did the framework become famous for drawing plants.

An L-system begins with symbols that need not mean anything spatial, for example:

$$
A,\ B,\ +,\ -
$$

They belong to a formal language, and the system evolves by rewriting them according to rules. It starts from an initial string called the **axiom**, which plays the role of a seed. Suppose the axiom is

$$
A
$$

and the production rules say how each symbol changes:

$$
A \rightarrow AB
$$

$$
B \rightarrow A
$$

In Lindenmayer's reading, $$A$$ might be a mature cell that divides into a mature cell and a young one, and $$B$$ a young cell that matures. Starting from $$A$$, the generations are:

Generation 0:

$$
A
$$

Generation 1:

$$
AB
$$

Generation 2:

$$
ABA
$$

Generation 3:

$$
ABAAB
$$

The string lengths are 1, 2, 3, 5, and the next generation, ABAABABA, has 8 symbols. These are the Fibonacci numbers, because each generation is the previous one followed by the one before that. A two-line rule already hides a famous sequence.

The defining feature of classical L-systems is **parallel rewriting**: every symbol is replaced at the same time in each generation. Ordinary formal grammars, like those used to describe the syntax of programming languages, usually apply one rule at a time. Parallelism is what makes L-systems natural models of growth, since all parts of an organism develop at once.

## From Strings to Plants

A string becomes a picture when its symbols are read as drawing instructions. The usual method is **turtle graphics**, borrowed from the Logo programming language: an imaginary turtle carries a pen across the page and obeys commands such as:

- $$F$$: move forward and draw,
- $$+$$: turn right,
- $$-$$: turn left.

To draw branches, two more symbols are needed:

- $$[ $$: save current position and direction,
- $$] $$: return to saved state.

The opening bracket lets the turtle go off and draw a side branch, and the closing bracket brings it back to where the branch started. With these symbols one string can describe a whole branching tree. Consider the rule:

$$
F \rightarrow F[+F]F[-F]F
$$

Start with:

$$
F
$$

After one rewriting, a single straight segment becomes a stem with one branch to the right and one to the left. Since each $$F$$ becomes five, the next generation has 25 segments, the one after that 125, and with every step the picture looks more like a plant, with branches carrying smaller branches. The final image is not stored anywhere. It grows from the rule, and the same rule acts on the results of its own earlier applications. This is recursion in a very visible form: a finite rule produces a form that can be extended indefinitely.

An L-system therefore describes how to generate a form rather than what the form looks like. The description is procedural; it encodes development. This is why L-systems are more than tools for decorative fractals. They are models of the processes that produce form, and the final shape is a record of its history, since the picture after ten generations depends on everything that happened in the nine before.

## Closer to Real Growth

Real plants do not grow with perfect repetition. Light, gravity, nutrients, hormones, damage and competition all change how they develop, so a deterministic L-system is an idealization. The framework has been extended in several directions to come closer to biology. In **stochastic L-systems**, a symbol can have several possible productions, for example:

$$
F \rightarrow F[+F]F
$$

or

$$
F \rightarrow F[-F]F
$$

chosen with certain probabilities. Each run then produces a different plant of the same species, which looks far more natural. In **context-sensitive L-systems**, the rewriting of a symbol depends on its neighbors, so the same unit can behave differently depending on its surroundings, much as a cell responds to signals from neighboring cells. This allows signals to travel along a stem, for instance to trigger flowering. In **parametric L-systems**, symbols carry numbers such as length, age or thickness, and the rules change these values, so that growth can be continuous and geometry realistic.

With these extensions, Przemysław Prusinkiewicz and Lindenmayer modelled stems, leaves, branching patterns and flowers in their book *The Algorithmic Beauty of Plants* (1990). Computer graphics adopted the method because a short grammar can produce convincing organic forms, and L-systems and their descendants are still used to generate plants in films and games.

## Development as Computation

An L-system can be read as a small computer. The input is an initial string, the program is a set of rewriting rules, and the output is a growing structure. This view challenges the popular picture of genes as a blueprint. A blueprint specifies the final geometry directly. Developmental rules do something different: they generate structure through growth and interaction, so biology works more like a program than like a drawing. Even that analogy has limits. DNA influences proteins, regulation and development, but it does not contain a geometric picture of the organism, and form emerges from networks of rules interacting with the cell and its environment.

L-systems also model only one family of developmental mechanisms, growth through repeated local rules. Others include chemical gradients, mechanical forces, cell migration and reaction–diffusion patterns, and no single formalism explains all of morphogenesis. What L-systems capture well is the link between grammar and form. The same idea, symbols transformed by rules, appears in linguistics, programming languages, mathematical logic and biological growth, and more general **picture grammars** describe images in the same way, through rules about how parts relate rather than lists of pixels.

The deepest lesson is the gap between rule and result. A rule can be tiny and its result enormous, so the length of a description and the complexity of what it produces are different things. Whether the rules are deterministic or random matters less than the fact that local rewriting can create global form. A short grammar can grow a forest. The next essay finds the same gap in pure arithmetic, in a single equation about complex numbers whose answer to one question, whether a sequence stays bounded, draws the Mandelbrot set.
