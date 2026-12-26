---
title: 'Quines: Programs That Reproduce Their Own Description'
date: 2025-11-28
description: "A two-line Python quine shows how a program prints its own source by using a template twice, with links to fixed points and Kleene's recursion theorem."
permalink: /nature/170-quines-programs-that-reproduce-their-own-description/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 170
tags:
   - programming-languages
   - self-reference
   - algorithms
   - computation
---

Programs normally produce something other than themselves. A calculator produces numbers, a text editor produces documents, and a compiler produces machine code. A small, peculiar class of programs produces exactly one thing: its own source code. These are called **quines**. The name was coined by Douglas Hofstadter in *Gödel, Escher, Bach* in honour of the philosopher W. V. O. Quine, who studied a form of indirect self-reference in language. A quine is self-reference made executable, and it is one of the cleanest examples of the strange loops described in [the previous essay](/nature/169-strange-loops/).

## The apparent regress

The rule of the game is that the program must print an exact copy of its source without opening its own file. Reading the file would make the task trivial and miss the point. Under that rule, the task looks impossible at first. To print its source, the program seems to need a copy of its source inside itself, as a string. But adding that string makes the source longer, so the stored copy is now incomplete. Adding a copy of the copy only makes things worse, and an infinite regress seems to follow.

The way out is to avoid storing a complete second copy at all. Instead, the program stores a template, a piece of text that describes most of the program, and a short instruction that uses the template twice: once as plain text and once as a quoted representation of itself. Because a stored-program computer treats code and data the same way, a string inside a program can stand for part of that program, and the program can combine the two during execution. In the terms used earlier in this chapter, the template is used once and mentioned once.

## A working example

Here is a complete quine in Python. It is exactly two lines:

```python
s = 's = %r\nprint(s %% s)'
print(s % s)
```

The string `s` is the template. Inside it, `%r` marks a slot where a quoted version of a string will go, `\n` stands for the line break between the two lines, and `%%` is how Python's formatting writes a single literal percent sign. When the second line runs, `s % s` puts the quoted form of `s` into its own slot. The `%r` is replaced by `'s = %r\nprint(s %% s)'` with the quotes, backslash and double percent intact, the `\n` becomes a real line break, and `%%` turns back into `%`. The output is therefore the first line exactly as written, followed by `print(s % s)`, which is the second line. The program has reproduced itself character for character.

Nothing mysterious happened. The quine did not "look at itself". It relied on the fact that its own text is finite and can be described compactly by a procedure, and that a description can be embedded in a program and manipulated like any other data. Self-description became an ordinary string operation. The same idea can be written in almost any language, though the details of quoting and escaping differ.

## Fixed points and the recursion theorem

Mathematically, a quine is a kind of **fixed point**. Think of a programming language as a transformation that takes a program text $$x$$ and returns the text it prints, $$F(x)$$. A quine is a program for which

$$
F(x)=x
$$

so the transformation leaves it unchanged. Fixed points appear throughout mathematics, from equilibrium states of dynamical systems to the meaning of recursive definitions in programming-language semantics, and they underlie the self-referential sentences of logic as well.

The existence of quines is not a lucky accident of particular languages. It follows from Kleene's recursion theorem, proved by Stephen Kleene in 1938. Roughly stated, it says that for any computable way of transforming programs, there is a program whose behaviour is unchanged by the transformation. One consequence is that any program can be rewritten so that it has access to its own description and can do whatever it likes with it, including printing it. Self-reference is built into the structure of computation itself, in the same way that Gödel showed it to be built into arithmetic.

## Printing is not reproducing

A quine prints text. It does not start a new running copy of itself, and this difference matters. Self-printing produces a representation of the program; self-reproduction produces another working system that can repeat the process. Computer viruses and worms are self-reproducing in this stronger sense. A virus copies its code into other files; a worm spreads copies across a network. Their success depends on network access, security holes and the operating system they land on. The code alone is not enough.

That points to a general lesson. A quine assumes an interpreter. A virus assumes a host. A living replicator assumes chemistry and a supply of raw materials. No self-reproducing pattern is independent of its environment. This is why the common comparison between DNA and a quine is useful but incomplete. DNA does not print a copy of itself; a cell contains molecular machinery that copies it, reads it and builds new machinery from it. John von Neumann's analysis of [self-reproduction](/nature/171-self-reproducing-machines/) explains why such a system needs both a description and a constructor that can use it.

## Variations on the theme

Programmers have taken the idea far beyond the basic exercise. A **quine relay** is a program in one language that prints a program in a second language, which prints one in a third, and so on until the chain returns to the original source. Yusuke Endoh's well-known "Quine Relay" passes through more than a hundred languages before closing the loop. It is a strange loop across programming languages. Compiler bootstrapping is a practical relative: a compiler written in its own language can compile a new version of itself, so a language implementation reproduces its own executable form.

Quines are almost never useful as applications. Their value is conceptual. They show, in a few lines anyone can run, that a description can be compact and finite and still describe the very thing that contains it, because an algorithm can replace an endlessly nested copy. They also show that self-reference does not have to be paradoxical. The Liar sentence denies its own truth and tears itself apart; a quine simply builds its own representation and stops. The same idea becomes far more powerful when the thing to be reproduced is not a string of characters but a machine with a body, which is exactly the problem von Neumann set himself.
