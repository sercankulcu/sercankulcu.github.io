---
title: 'DNA Replication and the Central Dogma'
date: 2025-12-02
description: "Semiconservative replication, Okazaki fragments, proofreading, transcription and translation lead to what Crick's central dogma does and does not claim."
permalink: /nature/174-dna-replication-and-the-central-dogma/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 174
tags:
   - dna
   - genetics
   - biological-information
---

A genome can shape the next generation only if its sequence can be copied, and a gene can shape the life of a cell only if its information can be used. Molecular biology therefore turns on two broad processes: **replication**, which preserves the sequence, and **expression**, which puts it to work. In von Neumann's terms from earlier in this chapter, replication is the copier and expression is the constructor reading the description. This essay looks at how each works and at what Francis Crick's famous "central dogma" actually claims about the flow of information between them.

## Copying a double helix

DNA usually consists of two strands wound into a double helix, held together by base pairs: A with T and C with G. If one strand reads `A C G T`, the strand opposite it reads `T G C A`, base for base. Each strand therefore contains everything needed to rebuild its partner. When Watson and Crick published the structure in 1953, they noted drily that this pairing "immediately suggests a possible copying mechanism".

The mechanism they suggested was confirmed in 1958 by Matthew Meselson and Franklin Stahl. They grew bacteria in a medium containing heavy nitrogen, moved them to ordinary nitrogen, and separated the DNA by density. After one generation every DNA molecule had intermediate density, half heavy and half light; after two, half of the molecules were still intermediate and the other half were fully light. This is exactly what we should expect if the two strands separate and each serves as a template for a new partner. This is **semiconservative replication**: each daughter molecule contains one old strand and one new one.

The new strands are built by enzymes called DNA polymerases, which add nucleotides one at a time according to the pairing rules. This is not passive crystal growth but enzyme-driven construction. It is also directional. Each strand of DNA has a chemical direction, conventionally written from its 5′ end to its 3′ end, and the two strands of the helix run in opposite directions. Polymerases can only extend a chain at its 3′ end. As the helix is unzipped at a moving replication fork, one new strand, the **leading strand**, can be made continuously in the direction the fork moves. The other, the **lagging strand**, has to be made backwards in short pieces, each started anew as more template is exposed. These pieces are called **Okazaki fragments**, after Reiji and Tsuneko Okazaki, who described them in 1968. They are about 1,000–2,000 nucleotides long in bacteria and 100–200 in eukaryotes, and another enzyme, DNA ligase, later joins them. The awkward strategy is a direct result of chemistry: biology works within the constraints of its molecules.

## Accuracy and its limits

Copying billions of bases with almost no errors needs several layers of error control. The polymerase selects the correct nucleotide most of the time, but on its own it would make roughly one mistake in every 100,000 bases. Many polymerases can then proofread: they sense a mismatch just added, remove it and try again, which improves accuracy about a hundredfold. After replication, mismatch repair systems scan the new strand and correct most of the remaining errors. Other repair pathways deal with chemical damage and broken strands. Together these bring the overall error rate down to around one in a billion bases or better per replication. High fidelity is not the work of a single enzyme but of a whole system.

It is still not perfect, and it should not be. A few errors survive every round of replication, and these mutations are the raw material of evolution. Life needs two properties that pull against each other: reliable inheritance and the capacity to change. Too many errors destroy organisation within a few generations; too few leave a population unable to adapt. Living systems sit in a range between these extremes, and mutation rates themselves are shaped by selection.

## From DNA to RNA

Expression begins with **transcription**, in which RNA polymerase uses one strand of DNA as a template to make an RNA copy of a gene. The product may be messenger RNA, which carries a protein-coding message, or one of the RNAs that work directly, such as ribosomal RNA, transfer RNA and many regulatory RNAs. RNA is not just a messenger on the way to protein.

In eukaryotic cells the first transcript is then processed. It receives a protective cap at one end and a tail of A bases at the other, and it is spliced. Many genes are split into **exons**, which are kept, and **introns**, which are cut out, so the genomic sequence is not read as one continuous block. Through **alternative splicing**, different combinations of exons can be joined, and one gene can give rise to several distinct proteins. The final RNA can differ considerably from the first transcript.

## From RNA to protein

In **translation**, ribosomes read messenger RNA three bases at a time. As described in [the previous essay](/nature/173-dna-as-information/), there are $$4^3 = 64$$ possible codons, which specify the 20 amino acids and the stop signals, and transfer RNAs bring the amino acid that matches each codon. Translation usually starts at a start codon, most often AUG, and runs until a stop codon. The start codon fixes the **reading frame**. The same stretch of RNA read from a position one base later would be divided into entirely different codons and give an entirely different protein, so even at the molecular scale the meaning of a sequence depends on how it is read.

The chain of amino acids that leaves the ribosome is not yet a working protein. It must fold into a specific three-dimensional shape, which its sequence constrains but which also depends on its surroundings and often on helper proteins called chaperones. Many proteins are then cut, tagged with phosphate or sugar groups, or sent to particular places in the cell. Gene expression continues well beyond translation, and at every stage, from how tightly DNA is packed in chromatin to how quickly a protein is destroyed, the cell regulates what is made. The genome is not simply read; it is selectively interpreted.

## What the central dogma says

Crick introduced the term "central dogma" in a 1957 lecture, published the next year as "On Protein Synthesis", and restated it in a short *Nature* paper in 1970. It is often reduced to the slogan "information flows from DNA to RNA to protein, and never back". That is not what Crick claimed. His central dogma was a statement about the transfer of **sequence** information between the three kinds of molecule. It said that once sequence information has passed into protein, it cannot get out again: there is no transfer from protein to protein, from protein to RNA, or from protein to DNA.

Other transfers were allowed from the start, and some turned out to be real. In 1970 Howard Temin and David Baltimore independently discovered **reverse transcriptase**, an enzyme that retroviruses such as HIV use to copy their RNA genome into DNA. *Nature* itself reported the news under the headline "Central dogma reversed", and Crick replied with his 1970 paper. Many RNA viruses, including the influenza and coronaviruses, copy RNA directly from RNA. Neither case breaks Crick's rule, because neither involves reading a protein sequence back into nucleic acid. What does not exist, as far as anyone knows, is a reverse translation in which a protein's amino-acid sequence serves as a template to build the matching DNA.

This must be kept apart from a different kind of influence. Proteins act on genes all the time. A transcription factor binds to DNA and switches a gene on or off; proteins copy, repair and package DNA. So causal influence flows from protein back to DNA constantly. What does not flow back is templated sequence. The distinction is crucial, and confusing the two is a common mistake.

## A loop of mutual dependence

Proteins made from genes regulate other genes, whose proteins regulate yet more, forming gene regulatory networks full of feedback loops. The cell is causally circular even though templated sequence flow follows Crick's restrictions. DNA helps build the machinery, and the machinery copies and reads DNA. This is the architecture that the earlier essays of this chapter approached from logic and computing: a description and an interpreter that produce each other and so maintain the conditions of their own continuation.

Each step of the flow also changes the medium. DNA to RNA to protein is not like saving a file in another format. Information moves from a stable double-stranded archive to a short-lived single-stranded copy and then into a folded chain whose job depends on its shape. Replication explains how the biological description persists, and expression explains how it takes part in building a cell. But the genome is inherited, while the organism is constructed, and those are distinct levels. That is why the same genotype can produce different results in different environments.
