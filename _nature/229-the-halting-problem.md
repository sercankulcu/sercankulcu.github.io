---
title: 'The Halting Problem'
date: 2026-01-26
description: "The diagonal proof that no program decides halting, built on Turing's idea, is worked through and linked to static analysis and Goldbach's conjecture."
permalink: /nature/229-the-halting-problem/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 229
tags:
   - turing
   - undecidability
   - self-reference
   - computability
---

One of the most important questions in computer science sounds almost trivial: given a program and its input, will the program eventually stop? For many particular programs we can answer easily. But Alan Turing showed in 1936 that no single algorithm can answer correctly for every possible program and input. Turing's own paper phrased the result in terms of machines that keep printing digits forever; the name **halting problem** and its modern form came later, in the 1950s, through writers such as Martin Davis. The central idea is Turing's; the short proof below is the form that later textbooks gave it.

## The Question

Imagine a procedure

$$
HALTS(P,x)
$$

that receives a program $$P$$ and an input $$x$$. It returns YES if $$P$$ eventually halts on $$x$$ and NO if $$P$$ runs forever on $$x$$. Crucially, it must always halt itself and always give the right answer. Can such a universal procedure exist?

Particular cases are easy. This program obviously halts:

```text
print("hello")
```

and this one obviously does not:

```text
while true:
    do nothing
```

The difficulty is never a single example. The question is whether one algorithm can decide **all** programs.

What makes the question bite is that programs are themselves data. Any program can be written as a finite string of symbols, so a program can receive another program as input, including its own description. Compilers, interpreters and virus scanners do this every day. Universal computation turns code into data, and that is exactly what the proof exploits.

## The Proof

Suppose, for contradiction, that the perfect procedure exists, so that for any program and input it tells us whether

$$
P(x)
$$

halts. Using it, we build a new program, which we call

$$
D
$$

for "diagonal". $$D$$ takes a program $$P$$ as input and asks

$$
HALTS(P,P)
$$

In other words: does $$P$$ halt when it is run on its own description? Then $$D$$ does the opposite:

```text
D(P):
    if HALTS(P, P) == YES:
        loop forever
    else:
        halt
```

So if $$P$$ halts on itself, $$D$$ loops, and if $$P$$ does not halt on itself, $$D$$ halts. Nothing here is mysterious; $$D$$ is a short program that calls the assumed procedure once.

Now run $$D$$ on its own description and ask what happens with

$$
D(D)
$$

There are only two possibilities. Suppose first that

$$
HALTS(D,D)=YES
$$

Then, by its definition, $$D$$ loops forever, so $$D$$ does not halt on itself and HALTS was wrong. Suppose instead that

$$
HALTS(D,D)=NO
$$

Then $$D$$ halts, so again HALTS was wrong. Both possible answers make the supposed decider fail, so the assumption was false. No universal HALTS procedure exists, and the halting problem is undecidable.

The construction is an instance of **diagonalization**, the same strategy Georg Cantor used in 1891 to show that the real numbers cannot be listed. One builds an object that differs from every candidate on a list at one carefully chosen place, here the place where a program is run on itself. The proof resembles the Liar paradox ("this sentence is false") and Gödel's self-referring sentences, but it is not a paradox. It is an ordinary proof by contradiction that a certain algorithm cannot exist.

## Why Waiting Does Not Help

The natural objection is to just run $$P$$ on $$x$$ and see. If $$P$$ halts, this works. But if it is still running after a second, a year or a billion years, we still cannot conclude that it will never stop. Simulation can confirm halting, but it cannot confirm non-halting. A timeout is useful engineering, but it only tells us "not finished within this limit", never "will never finish".

This asymmetry has a precise form. The set

$$
K=\{\langle P,x\rangle : P\text{ halts on }x\}
$$

is recursively enumerable: simulate $$P$$ on $$x$$ and accept if it halts. Its complement, the set of non-halting pairs, is not. If both were recognizable, we could run the two recognizers side by side, a step of one and then a step of the other, and one of them would eventually answer, which would give us a decider and contradict Turing's theorem.

The theorem also does not say that we can never prove a particular program runs forever. We often can, and an obvious infinite loop is the simplest example. What fails is a universal method that covers every program.

## Consequences in Practice

Much of practical software engineering lives in the shadow of this result. Static analyzers ask questions closely tied to halting: Is this code reachable? Will this loop terminate? Can this function return? Is this line dead code? In general each of these can encode the halting problem, so perfect answers for arbitrary programs are impossible. The same goes for malware detection. By Rice's theorem, every nontrivial question about what a program does is undecidable, so no scanner can decide for arbitrary code whether it will ever do something malicious. Program equivalence, the question whether two programs always produce the same output, is undecidable for the same reason.

Tools respond by choosing which error to accept. A sound safety analyzer reports "possible bug" whenever it cannot rule one out, which means some false alarms. Other tools miss some real problems in exchange for fewer warnings. Another response is to restrict the programs themselves. For limited classes of programs, termination can be proved using ranking functions, structural recursion or well-founded orders. Proof assistants such as Agda and Rocq (formerly Coq) demand a termination argument for every recursive definition, typically showing that each call decreases some measure. Some languages go further and are *total*: every program in them terminates. They give up full Turing completeness, and in return many properties become easy to reason about. This is a concrete trade-off between expressiveness and control.

None of this means that a hung program is an undecidable mystery. Most real bugs can be found and fixed. The theorem concerns the absence of one perfect algorithm for all programs, not the hopelessness of debugging a particular one.

## Halting and Mathematics

Halting questions can also hide deep mathematics. Consider a program that checks every even number from 4 upward and halts when it finds one that is not the sum of two primes. If Goldbach's conjecture, stated in 1742, is true, the program never halts; if it is false, the program eventually stops. A perfect halting decider would therefore settle Goldbach's conjecture, and with similar programs many other open problems. The same link produces the **Busy Beaver** function: [knowing the longest running time](/nature/230-uncomputable-functions/) of all halting machines of a given size would let us decide halting for those machines, so that function cannot be computable either.

A last objection concerns real hardware. A physical computer has finite memory, so it has finitely many states and must eventually either halt or repeat a state. For one fixed finite machine, halting is therefore decidable in principle, although the number of states is astronomically large. Turing's theorem is about something else: one general algorithm that handles an unbounded class of programs and inputs. That idealization is what theoretical computer science studies, because it captures what it means for a method to scale.

The lasting lesson is that computation cannot fully predict computation. A universal machine can simulate any program, but it cannot always decide whether that simulation will end. The halting problem is one undecidable question; the next step is to look at functions whose values no algorithm can compute at all, and to see how we can prove they exist.
