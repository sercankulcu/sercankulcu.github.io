---
title: 'When Mathematics Talks About Itself'
date: 2026-01-09
description: "Löb's theorem, the second incompleteness theorem, Turing's ordinal logics and the Lucas-Penrose debate show what arithmetic can say about its own proofs."
permalink: /nature/212-when-mathematics-talks-about-itself/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 212
tags:
   - self-reference
   - metamathematics
   - godel
   - provability
   - formal-systems
---

Mathematics normally talks about numbers, sets, functions and spaces. After Gödel numbering, it can also talk about formulas, proofs and provability. The formal system becomes one of its own subjects. The previous piece built the tools for this: the provability predicate $$Prov(y)\equiv \exists x\,Proof(x,y)$$, the diagonal lemma, and the Gödel sentence that says of itself "I am not provable", which a consistent system cannot prove. This piece takes those tools as given and asks a different question. Once arithmetic can talk about its own proofs, what exactly can it say about them, and what can it never say? I think the answers are more interesting than the famous slogan "true but unprovable".

## What arithmetic knows about its own proofs

Standing outside a formal system, we can say: "This sequence of formulas is a valid proof." That is a claim about the system, not in it. Gödel's coding gives the claim a twin inside arithmetic, but the twin is only useful if the system can reason with it. Can it? Partly. In 1939 David Hilbert and Paul Bernays isolated the properties of $$Prov$$ that the system itself can prove, and Martin Löb simplified them in 1955. For a theory $$T$$ such as Peano Arithmetic, writing $$\ulcorner P\urcorner$$ for the numeral of the code of $$P$$, they are:

1. If $$T$$ proves $$P$$, then $$T$$ proves $$Prov(\ulcorner P\urcorner)$$.
2. $$T$$ proves $$Prov(\ulcorner P\rightarrow Q\urcorner) \rightarrow (Prov(\ulcorner P\urcorner)\rightarrow Prov(\ulcorner Q\urcorner))$$.
3. $$T$$ proves $$Prov(\ulcorner P\urcorner)\rightarrow Prov(\ulcorner Prov(\ulcorner P\urcorner)\urcorner)$$.

In words: the system can recognise its own theorems as theorems, it knows that provability is closed under modus ponens, and it knows the first fact about itself. That is a lot of self-knowledge. What is missing is the step from "provable" back to "true".

The clearest case is consistency. "This system never proves $$0=1$$" can be written as an arithmetic sentence, usually called $$Con(T)$$, namely $$\neg Prov(\ulcorner 0=1\urcorner)$$. Gödel's second incompleteness theorem says that if $$T$$ is consistent, it does not prove $$Con(T)$$. A strong system can check any given proof, describe its own rules and prove a great deal about its own provability, yet it cannot certify, by its own means, that it never contradicts itself. This was the result that hurt David Hilbert's programme most, because the programme hoped to prove the consistency of mathematics using a small, safe part of mathematics.

## Henkin's question and Löb's answer

The Gödel sentence says "I am not provable". In 1952 Leon Henkin asked about its mirror image: what about a sentence that says "I am provable"? The diagonal lemma guarantees that such a sentence $$H$$ exists, with $$T$$ proving $$H\leftrightarrow Prov(\ulcorner H\urcorner)$$. It is not obvious whether $$H$$ is provable. Either answer seems consistent: if it is provable, it is true; if it is not, it is false, and nothing breaks.

Löb settled the question in 1955 with a theorem that goes further. **Löb's theorem** says that if $$T$$ proves $$Prov(\ulcorner P\urcorner)\rightarrow P$$, then $$T$$ already proves $$P$$. In other words, the system can affirm "if I prove $$P$$, then $$P$$" only for sentences it proves anyway. For Henkin's sentence, $$T$$ proves $$Prov(\ulcorner H\urcorner)\rightarrow H$$ by the equivalence above, so by Löb's theorem $$T$$ proves $$H$$. The sentence that claims its own provability is provable.

The second incompleteness theorem now falls out as a short worked example. Take $$P$$ to be $$0=1$$. The sentence $$Prov(\ulcorner 0=1\urcorner)\rightarrow 0=1$$ is logically equivalent to $$\neg Prov(\ulcorner 0=1\urcorner)$$, which is $$Con(T)$$. So if $$T$$ proved its own consistency, it would prove the hypothesis of Löb's theorem for $$0=1$$, and Löb's theorem would hand it a proof of $$0=1$$. A system that proves it is consistent is, for that very reason, inconsistent.

This is also why **reflection principles** are delicate. A reflection principle says, in effect, "whatever the system proves is true." From outside it seems reasonable if we trust the system, and we can add it as a new axiom. But Löb's theorem shows that no consistent system can prove it of itself for every sentence. Provability does not behave like ordinary necessity, where "if necessarily $$P$$, then $$P$$" is harmless.

Mathematicians later turned these laws into a field of their own. **Provability logic** treats "it is provable that $$P$$" as a modal operator and asks which of its laws hold in general. In 1976 Robert Solovay proved that a short modal system, now called GL after Gödel and Löb, captures exactly the laws of provability that Peano Arithmetic can prove about itself. The self-knowledge of arithmetic, in this respect, has been mapped completely.

## Chasing the horizon

An obvious repair for incompleteness is to add the missing sentence as a new axiom, either the Gödel sentence or $$Con(T)$$. The new system proves it, but the new system is still effectively axiomatized and strong enough, so it has its own unprovable consistency statement. We can repeat the process: System 0, then System 1 with $$Con$$ of System 0 added, then System 2, and on into the transfinite. Alan Turing studied such towers in his 1939 Princeton thesis on "ordinal logics". He found a striking result: every true statement of a simple form, "every number passes this mechanical test", is proved at some stage of such a tower. But there was a catch. To reach the right stage one must choose the right notation for it, and recognising the right notation is no easier than knowing the truth in the first place. The horizon moves as we approach it, or more precisely, finding the way to it needs exactly the insight the tower was meant to replace.

## Minds and machines

Does Gödel show that humans can always see truths that machines cannot? The philosopher J. R. Lucas argued this in his 1961 paper "Minds, Machines and Gödel", and Roger Penrose developed a similar argument in *The Emperor's New Mind* (1989) and *Shadows of the Mind* (1994). Their idea is that for any machine we can recognise its Gödel sentence as true, so the mind must be more than any machine.

Most logicians reject these arguments, and the material above shows why. To see that a system's Gödel sentence is true, we must know that the system is consistent, and the second theorem shows that this is exactly the kind of knowledge a system cannot generate from inside. Lucas and Penrose need us to have that knowledge about ourselves, and nothing guarantees it; people routinely make mistakes in mathematics. Gödel himself was more careful. In his Gibbs Lecture of 1951 he argued only for a disjunction: either the human mind surpasses every machine, or there are mathematical questions that no human mind can ever decide. He found both options philosophically significant and did not claim to know which holds. That seems to me the honest position. The theorem limits formal systems in principle; it does not rank humans above computers in practice.

## A strange loop

Earlier we asked whether a system can contain a model of itself. For arithmetic the answer is now precise. The system generates statements, numbers them, talks about those numbers, and can prove much about its own provability. Douglas Hofstadter called this kind of closed circuit a strange loop and put it at the centre of *Gödel, Escher, Bach* (1979). What Löb's theorem adds is the shape of the loop's limit: a system can describe its own proofs in detail, but it cannot vouch for them. The power that lets arithmetic describe itself is the same power that shows where its self-trust must stop. In the next piece we look at a related idea from perception: what stands out as the object of attention and what recedes into the background.
