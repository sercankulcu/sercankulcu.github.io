---
title: 'Quotes From Famous Computer Scientists'
excerpt: "Quotes from Turing, Dijkstra, Knuth and Hopper, with what each means for starting under uncertainty, simplicity, measuring first and questioning habits."
date: 2021-02-13
permalink: /posts/2021/02/quotes-from-famous-computer-scientists/
tags:
  - career
  - computer-science
---

Computer science has produced many memorable sentences. The best of them are useful not because they settle arguments, but because they reframe questions in ways that make a problem easier to think about. Here are several I return to often, with what I actually think they mean.

## Alan Turing — on beginning before knowing everything

> "We can only see a short distance ahead, but we can see plenty there that needs to be done."

Turing wrote this in his 1950 paper "Computing Machinery and Intelligence," the paper that introduced what he called the imitation game and we now call the Turing Test. It is the very last sentence, at the end of a section on learning machines, where he admits that he does not know which approach to building a thinking machine will work. After pages of bold arguments, he closes with a statement of uncertainty. I like that ending more than the famous test.

What I take from it is an argument against paralysis. Computing has always involved working at the edge of what is understood. The field advances not because someone mapped the entire territory before moving but because individuals and teams solved the specific problem in front of them. The short distance you can see clearly is enough to begin, and beginning is what produces the longer view.

## Edsger Dijkstra — on the cost of complexity

> "Simplicity is prerequisite for reliability."

The line is usually traced to a short 1975 note, EWD 498, "How do we tell truths that might hurt?", a list of blunt statements about the state of programming. It is not in the typed text of the note; one transcription marks it as a handwritten addition. Dijkstra was willing to be severe, and many of his best statements were deliberately provocative. He argued, against the mainstream of his time, that most programmers accept far too much complexity without asking whether it is necessary.

His point was not aesthetic. Complexity in a program means more paths through which bugs can enter, more assumptions that can fail, more that the next reader must hold in mind simultaneously. Reliability is not achieved through testing alone; a program that is difficult to reason about will contain failures that testing cannot find. So simplicity has to come first, as a condition for trust, and cannot be added at the end.

This is harder to act on than to agree with. Simplicity usually requires more work than complexity, because you have to understand the problem well enough to find the simpler path.

## Donald Knuth — on optimization and its timing

> "Premature optimization is the root of all evil."

This is one of the most frequently cited and most frequently misapplied quotes in software development. Knuth wrote it in his 1974 paper "Structured Programming with go to Statements," and the full passage is more careful: "We should forget about small efficiencies, say about 97% of the time: premature optimization is the root of all evil. Yet we should not pass up our opportunities in that critical 3%."

The quote is not an argument against caring about performance. It is an argument against optimizing before you know where the problem is. A program slowed by a loop that iterates ten million times needs a different response than a program slowed by a database query that could be indexed. Optimizing the wrong place wastes effort and also makes the code more complicated for no gain.

The useful habit this suggests: measure before optimizing. Know which 3% matters.

## Grace Hopper — on the cost of unchanged assumptions

> The most dangerous phrase a DP manager can use is "We've always done it that way."

This is how Computerworld reported her words in January 1976; DP stands for data processing. The popular version, "The most dangerous phrase in the language is 'We've always done it this way,'" has not been traced to her in exactly that form, but she repeated the idea for years. Her career was built on questioning premises that others accepted. In the early 1950s she was told that computers could only do arithmetic and could not write programs. She built the A-0 system in 1952, one of the first compilers, and later argued that programs for business should be written in something close to English. That idea led to FLOW-MATIC and then influenced COBOL.

Hopper was not asking for change for its own sake. Her point was that the reason something is done a certain way is often historical rather than optimal, and the constraints that made the original decision correct may no longer exist.

In software specifically, assumptions about what is computationally possible, what users can handle, what kinds of interfaces are practical, and what problems are worth solving all have expiration dates. The dangerous phrase works as a warning sign: it appears when the current explanation of "why we do it this way" is "because that's how it's always been done."

## What these quotes share

None of them give instructions. They reorient attention.

Turing points it toward beginning despite uncertainty. Dijkstra points it toward the cost of complexity. Knuth points it toward measurement before action. Hopper points it toward the assumptions embedded in current practice.

A quote becomes decoration when it is cited to win an argument. Knuth's line is the clearest case: half of it is used to dismiss any concern about speed, while the other half, about the critical 3%, is forgotten. A quote becomes useful when it makes you look at your own work differently.

When I read old code of mine, these four sentences turn into questions. Did I start, or did I wait for a complete plan? Is this part more complicated than the problem? Did I measure before I made it faster? Am I keeping this design only because it was there first? I rarely get all four right.

**Sources:** [Computing Machinery and Intelligence (Alan Turing, Mind, October 1950)](https://cs.mcgill.ca/~dprecup/courses/AI/Materials/turing1950.pdf), [EWD 498, typescript (Edsger W. Dijkstra Archive, June 18, 1975)](https://www.cs.utexas.edu/~EWD/ewd04xx/EWD498.PDF), [EWD 498, copy with the handwritten line (University of Virginia)](https://www.cs.virginia.edu/~evans/cs655/readings/ewd498.html), [Structured Programming with go to Statements (Donald Knuth, Computing Surveys, December 1974)](https://www.gwern.net/doc/cs/algorithm/1974-knuth.pdf), [The Most Dangerous Phrase Is: "We've Always Done It That Way" (Quote Investigator)](https://quoteinvestigator.com/2014/11/27/always-done/)
