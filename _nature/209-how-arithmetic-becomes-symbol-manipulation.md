---
title: 'How Arithmetic Becomes Symbol Manipulation'
date: 2026-01-06
description: "Numerals are not numbers, and rewriting rules with termination and confluence show how calculation and proof become checkable symbol manipulation."
permalink: /nature/209-how-arithmetic-becomes-symbol-manipulation/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 209
tags:
   - arithmetic
   - symbols
   - syntax
   - formal-systems
   - proof
---

When a child learns that $$2+3=5$$, the symbols carry a picture: two apples and three apples make five apples. Formal mathematics deliberately removes that picture. The expression becomes a string of five tokens, `2`, `+`, `3`, `=` and `5`, and what can be done with it is decided by grammar and rules, not by imagining apples. Arithmetic becomes **symbol manipulation**. My claim in this piece is that this is less strange than it sounds: we have been calculating without meaning since primary school, and formal arithmetic only makes the habit explicit and checkable.

The reason for stripping away meaning is that meaning, though powerful, is slippery. Two people can have different intuitions about what follows from what, and a famous mathematician's "obviously" has hidden more than one error. Formalisation asks for something stricter: can each step be checked without guessing what the symbols mean? If it can, then disagreements about a proof become disagreements about whether a rule was applied correctly, and those can be settled by looking.

## The numeral is not the number

The first step is to separate a number from the marks that represent it. The symbol `5` is not the number five. The same number is `V` in Roman numerals, `101` in binary and `SSSSS0` in the successor notation of formal arithmetic. Just as the word "tree" is not a tree, a numeral is not a number. A formal system works only with numerals; semantics is the separate story that connects numerals to numbers.

Choosing a representation is not a neutral act, because good notation does part of the work. Consider adding

```
  58
+ 67
```

We add 8 and 7, write 5 and carry 1, then add 5, 6 and the carried 1 to get 12, and read off 125. Nowhere did we think about 125 objects. We followed rules about digits, and the rules work because place-value notation encodes powers of ten. Try the same sum in Roman numerals, LVIII plus LXVII, and the lack of structure in the notation becomes painful; this is one reason European merchants gradually switched to Hindu–Arabic numerals after Fibonacci's *Liber Abaci* of 1202 described them. The digit rules change from base to base, while the relations between the numbers stay the same.

Computers take this layering to an extreme. At the mathematical level a computer adds integers. At the software level it combines bit patterns. At the hardware level, voltages pass through logic gates that implement the carry rule for base 2. One addition spans several layers of representation, and only the top layer is about numbers at all.

## Calculation as rewriting

Formal arithmetic replaces school algorithms with even simpler rules that rewrite strings. Two rules are enough for addition in successor notation:

$$
a+0 \rightarrow a \qquad\qquad a+S(b)\rightarrow S(a+b)
$$

The first says that adding zero changes nothing; the second, that adding the successor of $$b$$ is the same as adding $$b$$ and then taking one successor. To compute two plus one, the second rule applies to $$SS0+S0$$ with $$b=0$$, and then the first rule applies to the inner sum:

$$
SS0+S0 \;\rightarrow\; S(SS0+0) \;\rightarrow\; SSS0
$$

No rule applies to $$SSS0$$, and read back as a number it is 3. A calculation in this view reduces an expression to a **normal form**, a string to which no rule applies.

For this to deserve the name "calculation", two things must be true, and they are the real content of the idea. The first is **termination**: every sequence of rewrites must stop. Here it does, because each use of the second rule pushes the addition one step further into the second argument, which gets shorter. The second is **confluence**: if more than one rule applies, the choice must not change the final answer. Take $$(0+S0)+S0$$. Working from the outside first gives

$$
(0+S0)+S0 \;\rightarrow\; S((0+S0)+0) \;\rightarrow\; S(0+S0) \;\rightarrow\; SS(0+0) \;\rightarrow\; SS0
$$

while working from the inside first gives

$$
(0+S0)+S0 \;\rightarrow\; S(0+0)+S0 \;\rightarrow\; S0+S0 \;\rightarrow\; S(S0+0) \;\rightarrow\; SS0
$$

Different paths, same normal form. Only because both properties hold can we speak of *the* value of an expression. For the lambda calculus, discussed earlier in the series, Alonzo Church and J. Barkley Rosser proved the corresponding confluence result in 1936, and it is still called the Church–Rosser property.

This is not only a textbook exercise. The proof assistant Lean defines addition on its natural numbers by exactly these two equations, recursing on the second argument, and in principle it can confirm a fact such as $$2+2=4$$ by unfolding these definitions on both sides until they agree. (In practice the kernel speeds up large numerals with fast binary arithmetic, but the definition it trusts is the successor one.) The rules never need to know what four is.

School algebra hides the same structure. To solve $$x+2=5$$ we "move the 2 to the other side" and get $$x=3$$. Formally nothing moves. We apply a rule that preserves equality, subtracting 2 from both sides, and then simplify. Equality comes with its own rules, above all substitution: if $$a=b$$, then $$b$$ may replace $$a$$ inside a larger expression, under suitable conditions about variables. This one rule does a large share of the work in algebra, and the familiar shortcuts are compressed versions of it.

## Calculation and proof

A calculation transforms an expression into a value; a proof shows that a statement follows from axioms. The line between them is thin. Evaluating both sides of $$2+1=3$$ to the same normal form proves that particular equation. More generally, a fully formal proof is a sequence of lines in which each line is an axiom or follows from earlier lines by a rule. A checker asks only whether line 7 is legal and whether it really follows from lines 3 and 5. It does not need to know what multiplication "really means". The mathematician who wrote the proof sees meaning in it; the checker sees legal moves. Both look at the same object at different levels.

This is what made mechanical verification possible, and the gains are clear: every step is visible, machines can check the steps, and anyone running the same check gets the same answer. The cost is distance from intuition. A formal proof of a simple fact can be long and nearly unreadable, as the seven-line TNT derivation of one plus one in [the previous piece](/nature/208-typographical-number-theory/) showed. My own judgement is that this cost is worth paying only at the bottom layer. Nobody should read formal proofs for pleasure, but it is a great comfort that they can exist, and that a machine can stand behind the readable proofs we actually write.

Meaning does return at the end. Nobody cares whether a string is derivable unless the system is read as being about numbers. Syntax produces consequences; semantics makes them matter. And syntax alone cannot fix the meaning completely: the axioms of arithmetic are also true in nonstandard models with extra elements beyond the ordinary numbers, so every derivation is equally valid there. The formal layer constrains the interpretation without determining it.

## Proofs as data

Once proofs are strings, they become objects that mathematics can study. We can ask how long a proof is, whether a sequence of lines obeys the rules, or whether a formula is derivable at all. This is metamathematics, and it treats proofs as data. Because strings over a finite alphabet can be packed into single numbers, these questions can even be turned into questions of arithmetic. Gödel's way of doing the packing is now called [Gödel numbering](/nature/210-godel-numbering/).

That is where the story turns. Formalising arithmetic was meant to make it secure by making it mechanical, and in the sense described here it succeeded: calculation and proof checking really are rule-following on strings. But rule-following on strings is itself something arithmetic can describe, and a system that can describe its own rules can be made to describe itself. Gödel used exactly that to show that no consistent system of this kind captures every arithmetic truth. The success of formalisation is what made its limits visible.
