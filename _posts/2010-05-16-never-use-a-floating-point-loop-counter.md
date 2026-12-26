---
title: "Never Use a Floating-Point Loop Counter"
excerpt: "Why a float or double loop counter breaks, how binary representation distorts decimal steps, and the habit it teaches: count with integers, debug with evidence."
date: 2010-05-16
permalink: /posts/2010/05/never-use-a-floating-point-loop-counter/
tags:
   - programming
   - engineering
   - students
   - memories
   - debugging
---

There are programming mistakes you make once and remember forever. For me, one of them involved a `for` loop and a floating-point variable. Years ago, I wrote a very simple warning: do not use `double` or `float` as the loop variable, otherwise the arithmetic may not behave the way you expect, and you may find yourself stuck halfway through the problem. The wording was a little dramatic. The lesson was not.

## When decimals stop being exact

To us, 0.1 is just 0.1. To the computer it is not. A `double` stores numbers in binary, and most decimal fractions, including 0.1, 0.2 and 0.3, have no exact binary form, just as 1/3 has no exact decimal form. The machine stores the nearest value it can represent. The error is tiny, around one part in 10^16 for a `double`, so usually nobody notices. But when you add that value again and again, the small errors add up, and when you compare the result with `==`, "almost equal" counts as "not equal".

This is one of the first places where mathematical intuition and machine behaviour stop being the same thing. The computer is not storing "the number" in the philosophical sense. It is storing a representation.

## Three lines that do not work

Here is the classic version in C:

```c
for (double x = 0.0; x != 1.0; x += 0.1) {
    printf("%f\n", x);
}
```

It looks like it should print ten values and stop. It never stops. After ten additions, `x` is 0.9999999999999999, not 1.0, so the condition `x != 1.0` stays true, and the loop runs past 1.0 forever.

Changing `!=` to `<` stops the infinite loop but brings a quieter bug:

```c
int count = 0;
for (double x = 0.0; x < 1.0; x += 0.1) {
    count++;
}
/* count is 11, not 10 */
```

Because the value after ten additions is slightly less than 1.0, the loop runs one extra time. Nothing crashes; the result is just wrong, which is worse.

With `float` there is a third trap. A `float` has only 24 bits of precision, so above 16,777,216 (2^24) adding 1.0 no longer changes the value. A loop like `for (float f = 0; f < 20000000.0f; f++)` reaches 16,777,216 and then stays there forever.

## Debugging the wrong suspect

This kind of bug feels insulting. A complicated algorithm failing is understandable. But when three lines refuse to work, you stare at the initialisation, the condition and the increment, and there is nowhere for the error to hide.

The beginner's first instinct is to suspect everything except the obvious thing: the compiler, the IDE, the operating system. The idea that the number itself is not what you imagined comes later. That small humiliation is useful. It replaces trust in intuition with a better habit: print the value, count the iterations, check the representation.

A good programmer is not someone who never makes wrong assumptions. A good programmer knows which assumptions are dangerous enough to verify. Floating-point arithmetic is high on that list, together with array boundaries, integer division, character encodings, time calculations and concurrency. Debugging starts exactly where the code meets reality and reality says no. The machine does not care what you meant. It executes what you wrote.

## The rule: count with integers

My old rule was simple: do not use a floating-point value as the loop counter when an integer count will do. Count with integers, and calculate the floating-point value from the counter:

```c
for (int i = 0; i <= 10; i++) {
    double x = i * 0.1;
    printf("%f\n", x);
}
```

This loop runs exactly eleven times, from 0.0 to 1.0, because the number of iterations is decided by an integer. Each `x` is computed fresh from `i`, so errors do not pile up from step to step. When you really must compare two floating-point results, compare them with a small tolerance, such as `fabs(a - b) < 1e-9`, rather than with `==`. The right tolerance depends on the size of the numbers and on the problem.

The rule is not a universal law, but as a default it avoids a whole class of problems that has annoyed generations of programmers.

What I like most about that old entry is how it compresses the lesson into a few lines: a warning and a small technical scar. A textbook explains why. Experience says: trust me, don't do that. The best engineers eventually have both, the theory that explains the behaviour and the memory of the day they learned it the hard way.
