---
title: 'Recursion in Mathematics and Computing'
date: 2025-10-16
description: "Following recursion into the machine, the text covers call stacks, tail calls, divide and conquer, memoization, structural induction and the Ackermann function."
permalink: /nature/127-recursion-in-mathematics-and-computing/
chapter: 7
chapter_title: 'Chaos, Fractals, and Recursion'
order: 127
tags:
   - recursion
   - mathematics
   - computer-science
   - algorithms
   - data-structures
---

[An earlier essay defined recursion](/nature/125-what-is-recursion/): a base case, a recursive case, and a chain of smaller instances that must reach the bottom. On paper that is the whole story. The interesting questions start when a recursive definition has to be executed by a machine, paid for in time and memory, and trusted to finish. This essay follows recursion from the mathematical definition into the computer and back into logic, where it turns out that recursion itself comes in different strengths.

## What the Machine Actually Does

The factorial definition $$n!=n\cdot(n-1)!$$ with $$0!=1$$ translates almost word for word into code:

```text
factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

Nothing mysterious happens when this runs. Each call needs its own copy of the argument, its local variables, and a note of where to return when it is done. The machine keeps these records, called stack frames, on a **call stack**. Computing $$4!$$ conceptually builds up a chain of unfinished work,

$$
4\times3!\ \rightarrow\ 4\times3\times2!\ \rightarrow\ 4\times3\times2\times1!\ \rightarrow\ 4\times3\times2\times1\times0!,
$$

with one frame waiting at each step. When the base case returns 1, the frames are removed in reverse order and the multiplications are finally carried out. Nested definition becomes nested execution. It also explains the familiar crash: if the base case is missing or never reached, frames pile up until the memory reserved for the stack runs out, and the program fails with a stack overflow.

Some languages can avoid the pile-up in one special situation. A call is **tail recursive** when it is the very last thing a function does, so nothing is left waiting for its result. The factorial above is not tail recursive, because the multiplication happens after the call returns, but it can be rewritten to carry a running product as an extra argument. The standard for the Scheme language requires such tail calls to reuse the current frame, which makes the recursion behave exactly like a loop. In general, every recursive algorithm can be rewritten with loops and an explicit stack. Recursion is rarely necessary; its value is that it makes nested structure visible in the code.

## Recursive Data, Recursive Algorithms

The deepest reason recursion is everywhere in computing is that so much data is recursive. A binary tree is either empty or a node with a left subtree and a right subtree, and the subtrees are trees. An algorithm that visits every node in preorder simply says: visit this node, then traverse the left subtree, then traverse the right subtree. The algorithm follows the definition of the data. Recursive structures invite recursive algorithms.

Practical examples are easy to find. A file system is a tree: folders contain files and other folders, which contain more folders, so a search through a folder is naturally written as "search this folder's files, then search each subfolder the same way." An arithmetic expression such as

$$
(2+3)\times(4-1)
$$

is stored by compilers as a tree with the operator $$\times$$ at the root, the two bracketed parts as subtrees and the numbers as leaves. To evaluate it, evaluate the subtrees and then apply the operator. Parsers build such trees by **recursive descent**: the grammar says that an expression contains terms, terms contain factors, and a factor may be a bracketed expression again, so the parser is a set of functions that call each other in the same pattern.

Recursion is also a way to generate rather than store. A short recursive function can produce every permutation of a list, every subset of a set, or every point of a fractal, constructing them on demand instead of keeping them all in memory.

Graphs are where the method needs care. Unlike trees, graphs can contain cycles, and a naive recursive traversal can go round a cycle forever. Graph algorithms therefore keep a set of visited nodes and refuse to enter one twice. Recursion alone does not guarantee termination; the shape of the problem does.

## The Cost of Recursion

Many of the fastest algorithms are recursive in spirit. **Divide and conquer** breaks a problem into smaller problems of the same type, solves them, and combines the results. Merge sort, described by John von Neumann in 1945, splits a list into two halves, sorts each half recursively, and merges the two sorted halves; a list of one element is the base case. Binary search halves the search interval at every step, so even a list of a million items needs only about twenty steps.

The cost of such algorithms is analysed with **recurrence relations**, which are themselves recursive definitions. For merge sort, sorting $$n$$ items means sorting two halves and then doing a linear amount of merging work:

$$
T(n)=2T(n/2)+O(n).
$$

Solving this recurrence gives

$$
T(n)=O(n\log n),
$$

because the halving creates about $$\log n$$ levels and each level does $$O(n)$$ work in total. The recursive structure of the algorithm becomes an equation about its cost.

Recursion can also hide disaster. The Fibonacci definition $$F_n=F_{n-1}+F_{n-2}$$ is elegant, but a program that follows it literally recomputes the same values again and again: each call makes two more calls, and the tree of calls grows exponentially. Computing $$F_{40}$$ this way takes over 330 million calls. The fix is **memoization**: store each result the first time it is computed and look it up afterwards. With that one change, each $$F_k$$ is computed once and the cost becomes linear. This is the core of dynamic programming, and it shows that a good mathematical definition is not automatically a good algorithm.

## Proof, Termination and the Strength of Recursion

Mathematics pairs recursion with **induction**. Recursion builds an infinite family of objects; induction proves something about all of them, by proving it for the base case and showing that each case carries over to the next. For trees, formulas and other recursively built objects, the same idea is called **structural induction**: prove the property for the basic objects, then prove that every construction rule preserves it. The shape of the proof follows the shape of the definition, which is why correctness proofs of recursive programs are often easier than those of loops.

Logic also asks how much recursion can do. In the early 1930s Kurt Gödel and others studied a class of functions built from very simple ones, such as zero and successor, using composition and a restricted form of recursion in which the number of steps is fixed before the computation starts. Rózsa Péter named them the **primitive recursive functions**. Addition, multiplication, exponentiation and almost every function used in ordinary mathematics belong to this class, and every one of them is guaranteed to terminate.

But not every computable function is primitive recursive. In 1928 Wilhelm Ackermann gave a function that is clearly computable yet grows faster than any primitive recursive function can. In the common two-argument form,

$$
A(0,n)=n+1,\qquad A(m,0)=A(m-1,1),\qquad A(m,n)=A(m-1,A(m,n-1)).
$$

Here $$m$$ and $$n$$ are greater than 0 wherever they appear on the left of the last two rules. The values explode almost immediately: $$A(4,2)$$ equals $$2^{65536}-3$$, a number with 19,729 decimal digits. The Ackermann function proves that recursion has a hierarchy. Allowing more general recursion lets us express every computable function, but it brings back the risk that a computation never ends, a problem that leads directly to the limits of computability later in this series.

Modern proof assistants such as Coq, Agda and Lean sit right on this line. To keep their logic consistent, they accept a recursive definition only if they can check that it terminates, usually by confirming that every recursive call is made on a structurally smaller argument. The old mathematical idea of a well-founded definition has become a rule that a compiler enforces.

Across all of these uses, from stack frames to sorting to the Ackermann function, recursion does one job. It gives us a language for hierarchy: a large object made of smaller objects of the same kind, connected at every level by the same rule. Mathematics and computing make that hierarchy explicit. In other places it is less explicit, and we use it without noticing, as in the sentences we speak.
