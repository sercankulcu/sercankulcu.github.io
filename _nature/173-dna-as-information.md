---
title: 'DNA as Information'
date: 2025-12-01
description: "DNA's sequence, its two bits per base, degenerate codons and the junk DNA debate show where calling DNA information fits and where the metaphor misleads."
permalink: /nature/173-dna-as-information/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 173
tags:
   - dna
   - information
   - genetics
   - representation
---

DNA is often called an information molecule, and the phrase is now so familiar that it sounds obvious. But what exactly is informational about it? A DNA molecule is a physical polymer with mass, electric charge, a shape and chemical bonds. At the same time, the order of its bases matters in a way that invites description in terms of messages, codes and instructions. The previous essays built toy systems in which strings both describe and act. This essay asks how well that picture fits the real thing, and the honest answer is that it fits in some respects and misleads in others. The challenge is to keep both the molecular and the informational level in view at once.

## Sequence, memory and bits

DNA is built from four nucleotide bases, adenine, cytosine, guanine and thymine, which we abbreviate as $$A,\ C,\ G,\ T$$. The letters are our representation; the molecule itself is a chain of sugars and phosphates with bases attached. Still, the order of the bases is what matters biologically. Two DNA molecules with the same general chemistry can differ in sequence, and that difference can change a protein, the regulation of a gene, the course of development and, in the end, the organism. What is informational about DNA is structured variation that makes a difference.

Because replication copies the sequence from cell to cell and from parent to offspring, DNA also works as a physical memory. Heritable differences persist across generations, and the genome accumulates traces of its own history. Information theory, founded by Claude Shannon in 1948, gives a way to measure the capacity of such a memory. If each of the four bases were equally likely and independent, each position could carry

$$
\log_2 4 = 2
$$

bits. The human genome has about 3.1 billion base pairs, so its raw capacity on this idealised measure is roughly 6 billion bits, or a little under 800 megabytes. Real genomes are not random: they have biased base compositions, long repeats and correlations between positions, so the actual measure depends on the statistical model used.

The more important point is that Shannon information is not biological function. A random DNA sequence has close to the maximum entropy of 2 bits per base and usually has no function in the cell. A short sequence that binds a crucial regulatory protein may carry little Shannon information and matter enormously. Quantity of information is not meaning, a point made earlier in this series about information in general, and biological significance always depends on context.

## Genes, codons and the code

The strongest reason for informational language is the **genetic code**. In protein-coding regions, the sequence is read in triplets called **codons**. There are $$4^3 = 64$$ possible codons; 61 of them specify one of the 20 standard amino acids and three are stop signals. The mapping is not a table sitting in a textbook. It is carried out by molecular machinery: transfer RNAs that carry an amino acid at one end and recognise a codon at the other, and enzymes called aminoacyl-tRNA synthetases that load each tRNA with the right amino acid. The "meaning" of a codon exists because this machinery exists.

The code is **degenerate**: several codons can specify the same amino acid. Leucine, for example, has six codons. This redundancy means that some mutations, especially in the third position of a codon, do not change the protein at all. The code is also highly conserved across life, but not absolutely universal. In the mitochondria of vertebrates, for instance, the codon UGA codes for tryptophan instead of acting as a stop signal, and other organisms have their own small variations. The mapping was stabilised by history rather than forced uniquely by chemistry, which is why biologists sometimes describe it as a "frozen accident" with some chemical bias behind it.

What counts as a **gene** has also become more complicated. The old idea of one gene, one protein has given way to a messier picture. One stretch of DNA can produce several RNA products, and through alternative splicing one gene can give rise to several different protein forms. Genes can overlap, and their boundaries can depend on which cell type is reading them.

## The rest of the genome

In humans only about 1–2 percent of the genome codes for protein, spread over roughly 20,000 protein-coding genes. The rest is not empty. It contains regulatory elements such as promoters and enhancers, which control when, where and how strongly genes are switched on; structural regions such as centromeres and telomeres; and genes for RNAs that are never translated, including the RNAs inside ribosomes. A large share, perhaps a quarter or more, consists of introns, the stretches inside genes that are cut out of the RNA before translation. Promoters and enhancers carry information about control rather than about protein sequence. Much of the remainder consists of repeated sequences and remnants of ancient viruses and mobile elements, some with known functions and much with none known.

The term "junk DNA" has caused long arguments. In 2012 the ENCODE project reported "biochemical functions" for about 80 percent of the human genome, a claim that many evolutionary biologists criticised for counting any biochemical activity as function. The reasonable conclusion is neither that all non-coding DNA is junk nor that all DNA is functional. The evidence differs from region to region and depends on how "function" is defined.

## Why the program metaphor misleads

The same genome sits in nearly every cell of a body. A neuron and a liver cell carry essentially the same DNA, yet they express very different sets of genes. The sequence is read through the state of the cell, so the same text produces different results in different contexts.

This is why the common metaphors for DNA all fail somewhere. The computer-program metaphor suggests that every detail of the organism is spelled out as explicit instructions, but development also depends on chemical gradients, interactions between cells, physical forces and the environment. The blueprint metaphor suggests a direct map from drawing to structure, but DNA works indirectly: it influences molecules that influence processes that generate structure. A recipe is a better image, because a recipe describes processes rather than final geometry, but even a recipe assumes a cook. A cell inherits its polymerases, ribosomes, membranes and energy systems from its mother cell before it reads a single gene. Naked DNA in a test tube does not become anything. As in von Neumann's automaton, the description is useless without the constructor that reads it.

## Symbols, causes and meaning

Are the bases symbols? In one sense yes, because they take part in a code-like system where a sequence stands for something else. In another sense they are simply molecules taking part in chemistry. The symbolic description is useful at one level; the molecular description is necessary at another. DNA does not merely represent. Its sequence directly affects which proteins bind to it, how it is transcribed and how it is replicated. Biological information is embodied in physical interaction.

So does a gene "refer" to a protein the way a word refers to an object? Not in the human, linguistic sense. The relation runs through biochemical machinery and is causal and functional. One philosophical approach, teleosemantics, developed especially by Ruth Millikan from the 1980s, proposes that biological "meaning" comes from evolutionary function: a sequence means something because natural selection preserved it for a role. This explains why a signal can be correct or faulty in a functional sense, but the theory remains contested.

## A document written by evolution

A mutation changes the sequence, but its effect depends entirely on where it falls. A single base change may do nothing, alter one amino acid, destroy a protein or shift the regulation of a gene. Sickle-cell disease, for example, comes from a single base change in the beta-globin gene that replaces one amino acid. Counting bits cannot tell us which changes matter. Recombination adds another source of novelty by reshuffling existing variants into new combinations.

Genomes are not cleanly engineered archives. They are historical documents full of remnants: duplicated genes, inserted viral sequences, and the marks of past selection. Evolution writes by modifying what is already there. Gene duplication is a good example. When a gene is copied, one copy can keep the original job while the other is free to change. The globin family, which includes myoglobin and the several chains of haemoglobin, arose in this way from a common ancestral gene. The copy itself adds almost no information; the new information comes afterwards, as the two copies drift apart.

Inheritance is also not limited to sequence. Cells pass on chromatin states that mark which genes are active, the organisation of their cytoplasm and whole organelles such as mitochondria. DNA is central to heredity, but it is not alone. Calling it information is justified because its sequence differences are stored, copied, interpreted and have consequences, but its informational role exists only through a physical system that reads it. A strand of DNA with nothing to read it is a long molecule and little more.
