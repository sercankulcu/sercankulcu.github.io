---
title: 'How Can We Know a Program Is Correct?'
date: 2026-02-07
description: "Correctness depends on a specification; tests find bugs but cannot show their absence, while Hoare logic and proof assistants prove claims under assumptions."
permalink: /nature/241-how-can-we-know-a-program-is-correct/
chapter: 13
chapter_title: 'Computation and Computer Science'
order: 241
tags:
   - computer-science
   - verification
   - scientific-method
   - logic
   - formal-systems
---

A program runs, produces output and passes its tests. Is it correct? The question is deeper than it first appears, because successful execution only tells us that nothing visibly went wrong on the inputs we happened to try. To call a program correct we need something more basic: a statement of what the program is supposed to do.

## Correct Relative to What?

A program cannot be correct in the abstract. It is correct relative to a **specification**. Suppose a sorting function receives a list $$[a_1,a_2,\ldots,a_n]$$. A reasonable specification requires two things: the output contains exactly the same elements as the input, and the output is in nondecreasing order. Only once both conditions are written down can we ask whether a particular implementation meets them. A function that always returns `42` is perfectly predictable, but it is not a correct sorting algorithm. Correctness is a relation between an implementation and an intended behavior, never a property of code on its own.

The same idea applies to any function. If we want a program to compute the factorial,

$$
f(n)=n!
$$

then functional correctness means

$$
program(n)=n!
$$

for every valid $$n$$. Here a further distinction matters. A program is **partially correct** if, whenever it terminates, its result satisfies the specification. This says nothing about whether it terminates at all; an infinite loop is partially correct in a vacuous sense, since it never returns a wrong answer. **Total correctness** adds termination: the program must eventually finish and must produce the right result. Total correctness is usually what people mean when they say a program "works".

## What Testing Can and Cannot Show

The most common way to gain confidence is testing: run the program on selected inputs and compare the actual output with the expected output. Testing is essential, but it has a built-in limit. In his 1970 *Notes on Structured Programming*, Edsger Dijkstra put it this way: testing can show the presence of bugs, but never their absence. The reason is that a program may have infinitely many possible inputs or states, and a finite test suite samples only some of them.

For small finite domains, exhaustive testing is possible. A Boolean function with three inputs has only

$$
2^3=8
$$

cases, and we can simply check all eight. Real systems are different. A system with 100 Boolean state variables has

$$
2^{100}
$$

possible configurations, which is more than $$10^{30}$$. No machine will ever visit them all. This combinatorial explosion is what limits brute-force confidence.

Testers respond by choosing inputs cleverly. Boundary cases such as empty input, minimum and maximum values, duplicates and malformed data often expose hidden assumptions. **Property-based testing**, made popular by the QuickCheck library for Haskell, goes a step further: instead of listing expected outputs by hand, we state general properties (for sorting, that the result is ordered and is a permutation of the input) and let the framework generate many examples. Random testing and **fuzzing**, which feeds a program unusual, malformed or adversarial inputs, have become especially effective in security work, where they find crashes that human-written tests overlook. All of these methods improve coverage. None of them proves universality, because a high probability of detecting bugs is still not a proof that none remain.

**Static analysis** takes a different route: it examines code without executing it, inferring properties such as whether variables are initialized, whether a null reference is possible, or whether some code is unreachable. A *sound* analyzer guarantees that if it says an error cannot occur, then it really cannot occur within its model; to keep that guarantee, it must sometimes raise false alarms. Rice's theorem tells us that every non-trivial semantic property of programs is undecidable, so no analyzer can be both perfectly precise and applicable to arbitrary programs. Here undecidability stops being a theorem in a textbook and becomes an everyday engineering fact.

## Reasoning About Programs Logically

The alternative to sampling behavior is reasoning about it. The simplest tool is the **assertion**, a condition expected to hold at a certain point:

```text
assert balance >= 0
```

An assertion turns a hidden assumption into an executable check. Two kinds of assertion are especially important. A **precondition** states what must be true before a function runs; for division, $$b\neq0$$ may be required, and correctness then depends on callers respecting it. A **postcondition** states what must be true afterward. For $$max(a,b)$$ we might require

$$
result\geq a
$$

and

$$
result\geq b
$$

and

$$
result=a \lor result=b
$$

The last condition is easy to forget, and without it a function returning $$a+b+1$$ for positive inputs would pass the first two.

In his 1969 paper "An Axiomatic Basis for Computer Programming", Tony Hoare combined these ideas into a notation now called the Hoare triple:

$$
\{P\}\ C\ \{Q\}
$$

Here $$P$$ is the precondition, $$C$$ is the program and $$Q$$ is the postcondition. The triple means that if $$P$$ holds before $$C$$ runs and $$C$$ terminates, then $$Q$$ holds afterward. For a single assignment we can write

$$
\{x=4\}\ x:=x+1\ \{x=5\}
$$

Hoare logic supplies rules for assignments, sequences, conditionals and loops, so that a whole program can be treated as a mathematical object and its correctness as a theorem.

Loops are the hard part, because they may run any number of times. The key idea is the **loop invariant**, a property that is true before the loop starts and remains true after every iteration. In a summation loop, the invariant might say that after $$k$$ iterations

$$
sum=a_1+\cdots+a_k
$$

If each iteration preserves this, then when $$k$$ reaches $$n$$ we know

$$
sum=a_1+\cdots+a_n
$$

The invariant compresses reasoning about arbitrarily many iterations into a single inductive step. It does not, however, show that the loop ends. For that we use a **variant** or ranking function: a quantity that decreases on every iteration and cannot decrease forever, typically a natural number, since the natural numbers have no infinite descending chain. Functional programs often get termination for free through structural recursion: a function on trees calls itself only on subtrees, and the shrinking structure is itself the measure.

## From Proofs on Paper to Machine-Checked Proofs

**Formal verification** pushes this approach to its conclusion. Instead of testing examples, we prove that for every allowed input the specification holds. Proof assistants such as Coq, Lean and Isabelle make these proofs machine-checked: a human constructs or guides the proof, and a small trusted kernel checks every step. The most famous result is CompCert, a C compiler developed by Xavier Leroy and colleagues and verified in Coq, whose proof shows that the compiled code behaves as the source program's semantics say it should. A verified compiler removes one large component from the "trusted computing base", although hardware and the specifications themselves still have to be trusted.

For systems that react to their environment over time, **model checking** offers an automatic alternative. It explores a state-transition model of the system and checks properties written in temporal logic, such as "every request is eventually answered" or "two processes are never in the critical section at the same time". These examples illustrate the two basic kinds of property. A **safety** property says that something bad never happens, for example that two trains never occupy the same track section; a violation can be shown by a finite run that ends in the bad state. A **liveness** property says that something good eventually happens, for example that every accepted request eventually receives a response; this is different from the mere absence of errors, since a system that does nothing at all is perfectly safe. For finite-state systems, model checking can be exhaustive. Large systems are often handled by **refinement**: start with an abstract specification, add implementation detail step by step, and prove at each step that behavior is preserved.

Not all verification is heavy. Type systems are lightweight formal verification that programmers use every day. A compiler that checks types proves, for every run, that an operation receives an integer, that a reference cannot be null, or (in a language like Rust) that a value has the required ownership, and whole categories of mistakes disappear. Dependent types go further, letting types mention values, so that a vector type can carry its length. At this point programs and proofs begin to merge, which is exactly what the Curry–Howard correspondence describes: propositions correspond to types and proofs correspond to programs, so a program of a given type, provided it always terminates, is evidence for the matching proposition.

## The Limits of Any Proof

A proof is only as good as what it proves. A program can be verified against the wrong specification, and then formal methods guarantee the wrong thing perfectly. Suppose an autonomous vehicle is specified to "minimize travel time". An implementation may satisfy this exactly while ignoring safety, comfort and the law, because the specification never mentioned them. Security adds adversaries: a program can be functionally correct and still leak secrets through timing side channels or allow injection or privilege escalation, and such properties need an explicit threat model before they can even be stated. Other kinds of program need other notions of correctness. A randomized algorithm may be specified probabilistically,

$$
Pr[\text{correct output}] \geq 1-\epsilon
$$

and its verification must reason about distributions. A numerical program works in floating-point arithmetic, where an algorithm that is correct over the real numbers can behave differently in finite precision, so correctness has to be stated as an error bound.

Concurrency and distribution make everything harder. The possible interleavings of concurrent threads grow combinatorially, and a race condition, where the result depends on the uncontrolled order of events, may appear only under rare timing and slip past ordinary deterministic tests. Distributed systems add delay, message loss and partial failure, and no component ever sees the whole system at once. A distributed protocol is therefore correct only under stated assumptions, for example that at most $$f$$ nodes fail and that messages are eventually delivered. Change the fault model and the proof may no longer apply.

So a correctness proof establishes something precise: given these assumptions, this implementation satisfies this specification. That is enormously valuable, but it is not certainty about the physical world. Software proofs assume the hardware follows its model, and cosmic-ray bit flips, manufacturing faults or malicious chips can violate that model. Source-level proofs assume the compiler preserves meaning, and compilers have bugs too. Verified toolchains narrow the circle of trust; they do not remove it.

This is why testing, proof and human review belong together. Testing is good at discovering unexpected behavior and checking assumptions about real environments. Proof is good at universal claims inside a model. Code review catches what neither can reach: misunderstood requirements, poor architecture, code that nobody will be able to maintain. Formal methods answer precise questions, but people still decide which questions matter. "It seems to work" is never the full story of correctness. The full story is a relationship among a specification, an implementation, a set of assumptions and the evidence that connects them, and our confidence can only ever be as good as the weakest of the four.
