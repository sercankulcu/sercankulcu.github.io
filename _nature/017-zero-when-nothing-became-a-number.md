---
title: 'Zero: When Nothing Became a Number'
date: 2025-06-28
description: "Zero's path from Babylonian and Maya placeholders to Brahmagupta's rules and al-Khwarizmi is traced, with a clear account of why division by zero fails."
permalink: /nature/017-zero-when-nothing-became-a-number/
chapter: 2
chapter_title: 'Nothing'
order: 17
tags:
   - zero
   - mathematics
   - arithmetic
   - nothingness
---

Zero is one of the strangest inventions in mathematics. It stands for no quantity, yet modern arithmetic would be crippled without it. It marks emptiness, separates positive from negative numbers, anchors coordinate systems, supports algebra, makes positional notation work and appears everywhere in computing. Zero is not nothing, though. It is a number that lets us reason precisely about absence, and the slow discovery of that distinction changed mathematics.

Counting begins with presence: one stone, two animals, three days. Numbers come from collections of things. How many objects are in an empty collection? To us the answer, zero, seems obvious. Historically it was not obvious at all. The ancient Egyptians, Greeks and Romans did sophisticated mathematics without treating zero as a number. Roman numerals have no symbol for it, and Greek mathematicians debated whether one was even a number, since a number was supposed to be a plurality of units. The jump from "there is nothing here" to "the quantity here is 0" is large, because it turns absence into something arithmetic can work with.

## A Placeholder Before a Number

Zero's first important role was as a placeholder in a positional system, where the place of a digit changes its value. Compare 12, 102 and 1002. In 102 there are no tens, and something has to mark that empty place, or 102 and 12 look the same. In our base-ten notation, 507 means

$$507 = 5 \times 10^2 + 0 \times 10^1 + 7 \times 10^0$$

and the zero does real work by saying that the tens position contributes nothing.

The Babylonians met this problem first. Their base-60 cuneiform system, used from around 2000 BCE, originally left a gap for an empty place, which made texts ambiguous. By roughly the third century BCE, in the Seleucid period, scribes were writing a separate sign of two slanted wedges to mark an empty position inside a number. They did not, however, use it at the end of a number, so the reader still had to judge from context whether a sign meant 2 or 120. Greek astronomers who inherited Babylonian base-60 tables also used a placeholder symbol; Ptolemy's *Almagest* (around 150 CE) writes a small circle for an empty place. On the other side of the world the Maya, whose Long Count calendar was a place-value system, used a zero sign, often drawn as a shell, in their dated inscriptions by the early centuries CE. None of these cultures, as far as we know, treated their sign as a number that could be added or multiplied.

That step happened in India. Indian numerals used a dot or small circle for an empty place, called *śūnya*, "empty," the same word Buddhist philosophers used for emptiness. In 628 CE the astronomer Brahmagupta, in his *Brāhmasphuṭasiddhānta*, gave rules for calculating with zero as a number in its own right: a number minus itself is zero, a number plus zero is unchanged, a number times zero is zero. He also tried to define division by zero and stated that zero divided by zero is zero, which modern mathematics rejects for reasons we will see below. The oldest undisputed zero written as a circle in India is in an inscription of 876 CE at the Chaturbhuj temple in Gwalior, which records the numbers 270 and 50.

From India the system travelled west. Around 825 the Persian mathematician al-Khwarizmi wrote a book on calculating with Hindu numerals; its Latin translation began *Algoritmi de numero Indorum*, and his name gave us the word "algorithm." Leonardo of Pisa, known as Fibonacci, introduced the numerals to European merchants in his *Liber Abaci* (1202). The name followed the same path: Sanskrit *śūnya* became Arabic *ṣifr*, then Latin *zephirum*, Italian *zero*, and also the English word "cipher."

## How Zero Behaves

Once zero is a number, it has algebraic behaviour. For any number $$a$$,

$$a + 0 = a$$

so zero is the **additive identity**: adding it changes nothing. This sounds trivial, but identity elements appear throughout mathematics, in algebraic structures far beyond ordinary arithmetic, and here the idea of "doing nothing" becomes a precise operation. Zero also sits between the positive and negative numbers on the number line without being either. It works as an origin from which values are measured and which changes can cross. In coordinate geometry the origin is $$(0, 0)$$ in the plane and $$(0, 0, 0)$$ in space, a chosen reference point rather than a place where nothing exists.

That last point matters. In many uses zero marks a baseline, not literal emptiness. A temperature of 0°C does not mean no thermal energy; it is the freezing point of water on a chosen scale. Zero velocity means no motion relative to a chosen frame, zero altitude may mean sea level, and zero electric potential depends on a convention. Even zero probability does not always mean impossibility: if a point is chosen at random on a line segment, each exact point has probability zero, yet one of them is chosen. The symbol 0 gets its meaning from the system in which it appears, just as words get theirs from context.

Division is where zero stops behaving normally. Why is $$1/0$$ not an ordinary number? Division asks for a number $$x$$ such that

$$0 \times x = 1$$

but multiplying zero by any ordinary number gives zero, so no such $$x$$ exists. Division by zero is undefined, and this is not an arbitrary rule; it follows from how the operations work. The expression $$0/0$$ fails for the opposite reason. We would need an $$x$$ with

$$0 \times x = 0$$

and every number satisfies that, so there is no unique answer. This is why Brahmagupta's rule that $$0/0 = 0$$ did not survive. In calculus, expressions of the form $$0/0$$ appear inside limits, but the value of the limit has to come from the functions involved, not from the symbols alone.

Zero and infinity often appear together. As a positive $$x$$ approaches zero, the value of $$1/x$$ grows without bound. But infinity is not simply the result of dividing by zero in ordinary real arithmetic, and that shortcut causes confusion. What calculus actually studies is what happens *as* a quantity approaches zero. Derivatives look at rates of change over smaller and smaller intervals, and integrals build totals from finer and finer pieces. The difference between zero and an arbitrarily small non-zero number is the foundation of the whole subject, which Newton and Leibniz developed in the late seventeenth century and which was put on rigorous footing, through limits, only in the nineteenth.

## The Representation of Absence Is Present

Physics is full of zeros: zero velocity, zero charge, zero net force, ground states and reference energies. None of them represents metaphysical nothingness. Each marks the absence, cancellation or baseline value of one specific measurable quantity, and a universe can contain many zeros while containing enormous structure.

Computing makes the point most clearly. Digital computers run on binary, base-two positional notation, where 0 and 1 are the only digits. A zero bit is not "nothing in the computer." It is a physical state, such as a voltage range, a magnetic orientation or a stored charge, that is read as the symbol 0. It carries information precisely because it can be told apart from the other state. Even the most famous modern use of zero shows that the representation of absence is itself present.

So the conclusion of this post may sound paradoxical in a chapter about nothingness: zero is something. It is a specific mathematical object that represents a certain quantitative relation. Its existence does not solve the philosophical problem of nothing, but it shows that human symbol systems can capture absence without confusing it with non-being. Set theory has a second formal version of absence, the empty set, which has no elements but is itself an object, and in some constructions the natural numbers, zero included, are built from it. The next post asks how mathematics can build a whole number system starting from an empty set.
